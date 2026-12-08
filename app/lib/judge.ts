// app/lib/judge.ts — ตัวตัดสินเดียวของ "ผลที่ทำก่อนวันเปิดของห้อง" (v10.3 · 2 ธ.ค. 2569)
//   ใช้ร่วมกันทุกจุด: ห้องบทเรียน (นักเรียน) · หน้าครู · งานค้าง · ตัวล้างผลล่วงหน้า — เพื่อให้ "หลังบ้านเขียว = นักเรียนเห็นผ่าน"
//   (เดิมกติกานี้เขียนแยกหลายจุด)
//
//   counted = นับตามปกติ · early = ทำล่วงหน้า ไม่นับ ต้องทำใหม่ (สัปดาห์ 3+) · graced = สัปดาห์ 1–2 อนุโลมนับผ่าน
//   legacy  = ทำถูกต้องตามตารางเดิม ก่อนครูเลื่อนวันเปิด (roomShift) → นับผ่านพร้อมป้าย "อ" · ไม่ตัดสินย้อนหลัง
//             เกณฑ์: ห้องนั้นมีการเลื่อนบทนี้ + ทำก่อนเวลา roomShiftFrom ที่ตารางเลื่อนขึ้นระบบจริง + ไม่ก่อนวันเปิดตามตารางเดิม
import { GRACE_UNTIL, thaiDayOf } from "./early";
import { openDay, openDayOf, shiftWeeksOf, type RoomOpen, type RoomShift } from "./sync";

export type JudgeCourse = { classDays?: Record<string, number>; roomShift?: RoomShift; roomShiftFrom?: Record<string, string>; roomOpen?: RoomOpen };
export type Verdict = "counted" | "early" | "graced" | "legacy";
export type ResultTimes = { firstAt?: number; passedAt?: number; lastAt?: number };

// เวลาที่ใช้ตัดสินว่าทำก่อนวันเปิดหรือไม่ = เวลาทำรอบแรก (ไม่มี → เวลาผ่าน → เวลาล่าสุด)
export const resultAt = (x: ResultTimes) => x.firstAt ?? x.passedAt ?? x.lastAt ?? 0;

// เวลา (ms) ที่ตารางเลื่อนของห้องนี้ขึ้นระบบจริง · ไม่มี = null
export function shiftFromMs(course: JudgeCourse | undefined | null, room: string | null | undefined): number | null {
  const s = room ? course?.roomShiftFrom?.[room] : undefined;
  const t = s ? Date.parse(s) : NaN;
  return Number.isFinite(t) ? t : null;
}

export function judgeResult(
  course: JudgeCourse | undefined | null,
  start: string | undefined,
  room: string | null | undefined,
  no: number,
  x: ResultTimes,
  unlocked: boolean
): Verdict {
  const at = resultAt(x);
  const day = thaiDayOf(at);
  const open = openDayOf(course, start, room, no);
  if (!day || !open || unlocked || !(day < open)) return "counted";
  const from = shiftFromMs(course, room);
  if (from !== null && at < from && shiftWeeksOf(course?.roomShift, room, no) !== 0) {
    const old = openDay(start, room, course?.classDays, 0); // ตารางเดิม (ก่อนเลื่อน)
    if (!old || !(day < old)) return "legacy";
  }
  return no > GRACE_UNTIL ? "early" : "graced";
}
