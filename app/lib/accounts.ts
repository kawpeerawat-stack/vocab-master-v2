// app/lib/accounts.ts — ตรวจ "คนเดียวกันหลายเอกสาร" (หน้าครู · v10.3 · 2 ธ.ค. 2569)
// ─────────────────────────────────────────────────────────────
// หลังบ้านรวมทุกเอกสารของนักเรียนคนเดียวกัน (ตามรายชื่อห้อง) แล้วแสดงเขียว ✓ — แต่นักเรียนเข้าด้วยอีเมลเดียว เห็นเฉพาะเอกสารของอีเมลนั้น
//   ไฟล์นี้หา "บทที่หลังบ้านเขียว แต่เอกสารของอีเมลนั้นไม่มี" และวางแผนเติมให้ (ค่าที่ผ่านแล้วไม่ลด · ไม่สร้างเอกสารใหม่ · ไม่แตะชื่อ)
// ฟังก์ชันในไฟล์นี้ไม่แตะ Firestore และไม่ import รายชื่อ (รับ match/judge จากผู้เรียก) → ทดสอบได้ตรง ๆ
// ─────────────────────────────────────────────────────────────
import { mergeCourseProgress, type CourseProgress, type LessonProgress } from "./courses";
import type { Verdict } from "./judge";

export interface AcctDoc {
  id: string;
  name?: string;
  email?: string;
  hidden?: boolean;
  courseActiveAt?: number;
  unlock?: Record<string, number>;
  courses?: Record<string, CourseProgress>;
}
export interface RosterHit {
  key: string;
  room: string;
  no: number;
  name: string;
}
export interface AcctLesson {
  id: string;
  hour: number;
  start?: string;
}
export interface AcctMember {
  id: string;
  email: string;
  typedName: string;
  activeAt: number;
  ownPassed: number; // บทที่เอกสารนี้ผ่านเอง (นับตามที่หลังบ้านเห็นเขียว)
  missing: number[]; // เลขบท (hour) ที่หลังบ้านเขียวแต่เอกสารนี้ไม่มี/ไม่ผ่าน
  unlockBehind: boolean;
  plan: { lessons: CourseProgress; unlock: number } | null; // สิ่งที่จะเติมให้เอกสารนี้ (null = ไม่มีอะไรต้องเติม)
}
export interface AcctGroup {
  key: string;
  room: string;
  no: number;
  name: string;
  members: AcctMember[];
  unionPassed: number; // บทที่หลังบ้านเขียวของคนนี้
  legacy: number; // บทที่นับผ่านเพราะทำตามตารางเดิมก่อนเลื่อน (ป้าย "อ")
  gapCount: number; // จำนวน (เอกสาร × บท) ที่ขาด
  needsFix: boolean;
}

export type JudgeFn = (lesson: AcctLesson, rec: LessonProgress, room: string, unlocked: boolean) => Verdict;

const passedHere = (rec: LessonProgress | undefined, judge: JudgeFn, l: AcctLesson, room: string, unlocked: boolean) =>
  !!rec && !!rec.passed && judge(l, rec, room, unlocked) !== "early";

// สแกนเฉพาะคนที่มีเอกสารตั้งแต่ 2 ใบขึ้นไป (มีใบเดียว = หลังบ้านกับหน้านักเรียนเห็นเหมือนกันอยู่แล้ว)
export function scanAccounts(
  docs: AcctDoc[],
  courseId: string,
  lessons: AcctLesson[],
  match: (name?: string) => RosterHit | null,
  judge: JudgeFn
): AcctGroup[] {
  const groups = new Map<string, { hit: RosterHit; docs: AcctDoc[] }>();
  for (const d of docs) {
    if (d.hidden || d.id.startsWith("ex:") || d.id.startsWith("cfg:")) continue;
    const hit = match(d.name);
    if (!hit) continue;
    const g = groups.get(hit.key) ?? { hit, docs: [] };
    g.docs.push(d);
    groups.set(hit.key, g);
  }
  const out: AcctGroup[] = [];
  for (const { hit, docs: ds } of Array.from(groups.values())) {
    if (ds.length < 2) continue;
    const unlockMax = Math.max(0, ...ds.map((d) => d.unlock?.[courseId] ?? 0));
    let union: CourseProgress = {};
    for (const d of ds) union = mergeCourseProgress(union, d.courses?.[courseId] ?? {});
    const green = new Set<string>();
    let legacy = 0;
    for (const l of lessons) {
      const u = union[l.id];
      if (!u || !u.passed) continue;
      const v = judge(l, u, hit.room, l.hour <= unlockMax);
      if (v === "early") continue;
      green.add(l.id);
      if (v === "legacy") legacy++;
    }
    const members: AcctMember[] = ds
      .map((d) => {
        const own = d.courses?.[courseId] ?? {};
        const uLocal = d.unlock?.[courseId] ?? 0;
        // ขาด = หลังบ้านเขียว แต่ที่เอกสารนี้ "นักเรียนจะไม่เห็นว่าผ่าน" (ไม่มี/ไม่ผ่าน/ผ่านแต่ถูกตัดสินว่าทำล่วงหน้าเมื่อดูเอกสารเดียว)
        const missing: AcctLesson[] = lessons.filter((l) => green.has(l.id) && !passedHere(own[l.id], judge, l, hit.room, l.hour <= uLocal));
        const unlockBehind = uLocal < unlockMax;
        const plan = missing.length || unlockBehind ? { lessons: Object.fromEntries(missing.map((l) => [l.id, union[l.id]])) as CourseProgress, unlock: unlockBehind ? unlockMax : 0 } : null;
        return {
          id: d.id,
          email: (d.email || d.id).toLowerCase(),
          typedName: d.name || "",
          activeAt: d.courseActiveAt ?? 0,
          ownPassed: lessons.filter((l) => passedHere(own[l.id], judge, l, hit.room, l.hour <= uLocal)).length,
          missing: missing.map((l) => l.hour),
          unlockBehind,
          plan,
        };
      })
      .sort((a, b) => b.activeAt - a.activeAt);
    const gapCount = members.reduce((n, m) => n + m.missing.length, 0);
    out.push({ key: hit.key, room: hit.room, no: hit.no, name: hit.name, members, unionPassed: green.size, legacy, gapCount, needsFix: members.some((m) => !!m.plan) });
  }
  out.sort((a, b) => (a.room < b.room ? -1 : a.room > b.room ? 1 : a.no - b.no));
  return out;
}
