// app/lib/person.ts — "คนเดียวกันแต่มีหลายเอกสาร" (v10.3 · 2 ธ.ค. 2569)
// ─────────────────────────────────────────────────────────────
// ที่มา: เอกสารนักเรียน = students/{อีเมล} → คนเดียวกันที่พิมพ์อีเมล/ชื่อ/เลขที่ต่างกัน (หรือเปลี่ยนอีเมล) จะมีหลายเอกสาร
//   หลังบ้านรวมทุกเอกสารของคนเดียวกันตามรายชื่อห้อง (เขียว ✓) แต่หน้านักเรียนเดิมอ่านเฉพาะเอกสารของอีเมลที่เข้า → "หลังบ้านเขียว แต่นักเรียนเห็นค้าง"
// ไฟล์นี้ให้หน้านักเรียนหา "เอกสารของคนเดียวกัน" ได้เองโดย *ไม่นำเข้ารายชื่อนักเรียน* (ไม่ให้รายชื่อไปอยู่ในหน้านักเรียน)
//   จับคู่แบบรัดกุม: ชื่อเต็ม (normName) ตรงกัน + ชั้นเดียวกัน · หรือ ห้อง+เลขที่ตรงกัน + ชื่อใกล้เคียง (พิมพ์ผิด 1–2 ตัว)
//   ส่วนที่ต้องใช้รายชื่อห้อง (เช่น ชื่ออังกฤษ ↔ ชื่อไทย) ให้ครูกด "🔗 รวมบัญชี" ที่หน้าครู
// ไม่เขียนอะไรที่นี่ — อ่านอย่างเดียว · ผู้เรียกเอาไปรวมแบบ "ผลที่ผ่านแล้วลดไม่ได้"
// ─────────────────────────────────────────────────────────────
import { collection, getDocs, query, where } from "firebase/firestore";
import { db } from "./firebase";
import { extractNo, gradeOf, lev, normName, profileFromLegacyName, roomOf } from "./names";

export interface PersonRef {
  name?: string;
  room?: string | null;
  no?: number | null;
}
export interface SiblingData {
  name?: string;
  email?: string;
  hidden?: boolean;
  profile?: { first?: string; last?: string; no?: number | string; room?: string };
  courses?: Record<string, Record<string, unknown>>;
  unlock?: Record<string, number>;
}
export interface SiblingDoc {
  id: string;
  data: SiblingData;
}

const toNo = (v: unknown): number | null => {
  const n = typeof v === "string" ? parseInt(v, 10) : typeof v === "number" ? v : NaN;
  return Number.isFinite(n) ? n : null;
};

// อ้างอิงบุคคลจากชื่อที่เก็บในเอกสาร (+ profile ถ้ามี)
export function personRef(name?: string, profile?: { room?: string; no?: number | string }): PersonRef {
  return { name, room: profile?.room ?? roomOf(name), no: toNo(profile?.no) ?? extractNo(name) };
}

// คนเดียวกันหรือไม่ — รัดกุม: ไม่เดาข้ามชั้น · ชื่อไม่ตรงต้องห้อง+เลขที่ตรงด้วย
export function samePerson(a: PersonRef, b: PersonRef): boolean {
  const na = normName(a.name), nb = normName(b.name);
  if (!na || !nb) return false;
  const ga = gradeOf(a.room), gb = gradeOf(b.room);
  if (ga && gb && ga !== gb) return false;
  if (na === nb) return na.length >= 4;
  if (na.length < 6 || nb.length < 6) return false;
  if (!a.room || a.no == null || a.room !== b.room || a.no !== b.no) return false;
  const maxD = Math.max(na.length, nb.length) >= 12 ? 2 : 1;
  return lev(na, nb, maxD) <= maxD;
}

const isOtherDoc = (id: string) => id.startsWith("ex:") || id.startsWith("cfg:"); // ห้องเรียนพิเศษ / ตั้งค่า — ไม่ใช่นักเรียนโรงเรียน
const idOf = (email: string) => email.trim().toLowerCase().replace(/\//g, "_");
const QUERY_TIMEOUT = 6000;
const TTL = 90_000;

const cache = new Map<string, { at: number; p: Promise<{ ok: boolean; docs: SiblingDoc[] }> }>();

// หาเอกสารอื่นของ "คนเดียวกัน" · ok=false = ค้นไม่สำเร็จบางส่วน/ทั้งหมด (ไม่ใช่ "ไม่มี") · ไม่โยน error
//   จำผลไว้ 90 วินาที (หน้าแรกกับห้องเรียนเรียกซ้ำกันได้โดยไม่อ่านซ้ำ) · force=true = ข้ามที่จำไว้
export function findSiblingDocs(email: string, name?: string, force = false): Promise<{ ok: boolean; docs: SiblingDoc[] }> {
  const key = `${idOf(email || "")}|${name || ""}`;
  const hit = cache.get(key);
  if (!force && hit && Date.now() - hit.at < TTL) return hit.p;
  const p = lookup(email, name);
  cache.set(key, { at: Date.now(), p });
  void p.then((r) => { if (!r.ok && cache.get(key)?.p === p) cache.delete(key); }); // ค้นไม่สำเร็จ → ไม่จำ (ลองใหม่ได้)
  return p;
}
export function clearSiblingCache() {
  cache.clear();
}

async function lookup(email: string, name?: string): Promise<{ ok: boolean; docs: SiblingDoc[] }> {
  if (!email || !db || !name) return { ok: !!email && !!db, docs: [] };
  const me = personRef(name);
  const prof = profileFromLegacyName(name);
  const own = idOf(email);
  const col = collection(db, "students");
  const tasks: Promise<{ id: string; data: SiblingData }[]>[] = [];
  const run = (q: ReturnType<typeof query>) =>
    Promise.race([
      getDocs(q).then((s) => s.docs.map((d) => ({ id: d.id, data: d.data() as SiblingData }))),
      new Promise<never>((_, rej) => setTimeout(() => rej(new Error("timeout")), QUERY_TIMEOUT)),
    ]);
  // ชื่อ-นามสกุลขึ้นต้นเหมือนกัน (ครอบคลุมรูปแบบชื่อเก่า/ใหม่ที่ต่างกันที่ท้ายชื่อ)
  if (prof.first && prof.last) {
    const pre = `${prof.first} ${prof.last}`;
    tasks.push(run(query(col, where("name", ">=", pre), where("name", "<", pre + ""))));
  }
  // ห้อง + เลขที่เดียวกัน (เอกสารที่มีช่อง profile)
  if (me.room && me.no != null) tasks.push(run(query(col, where("profile.room", "==", me.room), where("profile.no", "==", me.no))));
  if (!tasks.length) return { ok: true, docs: [] };

  const settled = await Promise.allSettled(tasks);
  const ok = settled.every((s) => s.status === "fulfilled");
  const seen = new Set<string>();
  const docs: SiblingDoc[] = [];
  for (const s of settled) {
    if (s.status !== "fulfilled") continue;
    for (const d of s.value) {
      if (d.id === own || seen.has(d.id) || isOtherDoc(d.id) || d.data?.hidden) continue;
      seen.add(d.id);
      if (samePerson(me, personRef(d.data?.name, d.data?.profile))) docs.push(d);
    }
  }
  return { ok, docs };
}

// ค่า unlock รายคอร์ส: เอาค่ามากสุดของทุกเอกสาร
export function mergeUnlock(...maps: (Record<string, number> | undefined)[]): Record<string, number> {
  const out: Record<string, number> = {};
  for (const m of maps) for (const [k, v] of Object.entries(m || {})) if (typeof v === "number") out[k] = Math.max(out[k] ?? 0, v);
  return out;
}
