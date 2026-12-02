// app/lib/barsReport.ts — สรุปผลตรวจแถบดำให้หน้าครู (v10.4 · 2 ธ.ค. 2569)
// ─────────────────────────────────────────────────────────────
// ใช้ตัดสินใจก่อนเปลี่ยนโหมดจาก "บันทึกอย่างเดียว" เป็น "บังคับ":
//   • รอบที่ใช้กล้องและตรวจแถบดำแล้ว (มีคีย์ gx · 0 = ไม่พบ) กี่รอบ  • พบแถบดำกี่รอบ/กี่คน  • ใครบ้าง/นานเท่าไร/ชื่อกล้อง
// ฟังก์ชันล้วน ไม่แตะ Firestore → ทดสอบตรง ๆ
// ─────────────────────────────────────────────────────────────
export interface BarsRec {
  cm?: string;
  gx?: number;
  gxa?: number;
  gdn?: string;
  firstAt?: number; // บทเรียน (courses): เวลาทำรอบแรก
  at?: number;      // ชุดคำศัพท์ (v300.sets): เวลาผ่าน
}
export interface BarsDoc {
  id: string;
  name?: string;
  hidden?: boolean;
  courses?: Record<string, Record<string, BarsRec | undefined> | undefined>;
  v300?: { sets?: Record<string, BarsRec | undefined> };
}
export interface BarsPerson {
  id: string;
  name: string;
  rounds: number;   // รอบที่ตรวจแล้ว
  hitRounds: number; // รอบที่พบแถบดำ
  events: number;   // รวมจำนวนครั้ง
  ms: number;       // เวลารวมที่ภาพมีแถบดำ
  device: string;   // ชื่อกล้องที่เข้าข่ายกล้องเสมือน (ว่าง = ไม่เข้าข่าย)
  lastAt: number;
}
export interface BarsSummary {
  rounds: number;      // รอบกล้องที่ตรวจแล้วทั้งหมด
  hitRounds: number;
  people: number;      // จำนวนคนที่พบแถบดำอย่างน้อย 1 รอบ
  peopleChecked: number;
  devices: number;     // จำนวนคนที่ชื่อกล้องเข้าข่ายกล้องเสมือน
  list: BarsPerson[];  // เรียงตามจำนวนครั้ง มากไปน้อย
}

const isCfg = (id: string) => id.startsWith("cfg:") || id.startsWith("ex:");
export function summarizeBars(docs: BarsDoc[], since = 0): BarsSummary {
  const out: BarsSummary = { rounds: 0, hitRounds: 0, people: 0, peopleChecked: 0, devices: 0, list: [] };
  for (const d of docs) {
    if (!d || d.hidden || isCfg(d.id)) continue;
    const recs: BarsRec[] = [];
    for (const lessons of Object.values(d.courses || {})) for (const r of Object.values(lessons || {})) if (r) recs.push(r);
    for (const r of Object.values(d.v300?.sets || {})) if (r) recs.push(r);
    const p: BarsPerson = { id: d.id, name: d.name || d.id, rounds: 0, hitRounds: 0, events: 0, ms: 0, device: "", lastAt: 0 };
    for (const r of recs) {
      if (r.cm !== "cam" || typeof r.gx !== "number") continue; // ไม่ใช้กล้อง หรือเป็นรอบก่อน v10.4 → ไม่นับ
      const at = r.firstAt ?? r.at ?? 0;
      if (since && at && at < since) continue;
      p.rounds++;
      if (r.gx > 0) {
        p.hitRounds++;
        p.events += r.gx;
        p.ms += r.gxa ?? 0;
        p.lastAt = Math.max(p.lastAt, at);
      }
      if (r.gdn) p.device = r.gdn;
    }
    if (!p.rounds) continue;
    out.rounds += p.rounds;
    out.hitRounds += p.hitRounds;
    out.peopleChecked++;
    if (p.hitRounds) out.people++;
    if (p.device) out.devices++;
    if (p.hitRounds || p.device) out.list.push(p);
  }
  out.list.sort((a, b) => b.events - a.events || b.hitRounds - a.hitRounds || (a.name < b.name ? -1 : 1));
  return out;
}
