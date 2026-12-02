// app/lib/letterbox.ts — ตรวจ "แถบดำ" ในภาพกล้อง (v10.4 · 2 ธ.ค. 2569)
// ─────────────────────────────────────────────────────────────
// ที่มา: นักเรียนใช้กล้องเสมือน (เช่น OBS Virtual Camera) ส่งภาพ 16:9 เข้ากรอบ 4:3 → ภาพมีแถบดำบน–ล่าง (หรือซ้าย–ขวา)
//   พื้นที่ดำนั้นเป็น "ที่ซ่อน" ที่ชั้นตรวจใบหน้า / ตา–หน้าผาก / มือถือ ไม่ได้ดู (ตรวจเฉพาะส่วนที่เห็นภาพ)
// ไฟล์นี้เป็นฟังก์ชันล้วน (ไม่แตะ DOM / Firestore) → ทดสอบด้วยภาพสังเคราะห์ได้ตรง ๆ
//
// หลักตัดสิน (เข้มงวด เพื่อไม่ทักผิดห้องมืด/เสื้อดำ):
//   • แถวดำ = ทั้งแถว "มืดและเรียบสนิท" (เฉลี่ย ≤ BLACK_MEAN และ ส่วนเบี่ยงเบนมาตรฐาน ≤ BLACK_SD)
//       แถบดำดิจิทัลมีค่า ≈ 0 ทั้งแถว · ของจริง (ผนังมืด/เสื้อดำ/ฝาปิดเลนส์) มี noise ของเซนเซอร์ + เนื้อผ้า จึงไม่เรียบขนาดนั้น
//   • ต้องมีแถบทั้ง "บนและล่าง" (หรือ "ซ้ายและขวา") หนาอย่างน้อย BAR_MIN · ไม่เกิน BAR_MAX ของภาพ · และใกล้เคียงกัน (BAR_SYM)
//       letterbox จริงสมมาตร (16:9 ใน 4:3 = 12.5% ข้างละ · 2.39:1 ใน 16:9 ≈ 12.8%)
//   • ส่วนกลางต้องมีภาพจริง (สว่างพอและมีรายละเอียด) — ภาพดำทั้งภาพ (ปิดเลนส์) ไม่ใช่แถบดำ ชั้น "ไม่พบใบหน้า" จัดการอยู่แล้ว
// ข้อจำกัด: แถบดำข้างเดียว / แถบที่ถูกเติมด้วยภาพอื่น ยังไม่ตรวจ (ขั้นถัดไป: ตรวจแถบที่ "นิ่งผิดธรรมชาติ")
// ─────────────────────────────────────────────────────────────
export const BARS_W = 96;       // กว้างของภาพที่ย่อมาตรวจ (สูงตามสัดส่วนภาพ)
export const BAR_MIN = 0.06;    // แถบหนาอย่างน้อย 6% ของภาพ (letterbox ปกติ ≥ 12%)
export const BAR_MAX = 0.32;    // เกินนี้ไม่ใช่ letterbox (น่าจะเป็นห้องมืด/ภาพเกือบดำ)
export const BAR_SYM = 0.5;     // แถบบาง/หนา ≥ 0.5 (สมมาตรโดยประมาณ)
export const BLACK_MEAN = 20;   // แถวดำ: ความสว่างเฉลี่ยไม่เกิน (0–255)
export const BLACK_SD = 1.5;    // แถวดำ: ส่วนเบี่ยงเบนมาตรฐานในแถวไม่เกิน (เรียบสนิท)
export const CONTENT_MEAN = 25; // ส่วนกลางต้องสว่างเฉลี่ยอย่างน้อย
export const CONTENT_SD = 8;    // ส่วนกลางต้องมีรายละเอียด (ส่วนเบี่ยงเบนมาตรฐาน) อย่างน้อย

export type BarsDir = "h" | "v" | null; // h = แถบบน–ล่าง (letterbox) · v = แถบซ้าย–ขวา (pillarbox)
export interface BarsResult {
  bars: boolean;
  dir: BarsDir;
  top: number;    // สัดส่วนความสูงที่เป็นแถบดำจากขอบบน (0–1)
  bottom: number;
  left: number;   // สัดส่วนความกว้างที่เป็นแถบดำจากขอบซ้าย (0–1)
  right: number;
  content: number; // ความสว่างเฉลี่ยของส่วนกลาง (ไว้ดูตอนปรับค่า)
}
const NONE: BarsResult = { bars: false, dir: null, top: 0, bottom: 0, left: 0, right: 0, content: 0 };

// RGBA → ความสว่าง (0–255) ต่อพิกเซล
export function lumaFromRGBA(rgba: ArrayLike<number>, w: number, h: number): Uint8Array {
  const out = new Uint8Array(w * h);
  for (let i = 0; i < out.length; i++) out[i] = (299 * rgba[i * 4] + 587 * rgba[i * 4 + 1] + 114 * rgba[i * 4 + 2]) / 1000;
  return out;
}

// นับแถว/คอลัมน์ดำที่ติดขอบจากหัว (a) และท้าย (b)
function edges(n: number, isBlack: (i: number) => boolean): [number, number] {
  let a = 0;
  while (a < n && isBlack(a)) a++;
  let b = 0;
  while (b < n - a && isBlack(n - 1 - b)) b++;
  return [a, b];
}
const sdOf = (sum: number, sq: number, n: number) => Math.sqrt(Math.max(0, sq / n - (sum / n) * (sum / n)));

export function detectBars(luma: ArrayLike<number>, w: number, h: number): BarsResult {
  if (w < 16 || h < 16 || luma.length < w * h) return NONE;
  const rowSum = new Float64Array(h), rowSq = new Float64Array(h);
  const colSum = new Float64Array(w), colSq = new Float64Array(w);
  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const v = luma[y * w + x];
      rowSum[y] += v;
      rowSq[y] += v * v;
      colSum[x] += v;
      colSq[x] += v * v;
    }
  }
  const rowBlack = (y: number) => rowSum[y] / w <= BLACK_MEAN && sdOf(rowSum[y], rowSq[y], w) <= BLACK_SD;
  const colBlack = (x: number) => colSum[x] / h <= BLACK_MEAN && sdOf(colSum[x], colSq[x], h) <= BLACK_SD;
  const [t, b] = edges(h, rowBlack);
  const [l, r] = edges(w, colBlack);
  const res: BarsResult = { bars: false, dir: null, top: t / h, bottom: b / h, left: l / w, right: r / w, content: 0 };

  // ส่วนกลางมีภาพจริงไหม (คำนวณจากผลรวมที่เตรียมไว้)
  const centre = (from: number, to: number, sums: Float64Array, sqs: Float64Array, per: number) => {
    let s = 0, q = 0;
    for (let i = from; i < to; i++) {
      s += sums[i];
      q += sqs[i];
    }
    const n = (to - from) * per;
    return n > 0 ? { mean: s / n, sd: sdOf(s, q, n) } : { mean: 0, sd: 0 };
  };
  const symmetric = (a: number, c: number) => a >= BAR_MIN && c >= BAR_MIN && a <= BAR_MAX && c <= BAR_MAX && Math.min(a, c) / Math.max(a, c) >= BAR_SYM;

  if (t + b < h && symmetric(res.top, res.bottom)) {
    const c = centre(t, h - b, rowSum, rowSq, w);
    res.content = c.mean;
    if (c.mean >= CONTENT_MEAN && c.sd >= CONTENT_SD) return { ...res, bars: true, dir: "h" };
  }
  if (l + r < w && symmetric(res.left, res.right)) {
    const c = centre(l, w - r, colSum, colSq, h);
    res.content = c.mean;
    if (c.mean >= CONTENT_MEAN && c.sd >= CONTENT_SD) return { ...res, bars: true, dir: "v" };
  }
  return res;
}

// ชื่ออุปกรณ์กล้องที่เข้าข่าย "กล้องเสมือน/โปรแกรมส่งภาพ" — บันทึกชื่อให้ครูดูเท่านั้น (ไม่ใช้ตัดสิน · ชื่ออุปกรณ์เปลี่ยนเองได้)
const VIRTUAL_RE = /\bobs\b|virtual|manycam|snap\s*camera|xsplit|droidcam|iriun|epoccam|\bcamo\b|nvidia broadcast|vcam|splitcam|streamlabs|youcam|webcamoid|mmhmm|chromacam|\bndi\b|v4l2loopback|screen capture/i;
export function virtualCamName(label: string | null | undefined): string {
  const s = (label || "").replace(/\s+/g, " ").trim();
  return s && VIRTUAL_RE.test(s) ? s.slice(0, 40) : "";
}
