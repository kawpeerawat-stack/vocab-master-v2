// app/lib/pool.ts
// ─────────────────────────────────────────────────────────────
// คลังโจทย์ (v8.7): แต่ละบทมีโจทย์ชุดเดิม (lesson.questions = 15 ข้อ ใช้นับคะแนนเต็ม/เกณฑ์ผ่าน)
// และคลังโจทย์ใหม่ (lesson.pool = 30 ข้อ คำศัพท์เดิม ประโยคใหม่) — ทุกรอบสุ่มออกมา 15 ข้อ
//   - สัดส่วนประเภทข้อ (form / choose / decode ...) เท่ากับชุดเดิมของบทนั้น
//   - ข้อที่ยังไม่เคยเจอในเครื่องนี้มาก่อน (จำใน localStorage) · ทำซ้ำรอบใหม่จึงได้ข้อใหม่ก่อน
//   - ถ้าไม่มีคลัง (หรือคลังน้อยกว่าจำนวนข้อ) ใช้ชุดเดิมแบบเดิมทุกประการ
//   - ชุดเดิมไม่ถูกนำมาออกรอบที่มีคะแนน เมื่อมีคลังครบ — เฉลยท้ายแบบฝึกหัดจึงใช้ไม่ได้
//   - v10.6 · Cloze: บทที่มี lesson.cloze (บทอ่านสั้น 3 ช่อง แบบข้อสอบ) ตั๋วยังเป็น 15 ข้อ = 12 ข้อจากคลัง + 1 ชุด Cloze ท้ายตั๋ว
//     Cloze มาแทนข้อ choose (ถ้ามี) หรือข้อเติมรูปคำ (form) รวม 3 ข้อ → ไม่มีชุดที่ใช้ได้ = ตั๋วเหมือนเดิมทุกอย่าง (ม.6 ไม่มี Cloze)
//     ใช้ ticketQuota() ที่เดียวทั้งตอนสุ่มรอบและตอนคำนวณอัตราพลาดในหน้าครู (weak.ts)
// ─────────────────────────────────────────────────────────────

import type { ClozeSet, CourseLesson, CourseQuestion } from "./courses";

/** จำนวนช่องต่อ 1 ชุด Cloze (ตายตัว — ตั๋วต้องรวมได้ 15 ข้อ) */
export const CLOZE_BLANKS = 3;

/** ชุด Cloze ที่รูปแบบถูกต้อง — ชุดที่ผิดรูปแบบถูกข้าม ไม่ทำให้ตั๋วพัง */
export function validClozeSets(lesson: CourseLesson): ClozeSet[] {
  const out: ClozeSet[] = [];
  const ids = new Set<string>();
  for (const s of lesson.cloze ?? []) {
    if (!s || typeof s.id !== "string" || !s.id || ids.has(s.id) || typeof s.passage !== "string") continue;
    if (!Array.isArray(s.blanks) || s.blanks.length !== CLOZE_BLANKS) continue;
    let ok = true;
    for (let k = 1; k <= CLOZE_BLANKS; k++) if (s.passage.split(`[[${k}]]`).length !== 2) ok = false;
    for (const b of s.blanks) {
      if (!b || !Array.isArray(b.options) || b.options.length < 2 || !Number.isInteger(b.answer) || b.answer < 0 || b.answer >= b.options.length) ok = false;
    }
    if (!ok) continue;
    ids.add(s.id);
    out.push(s);
  }
  return out;
}

/** บทนี้ใช้ Cloze ในตั๋วหรือไม่ — ต้องมีชุดที่ใช้ได้ และมีคลังโจทย์ครบ (เหมือนเงื่อนไขของคลังใหม่) */
export function hasCloze(lesson: CourseLesson): boolean {
  const need = lesson.questions.length;
  return need > CLOZE_BLANKS && (lesson.pool?.length ?? 0) >= need && validClozeSets(lesson).length > 0;
}

// ประโยคที่มีช่องว่าง (ไว้แสดงในหน้าเฉลย/หน้าครู): ช่องที่ถาม = ______ · ช่องอื่นในประโยคเดียวกัน = ___
function clozeSentence(passage: string, k: number): string {
  const sents = passage.match(/[^.!?]+[.!?]*/g) ?? [passage];
  const hit = sents.find((x) => x.includes(`[[${k}]]`)) ?? passage;
  return hit
    .replace(`[[${k}]]`, "______")
    .replace(/\[\[\d\]\]/g, "___")
    .trim();
}

/** แตกชุด Cloze เป็นข้อเดี่ยว 3 ข้อ (id = ไอดีชุด-เลขช่อง) */
export function flattenCloze(set: ClozeSet): CourseQuestion[] {
  return set.blanks.map((b, i) => ({
    id: `${set.id}-${i + 1}`,
    type: "cloze",
    q: clozeSentence(set.passage, i + 1),
    options: b.options,
    answer: b.answer,
    hint: b.hint,
    explain: b.explain,
    passage: set.passage,
    blank: i + 1,
    set: set.id,
  }));
}

/** สัดส่วนประเภทข้อของตั๋ว 1 รอบ (รวม cloze) — บทที่ไม่ใช้ Cloze = สัดส่วนของชุดเดิมเป๊ะ */
export function ticketQuota(lesson: CourseLesson): Record<string, number> {
  const q: Record<string, number> = {};
  for (const x of lesson.questions) q[x.type] = (q[x.type] ?? 0) + 1;
  if (!hasCloze(lesson)) return q;
  // Cloze มาแทนข้อ "เลือกคำเติมประโยค" (choose) ก่อน — ใกล้ Cloze ที่สุด (บทรหัสหน้าคำ/ราก) → ข้อเติมรูปคำ (form · บทรหัสท้ายคำ) → ประเภทที่มีมากที่สุด
  // (บท 5 ไม่มี choose จึงแทน form 3 ข้อเหมือนเดิม)
  let left = CLOZE_BLANKS;
  while (left > 0) {
    const t = (q.choose ?? 0) > 0 ? "choose" : (q.form ?? 0) > 0 ? "form" : Object.keys(q).sort((a, b) => q[b] - q[a])[0];
    if (!t || !(q[t] > 0)) break;
    q[t]--;
    if (q[t] === 0) delete q[t];
    left--;
  }
  q.cloze = CLOZE_BLANKS - left;
  return q;
}

const SEEN_KEY = "vm:poolSeen:v1";

function shuffleArr<T>(arr: T[]): T[] {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function readSeen(): Record<string, string[]> {
  try {
    const raw = localStorage.getItem(SEEN_KEY);
    const o = raw ? JSON.parse(raw) : {};
    return o && typeof o === "object" ? o : {};
  } catch {
    return {};
  }
}
function writeSeen(o: Record<string, string[]>) {
  try {
    localStorage.setItem(SEEN_KEY, JSON.stringify(o));
  } catch {
    /* ไม่มี localStorage ก็สุ่มได้ตามปกติ */
  }
}

/** ข้อทั้งหมดที่ใช้ค้นหาตาม id (ชุดเดิม + คลังใหม่) — ใช้ในหน้าทบทวนข้อผิด/หน้าครู */
export function allQuestions(lesson: CourseLesson): CourseQuestion[] {
  const cz = validClozeSets(lesson).flatMap(flattenCloze);
  return [...lesson.questions, ...(lesson.pool ?? []), ...cz];
}
export function questionMap(lesson: CourseLesson): Record<string, CourseQuestion> {
  return Object.fromEntries(allQuestions(lesson).map((q) => [q.id, q]));
}

/** เลือกโจทย์ 1 รอบ */
export function drawRound(lesson: CourseLesson, seenScope: string): CourseQuestion[] {
  const base = lesson.questions;
  const need = base.length;
  const pool = lesson.pool ?? [];
  if (pool.length < need) return shuffleArr(base);

  const quota = ticketQuota(lesson);
  const clozeN = quota.cloze ?? 0; // v10.6: ข้อ Cloze ท้ายตั๋ว (0 = บทนี้ไม่ใช้)
  delete quota.cloze;
  const needReg = need - clozeN;

  const all = readSeen();
  const key = `${seenScope}:${lesson.id}`;
  let seen = new Set(all[key] ?? []);
  // เห็นครบทั้งคลังแล้ว → เริ่มวนใหม่
  if (pool.every((q) => seen.has(q.id))) seen = new Set();

  const order = (list: CourseQuestion[]) => {
    const fresh = shuffleArr(list.filter((q) => !seen.has(q.id)));
    const old = shuffleArr(list.filter((q) => seen.has(q.id)));
    return [...fresh, ...old];
  };

  const picked: CourseQuestion[] = [];
  const used = new Set<string>();
  for (const [type, n] of Object.entries(quota)) {
    for (const q of order(pool.filter((p) => p.type === type)).slice(0, n)) {
      picked.push(q);
      used.add(q.id);
    }
  }
  // ประเภทไหนในคลังไม่พอ → เติมจากประเภทอื่นที่เหลือ
  if (picked.length < needReg) {
    for (const q of order(pool.filter((p) => !used.has(p.id)))) {
      if (picked.length >= needReg) break;
      picked.push(q);
      used.add(q.id);
    }
  }
  for (const q of picked) seen.add(q.id);
  all[key] = Array.from(seen);
  const regular = shuffleArr(picked);
  if (!clozeN) {
    writeSeen(all);
    return regular;
  }
  // ชุด Cloze: ยังไม่เคยเจอในเครื่องนี้มาก่อน · ครบทุกชุดแล้วเริ่มวนใหม่ · ต่อท้ายตั๋วเรียงช่อง 1 → 3
  const sets = validClozeSets(lesson);
  const ckey = `${key}:c`;
  let cSeen = new Set(all[ckey] ?? []);
  let fresh = sets.filter((s) => !cSeen.has(s.id));
  if (!fresh.length) {
    cSeen = new Set();
    fresh = sets;
  }
  const chosen = shuffleArr(fresh)[0];
  cSeen.add(chosen.id);
  all[ckey] = Array.from(cSeen);
  writeSeen(all);
  return [...regular, ...flattenCloze(chosen)];
}
