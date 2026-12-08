// app/lib/sync.ts
// ─────────────────────────────────────────────────────────────
// ส่งข้อมูลขึ้นระบบ (Firestore) แบบไม่สะดุด — ใช้ร่วมกันทั้งห้อง 📚 และ 🧩
//   - ส่งทีละครั้งต่อนักเรียน 1 คน (ไม่ต่อคิวซ้อนกัน) · ครั้งถัดไปเริ่มหลังครั้งก่อนจบ
//   - เน็ตช้า: ไม่ตัดสินว่า "ล้มเหลว" ทันที → แจ้ง "กำลังส่ง…" แล้วรอผลจริงต่อ (ระบบส่งต่อเองเบื้องหลัง)
//   - แยกสาเหตุที่ส่งไม่ได้ (เน็ต / ใบยืนยันแอป / ที่เก็บเต็ม / โควตา) เพื่อบอกนักเรียนตรง ๆ
//   - เวลาของเซิร์ฟเวอร์ (ใช้ล็อกบทตามวันเรียน — แก้นาฬิกาในมือถือไม่ได้ผล)
// ─────────────────────────────────────────────────────────────
import { refreshAppCheck } from "./firebase";

// สาเหตุที่ส่งไม่สำเร็จ
//   offline = เน็ตหลุด/ช้ามาก · verify = ใบยืนยันแอปไม่ผ่าน · full = ที่เก็บข้อมูลของอีเมลนี้เต็ม
//   quota = ระบบใช้โควตาฟรีของวันนี้หมด · error = อื่น ๆ
export type SyncIssue = "offline" | "verify" | "full" | "quota" | "error";
export type SyncState = "idle" | "saving" | "slow" | "ok" | SyncIssue;

export function classifyError(e: unknown): SyncIssue {
  const code = String((e as { code?: string })?.code || "");
  const msg = String((e as { message?: string })?.message || e || "").toLowerCase();
  if (typeof navigator !== "undefined" && navigator.onLine === false) return "offline";
  if (msg.includes("index entries") || msg.includes("maximum allowed size") || msg.includes("exceeds the maximum")) return "full";
  if (code === "permission-denied" || code === "unauthenticated" || code.startsWith("appCheck/") || msg.includes("app check") || msg.includes("appcheck")) return "verify";
  if (code === "resource-exhausted" || msg.includes("quota")) return "quota";
  if (code === "unavailable" || code === "deadline-exceeded" || msg === "timeout" || msg.includes("offline") || msg.includes("network")) return "offline";
  return "error";
}

// รหัสสั้นสำหรับนักเรียนถ่ายรูปส่งครู
export const ISSUE_CODE: Record<SyncIssue, string> = { offline: "N1", verify: "V2", full: "F3", quota: "Q4", error: "E5" };

// ข้อความบอกนักเรียน (สั้น อ่านเข้าใจทันที)
export function issueText(s: SyncState): string {
  switch (s) {
    case "saving":
      return "⏳ กำลังส่งผลขึ้นระบบ…";
    case "slow":
      return "⏳ เน็ตช้า กำลังส่งอยู่ — ทำต่อได้เลย ระบบจะขึ้น ✓ เองเมื่อส่งถึง";
    case "ok":
      return "✓ ส่งผลขึ้นระบบแล้ว";
    case "offline":
      return `⚠️ ยังส่งไม่ได้ เพราะเน็ตหลุดหรือช้ามาก — ผลอยู่ในเครื่องแล้ว ระบบจะลองส่งให้เองเรื่อย ๆ (รหัส ${ISSUE_CODE.offline})`;
    case "verify":
      return `⚠️ ระบบยืนยันแอปไม่ผ่าน — ปิดแท็บนี้แล้วเปิดเว็บใหม่ (ไม่ใช่แค่รีเฟรช) ผลในเครื่องจะส่งขึ้นให้เอง (รหัส ${ISSUE_CODE.verify})`;
    case "full":
      return `⚠️ ที่เก็บข้อมูลของอีเมลนี้เต็ม — แจ้งครู ผลยังอยู่ในเครื่อง ไม่หาย (รหัส ${ISSUE_CODE.full})`;
    case "quota":
      return `⚠️ ระบบรับข้อมูลวันนี้ครบโควตาแล้ว — ผลอยู่ในเครื่อง จะส่งให้เองเมื่อเปิดห้องนี้วันถัดไป (รหัส ${ISSUE_CODE.quota})`;
    case "error":
      return `⚠️ ส่งไม่สำเร็จ — ผลอยู่ในเครื่องแล้ว กด "ส่งอีกครั้ง" หรือแจ้งครู (รหัส ${ISSUE_CODE.error})`;
    default:
      return "";
  }
}
export const isIssue = (s: SyncState): s is SyncIssue => s === "offline" || s === "verify" || s === "full" || s === "quota" || s === "error";

// ── ส่งทีละครั้งต่อ key (เช่น อีเมลนักเรียน) ──
const chains: Record<string, Promise<unknown>> = {};
export function serial<T>(key: string, fn: () => Promise<T>): Promise<T> {
  const prev = chains[key] ?? Promise.resolve();
  const run = prev.catch(() => undefined).then(fn);
  chains[key] = run.catch(() => undefined);
  return run;
}

// รอผลการเขียน: แจ้ง "ช้า" หลัง slowMs · ยอมแพ้ (รายงานว่าเน็ตหลุด) หลัง giveUpMs — การเขียนจริงยังส่งต่อเบื้องหลัง
export async function awaitWrite(
  p: Promise<unknown>,
  opt: { slowMs?: number; giveUpMs?: number; onSlow?: () => void } = {}
): Promise<{ ok: true } | { ok: false; issue: SyncIssue }> {
  const { slowMs = 8000, giveUpMs = 40000, onSlow } = opt;
  let slowT: ReturnType<typeof setTimeout> | undefined;
  let giveT: ReturnType<typeof setTimeout> | undefined;
  try {
    await new Promise<void>((resolve, reject) => {
      slowT = setTimeout(() => onSlow?.(), slowMs);
      giveT = setTimeout(() => reject(new Error("timeout")), giveUpMs);
      p.then(() => resolve(), reject);
    });
    return { ok: true };
  } catch (e) {
    console.error("write failed:", e);
    return { ok: false, issue: classifyError(e) };
  } finally {
    if (slowT) clearTimeout(slowT);
    if (giveT) clearTimeout(giveT);
  }
}

// ก่อนส่ง: ต่ออายุใบยืนยันแอป · ถ้าต่ออายุไม่ผ่าน ยังลองส่ง (ระบบอาจไม่บังคับ) แต่ถ้าส่งไม่ผ่านจะบอกว่าเป็นเรื่องใบยืนยัน
export async function ensureVerified(): Promise<boolean> {
  try {
    return await refreshAppCheck();
  } catch {
    return true;
  }
}
export async function verifiedWrite(
  start: () => Promise<unknown>,
  onSlow?: () => void
): Promise<{ ok: true } | { ok: false; issue: SyncIssue }> {
  const tokenOk = await ensureVerified();
  const r = await awaitWrite(start(), { onSlow });
  if (!r.ok && !tokenOk && r.issue !== "full" && r.issue !== "quota") return { ok: false, issue: "verify" };
  return r;
}

// ── เวลาของเซิร์ฟเวอร์ ──
let clockOffset: number | null = null;
let clockPromise: Promise<number> | null = null;
export function serverNow(): number {
  return Date.now() + (clockOffset ?? 0);
}
export function syncClock(): Promise<number> {
  if (clockOffset !== null) return Promise.resolve(clockOffset);
  if (clockPromise) return clockPromise;
  clockPromise = (async () => {
    try {
      const t0 = Date.now();
      const res = await fetch("/api/time", { cache: "no-store" });
      const j = (await res.json()) as { now?: number };
      const t1 = Date.now();
      if (typeof j.now === "number") clockOffset = j.now - (t0 + t1) / 2;
    } catch {
      /* ใช้นาฬิกาเครื่องไปก่อน */
    }
    clockPromise = null;
    return clockOffset ?? 0;
  })();
  return clockPromise;
}
// วันที่ (YYYY-MM-DD) ตามเวลาเซิร์ฟเวอร์ ในเขตเวลาประเทศไทย
export function serverToday(): string {
  const d = new Date(serverNow() + 7 * 3600000);
  return d.toISOString().slice(0, 10);
}

// ── บทที่ครูเปิดให้ล่วงหน้า (รายคน) — เก็บใน students/{email}.unlock = { decoder: 5, v300: 3, ... } ──
const unlockKey = (email: string) => `unlock:${email.trim().toLowerCase()}`;
export type UnlockMap = Record<string, number>;
export function loadLocalUnlock(email: string): UnlockMap {
  try {
    return JSON.parse(localStorage.getItem(unlockKey(email)) || "{}") as UnlockMap;
  } catch {
    return {};
  }
}
export function saveLocalUnlock(email: string, u: unknown) {
  if (!u || typeof u !== "object") return;
  try {
    localStorage.setItem(unlockKey(email), JSON.stringify(u));
  } catch {
    /* ไม่เป็นไร */
  }
}

// วันเปิดบท = วันจันทร์ของสัปดาห์ในแผน + วันเรียนของห้อง (0 = จันทร์ ... 4 = ศุกร์) + สัปดาห์ที่ห้องนั้นเลื่อน (v10.1 · extraWeeks)
export function openDay(
  start: string | undefined,
  room: string | null | undefined,
  classDays?: Record<string, number>,
  extraWeeks = 0
): string | null {
  if (!start) return null;
  const off = (room && classDays?.[room]) || 0;
  const [y, m, d] = start.split("-").map(Number);
  const t = new Date(Date.UTC(y, m - 1, d + off + 7 * extraWeeks));
  return t.toISOString().slice(0, 10);
}

// ── v10.1 · เลื่อนวันเปิดบทรายห้อง ──
// ตารางอยู่ในไฟล์คอร์ส (data/*.json → roomShift) รูปแบบ { "4/2": { "3": 1, "4": 1 } }
//   = ห้อง 4/2 เปิดบทที่ 3 และ 4 ช้ากว่าปฏิทินกลาง 1 สัปดาห์ (เช่น สัปดาห์ที่ 3 ใช้ทำ Pretest จึงสอนบท 3 ในสัปดาห์ที่ 4)
//   ห้อง/บทที่ไม่อยู่ในตาราง = ไม่เลื่อน (0) · ค่าติดลบ = เปิดเร็วขึ้น · ใช้ได้เฉพาะจำนวนเต็มสัปดาห์
//   แก้การเลื่อนทีหลัง = แก้ตัวเลขในไฟล์ JSON ที่เดียว ไม่ต้องแก้โค้ด
export type RoomShift = Record<string, Record<string, number>>;
export function shiftWeeksOf(roomShift: RoomShift | undefined | null, room: string | null | undefined, no: number): number {
  const w = room ? roomShift?.[room]?.[String(no)] : undefined;
  return typeof w === "number" && Number.isFinite(w) ? Math.trunc(w) : 0;
}
// v10.9 · วันเปิดบทรายห้องแบบระบุวันที่ตรง ๆ (YYYY-MM-DD) — ใช้เมื่อครูต้องการให้ห้องใดห้องหนึ่งเปิดบทนั้น "ตั้งแต่วันที่กำหนด" โดยไม่รอวันเรียนของห้อง
//   ตารางอยู่ในไฟล์คอร์ส (data/*.json → roomOpen) รูปแบบ { "6/1": { "6": "2026-12-08" } } = ห้อง 6/1 เปิดบทที่ 6 วันที่ 8 ธ.ค. 2569
//   มีผลแทนทั้งวันเรียนของห้องและ roomShift ของบทนั้น · ห้อง/บทที่ไม่อยู่ในตาราง หรือรูปแบบวันที่ผิด = ใช้วันเปิดตามปกติ · ลบคีย์ออก = กลับเป็นปกติ
export type RoomOpen = Record<string, Record<string, string>>;
const ISO_DAY = /^\d{4}-\d{2}-\d{2}$/;
export function fixedOpenOf(roomOpen: RoomOpen | undefined | null, room: string | null | undefined, no: number): string | null {
  const v = room ? roomOpen?.[room]?.[String(no)] : undefined;
  if (typeof v !== "string" || !ISO_DAY.test(v)) return null;
  const t = Date.parse(`${v}T00:00:00Z`);
  return Number.isFinite(t) && new Date(t).toISOString().slice(0, 10) === v ? v : null; // กันวันที่ไม่มีจริง เช่น 2026-02-30
}
// วันเปิดบท no ของห้อง room ตามคอร์สนี้ (รวมวันเรียนของห้อง + การเลื่อนรายห้อง + วันเปิดที่ระบุตรง ๆ)
export function openDayOf(
  course: { classDays?: Record<string, number>; roomShift?: RoomShift; roomOpen?: RoomOpen } | undefined | null,
  start: string | undefined,
  room: string | null | undefined,
  no: number
): string | null {
  if (!start) return null;
  const fixed = fixedOpenOf(course?.roomOpen, room, no);
  if (fixed) return fixed;
  return openDay(start, room, course?.classDays, shiftWeeksOf(course?.roomShift, room, no));
}
const TH_MONTH = ["ม.ค.", "ก.พ.", "มี.ค.", "เม.ย.", "พ.ค.", "มิ.ย.", "ก.ค.", "ส.ค.", "ก.ย.", "ต.ค.", "พ.ย.", "ธ.ค."];
const TH_DAY = ["อาทิตย์", "จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์"];
export function thaiDate(day: string): string {
  const [y, m, d] = day.split("-").map(Number);
  const wd = new Date(Date.UTC(y, m - 1, d)).getUTCDay();
  return `วัน${TH_DAY[wd]}ที่ ${d} ${TH_MONTH[m - 1]}`;
}
const TH_DAY_SHORT = ["อา.", "จ.", "อ.", "พ.", "พฤ.", "ศ.", "ส."];
export function thaiShort(day: string): string {
  const [y, m, d] = day.split("-").map(Number);
  const wd = new Date(Date.UTC(y, m - 1, d)).getUTCDay();
  return `${TH_DAY_SHORT[wd]} ${d} ${TH_MONTH[m - 1]}`;
}

// ช่วงวันที่ของสัปดาห์เรียน (จันทร์–ศุกร์) เช่น "23–27 พ.ย." · "30 พ.ย.–4 ธ.ค." — ใช้เมื่อห้องเลื่อนสัปดาห์ (v10.1)
export function weekRangeText(monday: string, extraWeeks = 0): string {
  const [y, m, d] = monday.split("-").map(Number);
  const a = new Date(Date.UTC(y, m - 1, d + 7 * extraWeeks));
  const b = new Date(Date.UTC(y, m - 1, d + 7 * extraWeeks + 4));
  const am = a.getUTCMonth(), bm = b.getUTCMonth();
  return am === bm
    ? `${a.getUTCDate()}–${b.getUTCDate()} ${TH_MONTH[am]}`
    : `${a.getUTCDate()} ${TH_MONTH[am]}–${b.getUTCDate()} ${TH_MONTH[bm]}`;
}
