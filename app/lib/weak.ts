// app/lib/weak.ts — รายงานจุดอ่อนฝั่งครู (v10.1 · 23 พ.ย. 2569)
// ─────────────────────────────────────────────────────────────
// อ่านข้อมูลที่แอปเก็บอยู่แล้ว (LessonProgress.missed = จำนวนครั้งที่ตอบผิดสะสมรายข้อ) → สรุปว่า
//   • ประเภทโจทย์ไหนพลาดมากที่สุด (เติมรูปคำ / รหัสส่วนประกอบ / ถอดความหมาย / กับดัก …) ต่อบทและรวมทุกบท
//   • ข้อไหนพลาดมากที่สุดในแต่ละบท
//   • นักเรียนที่ควรดูแลต่อ (ทำซ้ำหลายรอบ / ยังไม่ผ่าน / คะแนนรอบแรกต่ำ)
// หลักการ: ใช้ข้อมูลจริงของคาบ ไม่ใช้คะแนน Pretest แบ่งกลุ่ม · อ่านอย่างเดียว ไม่เขียนอะไรกลับ ไม่กระทบคะแนน
// อัตราพลาด = จำนวนครั้งที่ผิด ÷ จำนวนข้อประเภทนั้นที่เคยออกให้ทำ (รอบละ quota ประเภท ตามที่ drawRound สุ่มตามสัดส่วนชุดเดิม)
// ไฟล์นี้ไม่ import Firebase หรือรายชื่อนักเรียน (รับ rows จากหน้าครู)
// ─────────────────────────────────────────────────────────────
import type { Course, CourseLesson, CourseProgress, LessonProgress } from "./courses";
import { allQuestions, ticketQuota } from "./pool";

export const TYPE_LABEL: Record<string, string> = {
  form: "เติมรูปคำ",
  part: "รหัสส่วนประกอบ",
  decode: "ถอดความหมาย",
  context: "ชนิดคำจากบริบท",
  choose: "เลือกคำตามบริบท",
  trap: "กับดัก",
  cloze: "Cloze (บทอ่านเติมคำ)",
};
export const typeLabel = (t: string) => TYPE_LABEL[t] ?? t;

// ข้อมูลน้อยเกินไปไม่ควรสรุป
export const MIN_ASKED = 30;       // ข้อที่ออกให้ทำอย่างน้อยกี่ข้อ จึงแสดงอัตราพลาดของประเภทนั้น
export const MIN_LESSONS = 4;      // มีบทที่มีข้อมูลอย่างน้อยกี่บท จึงเลิกขึ้นป้าย "ข้อมูลเบื้องต้น"
export const MIN_STUDENTS = 5;     // บทที่มีนักเรียนทำอย่างน้อยกี่คน จึงนับเป็น "บทที่มีข้อมูล"
export const RETRY_FLAG = 3;       // ทำซ้ำกี่รอบขึ้นไปจึงติดธง
export const LOW_FIRST = 0.5;      // คะแนนรอบแรกต่ำกว่า 50% ติดธง

export interface WeakRow {
  key: string;
  room: string | null;
  no: number | null;
  name: string;
  progress: CourseProgress;
}

export interface TypeStat {
  type: string;
  label: string;
  asked: number;          // จำนวนข้อประเภทนี้ที่ออกให้ทำ (รวมทุกคน ทุกรอบ)
  missed: number;         // ตอบผิดกี่ครั้ง
  rate: number | null;    // missed / asked (null = ข้อมูลน้อยกว่า MIN_ASKED)
}
export interface QMiss {
  id: string;
  type: string;
  q: string;
  answer: string;
  people: number;
  times: number;
}
export interface Flag {
  hour: number;
  attempts: number;
  passed: boolean;
  firstPct: number | null; // คะแนนรอบแรก (0–1)
  reasons: ("retry" | "notpassed" | "lowfirst")[];
}
export interface WatchRow {
  key: string;
  room: string | null;
  no: number | null;
  name: string;
  flags: Flag[];
}
export interface LessonWeak {
  id: string;
  hour: number;
  titleTh: string;
  students: number;       // ทำแล้วกี่คน (นับเฉพาะผลที่นับ ไม่รวมทำล่วงหน้า)
  attempts: number;
  passed: number;
  firstAvgPct: number | null; // คะแนนรอบแรกเฉลี่ย (0–1)
  types: TypeStat[];      // เรียงอัตราพลาดมาก → น้อย (ประเภทที่ข้อมูลพอก่อน)
  top: QMiss[];           // ข้อที่พลาดมากที่สุด (สูงสุด 5)
}
export interface WeakReport {
  lessons: LessonWeak[];  // เฉพาะบทที่มีคนทำ
  types: TypeStat[];      // รวมทุกบท
  watch: WatchRow[];      // เรียงจากติดธงมาก → น้อย
  dataLessons: number;    // จำนวนบทที่มีข้อมูลพอ (นักเรียน ≥ MIN_STUDENTS)
  students: number;       // นักเรียนที่เคยทำอย่างน้อย 1 บท
  preliminary: boolean;   // true = ข้อมูลเบื้องต้น (บทที่มีข้อมูลพอ < MIN_LESSONS)
}

// v10.6: ใช้ ticketQuota (pool.ts) ที่เดียวกับตัวสุ่มรอบ — บทที่มี Cloze นับ cloze 3 ข้อ และ form น้อยลง 3 ข้อต่อรอบ
const quotaOf = (lesson: CourseLesson): Record<string, number> => ticketQuota(lesson);
const strip = (t: string) => t.replace(/\*\*/g, "");

// ผลที่นับได้: ทำแล้ว (attempts > 0) และไม่ใช่ผลที่ถูกรีเซ็ตเพราะทำล่วงหน้า (early) — ผลพวกนั้นมี missed ปนจากรอบที่ไม่นับ
const counted = (x: LessonProgress | undefined): x is LessonProgress => !!x && x.attempts > 0 && !x.early;

function mergeTypes(into: Record<string, { asked: number; missed: number }>, add: Record<string, { asked: number; missed: number }>) {
  for (const [t, v] of Object.entries(add)) {
    const a = (into[t] ||= { asked: 0, missed: 0 });
    a.asked += v.asked;
    a.missed += v.missed;
  }
}
function toTypeStats(m: Record<string, { asked: number; missed: number }>): TypeStat[] {
  return Object.entries(m)
    .map(([type, v]) => ({ type, label: typeLabel(type), asked: v.asked, missed: v.missed, rate: v.asked >= MIN_ASKED ? v.missed / v.asked : null }))
    .sort((a, b) => (b.rate ?? -1) - (a.rate ?? -1) || b.missed - a.missed);
}

export function buildWeakReport(course: Course, rows: WeakRow[]): WeakReport {
  const lessons: LessonWeak[] = [];
  const allTypes: Record<string, { asked: number; missed: number }> = {};
  const flagsBy = new Map<string, WatchRow>();
  const everyone = new Set<string>();

  for (const lesson of course.lessons) {
    if (lesson.skip) continue; // v10.8: บทที่ข้ามไม่อยู่ในรายงาน
    const quota = quotaOf(lesson);
    const qById = new Map(allQuestions(lesson).map((q) => [q.id, q] as const));
    const typeAgg: Record<string, { asked: number; missed: number }> = {};
    const qAgg: Record<string, { people: number; times: number }> = {};
    let students = 0, attempts = 0, passed = 0, firstSum = 0, firstN = 0;

    for (const r of rows) {
      const x = r.progress[lesson.id];
      if (!counted(x)) continue;
      students++;
      everyone.add(r.key);
      attempts += x.attempts;
      if (x.passed) passed++;
      const total = x.firstTotal ?? x.total;
      const firstPct = typeof x.first === "number" && total ? x.first / total : null;
      if (firstPct !== null) { firstSum += firstPct; firstN++; }

      // อัตราพลาดตามประเภท: ออกให้ทำ = จำนวนรอบ × quota ของประเภท
      for (const [t, n] of Object.entries(quota)) (typeAgg[t] ||= { asked: 0, missed: 0 }).asked += x.attempts * n;
      for (const [id, n] of Object.entries(x.missed ?? {})) {
        const q = qById.get(id);
        if (!q || !(n > 0)) continue;
        (typeAgg[q.type] ||= { asked: 0, missed: 0 }).missed += n;
        const a = (qAgg[id] ||= { people: 0, times: 0 });
        a.people += 1;
        a.times += n;
      }

      // ธงนักเรียนที่ควรดูแล
      const reasons: Flag["reasons"] = [];
      if (x.attempts >= RETRY_FLAG) reasons.push("retry");
      if (!x.passed) reasons.push("notpassed");
      if (firstPct !== null && firstPct < LOW_FIRST) reasons.push("lowfirst");
      if (reasons.length) {
        const w = flagsBy.get(r.key) ?? { key: r.key, room: r.room, no: r.no, name: r.name, flags: [] };
        w.flags.push({ hour: lesson.hour, attempts: x.attempts, passed: !!x.passed, firstPct, reasons });
        flagsBy.set(r.key, w);
      }
    }
    if (!students) continue;
    mergeTypes(allTypes, typeAgg);
    const top: QMiss[] = Object.entries(qAgg)
      .map(([id, v]) => {
        const q = qById.get(id)!;
        return { id, type: q.type, q: strip(q.q), answer: strip(q.options[q.answer] ?? ""), people: v.people, times: v.times };
      })
      .sort((a, b) => b.people - a.people || b.times - a.times)
      .slice(0, 5);
    lessons.push({
      id: lesson.id, hour: lesson.hour, titleTh: lesson.titleTh, students, attempts, passed,
      firstAvgPct: firstN ? firstSum / firstN : null,
      types: toTypeStats(typeAgg), top,
    });
  }

  const watch = Array.from(flagsBy.values()).sort(
    (a, b) => b.flags.length - a.flags.length || (a.room ?? "").localeCompare(b.room ?? "") || (a.no ?? 0) - (b.no ?? 0)
  );
  const dataLessons = lessons.filter((l) => l.students >= MIN_STUDENTS).length;
  return { lessons, types: toTypeStats(allTypes), watch, dataLessons, students: everyone.size, preliminary: dataLessons < MIN_LESSONS };
}

export const pct = (x: number | null | undefined) => (x == null ? "–" : `${Math.round(x * 100)}%`);
