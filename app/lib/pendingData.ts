// app/lib/pendingData.ts — โหลดข้อมูลของนักเรียน "คนนี้" เพื่อคำนวณงานค้าง (หน้านักเรียน · 13 พ.ย. 2569)
//   อ่านเอกสารของอีเมลที่เข้าอยู่ (students/{อีเมล}) + เอกสารอื่นของ "คนเดียวกัน" (v10.3 · person.ts จับคู่แบบรัดกุม ไม่อ่านของคนอื่น) + ข้อมูลในเครื่อง
//   แสดงผลจากข้อมูลในเครื่องทันที แล้วรวมกับข้อมูลบนระบบเมื่ออ่านได้ (ไม่เขียนอะไรกลับ)
import { doc, getDoc } from "firebase/firestore";
import { db } from "./firebase";
import { loadLocalCourseProgress, mergeCourseProgress, type CourseProgress } from "./courses";
import { loadLocal } from "./vocab300";
import { fetchJsonRetry } from "./fetchRetry";
import { thaiDayOf } from "./early";
import { loadLocalUnlock, serverNow, syncClock } from "./sync";
import { findSiblingDocs, mergeUnlock } from "./person";
import { computePending, type PendInput, type PendItem } from "./pending";
import type { Schedule } from "./schedule";

const idOf = (email: string) => email.trim().toLowerCase().replace(/\//g, "_");

let schedP: Promise<Schedule> | null = null;
export function loadSchedule(): Promise<Schedule> {
  if (!schedP) {
    schedP = fetchJsonRetry<Schedule>("/api/course?id=schedule").catch((e) => {
      schedP = null;
      throw e;
    });
  }
  return schedP;
}

function localInput(email: string, room: string | null, today: string): PendInput {
  return {
    room,
    today,
    unlock: loadLocalUnlock(email),
    lessons: { decoder: loadLocalCourseProgress("decoder", email), decoder4: loadLocalCourseProgress("decoder4", email) },
    sets: [loadLocal(email).sets || {}],
  };
}

type CloudDoc = { courses?: Record<string, CourseProgress>; v300?: { sets?: Record<string, { day?: string; prev?: unknown }> }; unlock?: Record<string, number> };
// ok=false → อ่านระบบไม่สำเร็จ (ไม่ใช่ "ไม่มีข้อมูล") · ok=true + data=null → อ่านได้แต่ยังไม่มีเอกสาร (นักเรียนใหม่)
async function readMyDoc(email: string): Promise<{ ok: boolean; data: CloudDoc | null }> {
  if (!email || !db) return { ok: false, data: null };
  try {
    const snap = await Promise.race([
      getDoc(doc(db, "students", idOf(email))),
      new Promise<never>((_, rej) => setTimeout(() => rej(new Error("timeout")), 6000)),
    ]);
    return { ok: true, data: snap.exists() ? (snap.data() as CloudDoc) : null };
  } catch (e) {
    console.warn("pending cloud:", e);
    return { ok: false, data: null };
  }
}

function withCloud(inp: PendInput, d: CloudDoc): PendInput {
  const lessons = { ...inp.lessons };
  for (const k of ["decoder", "decoder4"] as const) {
    const c = d.courses?.[k];
    if (c) lessons[k] = mergeCourseProgress((inp.lessons[k] || {}) as CourseProgress, c);
  }
  const unlock = { ...inp.unlock };
  for (const [k, v] of Object.entries(d.unlock || {})) if (typeof v === "number") unlock[k] = Math.max(unlock[k] ?? 0, v);
  return { ...inp, lessons, unlock, sets: d.v300?.sets ? [...inp.sets, d.v300.sets] : inp.sets };
}

// v10.3: สถานะการตรวจ — checking = ยังไม่ได้ผลจากระบบ (ห้ามบอกว่าค้าง) · cloud = รวมกับระบบแล้ว (เชื่อถือได้) · offline = อ่านระบบไม่สำเร็จ
export type PendStatus = "checking" | "cloud" | "offline";
// onUpdate ถูกเรียก 2 ครั้ง: ครั้งแรกจากข้อมูลในเครื่อง (status = checking) · ครั้งที่สองหลังอ่านระบบ (cloud หรือ offline)
export async function watchMyPending(
  email: string,
  room: string | null,
  onUpdate: (items: PendItem[], status: PendStatus) => void,
  alive: () => boolean,
  name?: string
): Promise<void> {
  const [sch] = await Promise.all([loadSchedule(), syncClock()]);
  if (!alive()) return;
  const today = thaiDayOf(serverNow());
  const base = localInput(email, room, today);
  onUpdate(computePending(sch, base), "checking");
  const [r, sib] = await Promise.all([readMyDoc(email), findSiblingDocs(email, name)]);
  if (!alive()) return;
  if (!r.ok) return onUpdate(computePending(sch, base), "offline");
  // เอกสารของคนเดียวกัน (อีเมล/ชื่อพิมพ์ต่างกัน) รวมเข้าด้วย — ให้เห็นเท่ากับหลังบ้าน
  let d: CloudDoc | null = r.data;
  for (const s of sib.docs) {
    const sd = s.data as CloudDoc;
    const courses: Record<string, CourseProgress> = { ...(d?.courses || {}) };
    for (const k of ["decoder", "decoder4"]) {
      const c = sd.courses?.[k];
      if (c) courses[k] = mergeCourseProgress(courses[k] || {}, c);
    }
    d = { ...(d || {}), courses, unlock: mergeUnlock(d?.unlock, sd.unlock) };
  }
  onUpdate(computePending(sch, d ? withCloud(base, d) : base), "cloud");
}
