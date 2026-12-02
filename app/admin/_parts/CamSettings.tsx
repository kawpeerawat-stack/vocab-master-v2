"use client";
// app/admin/_parts/CamSettings.tsx — ⏱️ ตั้งค่ากล้อง (12 พ.ย. 2569 · v10.4 เพิ่มโหมดตรวจแถบดำ 2 ธ.ค. 2569)
//   1) เวลาบังหน้าก่อนนับ 1 ครั้ง · ค่าเริ่มต้น 1.5 วินาที · ปรับได้ 1.0–3.0 วินาที · หน้านักเรียนอ่านค่านี้ตอน "เปิดกล้อง"
//      (เครื่องที่เปิดกล้องค้างอยู่แล้ว จะได้ค่าใหม่เมื่อเปิดกล้องครั้งถัดไป)
//      ใช้เฉพาะ "บังตา–หน้าผาก/ไม่พบหน้า" · การเห็นมือถือในภาพไม่ใช้ค่านี้
//   2) v10.4: โหมดตรวจ "แถบดำ" ในภาพกล้อง (กล้องเสมือนที่ซ่อนกล้องซ้อนไว้ในแถบดำ)
//      ปิด / บันทึกอย่างเดียว (ค่าเริ่มต้น) / บังคับ · + สรุปผลที่ตรวจพบไว้ตัดสินใจก่อนเปลี่ยนเป็นบังคับ
import React, { useEffect, useMemo, useState } from "react";
import { BARS_MODE_DEFAULT, COVER_MS_DEFAULT, COVER_MS_MAX, COVER_MS_MIN, COVER_MS_STEP, clampCoverMs, fetchCamCfg, saveBarsMode, saveCoverMs, type BarsMode } from "../../lib/camSettings";
import { summarizeBars, type BarsDoc } from "../../lib/barsReport";

const PRESETS: { ms: number; label: string; hint: string }[] = [
  { ms: 1000, label: "1.0", hint: "เข้มสุด · เสี่ยงทักผิดตอนกะพริบตา/ส่ายหน้า" },
  { ms: 1200, label: "1.2", hint: "เข้ม" },
  { ms: 1500, label: "1.5", hint: "แนะนำ (ค่าเริ่มต้น)" },
  { ms: 2000, label: "2.0", hint: "ผ่อนปรน · ใช้เมื่อยังทักผิดบ่อย" },
  { ms: 2500, label: "2.5", hint: "ผ่อนปรนมาก" },
  { ms: 3000, label: "3.0", hint: "ผ่อนปรนสุด · เด็กมีเวลาก้มดูของใต้โต๊ะได้" },
];
const BARS_MODES: { mode: BarsMode; label: string; hint: string }[] = [
  { mode: "off", label: "ปิด", hint: "ไม่ตรวจแถบดำเลย" },
  { mode: "log", label: "บันทึกอย่างเดียว", hint: "แนะนำช่วงแรก · ตรวจและบันทึกให้ครูดู นักเรียนไม่เห็นอะไรเปลี่ยน ไม่ข้ามข้อ ไม่หักคะแนน" },
  { mode: "enforce", label: "บังคับ", hint: "ภาพมีแถบดำ → เริ่มรอบไม่ได้ (ยกมือเรียกครูกรอกรหัสได้) · ระหว่างรอบนับเหมือนบังหน้า (ข้ามข้อ + ซ่อนโจทย์จนแถบหาย)" },
];
const BARS_TH: Record<BarsMode, string> = { off: "ปิด", log: "บันทึกอย่างเดียว", enforce: "บังคับ" };

const fmt = (ms: number) => (ms / 1000).toFixed(1);
const fmtSec = (ms: number) => (ms < 60000 ? `${Math.round(ms / 1000)} วิ` : `${(ms / 60000).toFixed(1)} นาที`);
const DAY = 86400000;

export function CamSettings({ docs }: { docs?: BarsDoc[] }) {
  const [open, setOpen] = useState(false);
  const [saved, setSaved] = useState<number | null>(null); // ค่าที่บันทึกอยู่ในระบบ
  const [savedAt, setSavedAt] = useState<number | null>(null);
  const [val, setVal] = useState(COVER_MS_DEFAULT);
  const [load, setLoad] = useState<"idle" | "ok" | "fail">("idle"); // idle = ยังไม่ได้อ่าน/กำลังอ่าน
  const [msg, setMsg] = useState<{ ok: boolean; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const [openedAt] = useState(() => Date.now()); // เวลาตอนเปิดหน้านี้ (ใช้นับ "ตั้งโหมดมากี่วันแล้ว")
  // v10.4: โหมดแถบดำ
  const [barsSaved, setBarsSaved] = useState<BarsMode>(BARS_MODE_DEFAULT);
  const [barsVal, setBarsVal] = useState<BarsMode>(BARS_MODE_DEFAULT);
  const [barsAt, setBarsAt] = useState<number | null>(null);
  const [barsMsg, setBarsMsg] = useState<{ ok: boolean; text: string } | null>(null);
  const [barsBusy, setBarsBusy] = useState(false);

  useEffect(() => {
    if (!open || load !== "idle") return;
    let alive = true;
    fetchCamCfg(8000).then((c) => {
      if (!alive) return;
      if (!c) {
        setLoad("fail");
        return;
      }
      setSaved(c.coverMs);
      setSavedAt(c.updatedAt);
      setVal(c.coverMs);
      setBarsSaved(c.barsMode);
      setBarsVal(c.barsMode);
      setBarsAt(c.barsAt);
      setLoad("ok");
    });
    return () => {
      alive = false;
    };
  }, [open, load]);

  const dirty = saved !== val;
  const barsDirty = barsSaved !== barsVal;
  // สรุปผลตรวจแถบดำ: นับเฉพาะรอบหลังตั้งโหมดนี้ (ถ้ามีเวลาที่ตั้ง) — เปิดแผงแล้วเท่านั้นจึงคำนวณ
  const summary = useMemo(() => (open && docs ? summarizeBars(docs, barsAt ?? 0) : null), [open, docs, barsAt]);
  const days = barsAt ? Math.floor((openedAt - barsAt) / DAY) : null;

  async function save() {
    setBusy(true);
    setMsg(null);
    const err = await saveCoverMs(val);
    setBusy(false);
    if (err) {
      setMsg({ ok: false, text: `บันทึกไม่สำเร็จ (${err}) — ตรวจอินเทอร์เน็ตแล้วลองใหม่` });
      return;
    }
    setSaved(val);
    setSavedAt(Date.now());
    setLoad("ok");
    setMsg({ ok: true, text: `บันทึกแล้ว: บังหน้านาน ${fmt(val)} วินาที จึงนับ 1 ครั้ง — มีผลกับนักเรียนที่เปิดกล้องครั้งถัดไป` });
  }
  async function saveBars() {
    setBarsBusy(true);
    setBarsMsg(null);
    const err = await saveBarsMode(barsVal);
    setBarsBusy(false);
    if (err) {
      setBarsMsg({ ok: false, text: `บันทึกไม่สำเร็จ (${err}) — ตรวจอินเทอร์เน็ตแล้วลองใหม่` });
      return;
    }
    setBarsSaved(barsVal);
    setBarsAt(Date.now());
    setLoad("ok");
    setBarsMsg({ ok: true, text: `บันทึกแล้ว: โหมดตรวจแถบดำ = ${BARS_TH[barsVal]} — มีผลกับนักเรียนที่เปิดกล้องครั้งถัดไป` });
  }

  return (
    <section className="mb-5 bg-white rounded-2xl border-2 border-gray-200 shadow-sm" data-cam-settings>
      <button onClick={() => setOpen((o) => !o)} className="w-full flex flex-wrap items-center gap-x-3 gap-y-0.5 px-4 py-3 text-left">
        <span className="font-black text-gray-800">⏱️ ตั้งค่ากล้อง</span>
        <span className="text-xs font-bold text-gray-500">
          เวลาบังหน้าก่อนนับ 1 ครั้ง{saved != null ? ` · ตอนนี้ ${fmt(saved)} วินาที` : ""} · แถบดำ: {BARS_TH[barsSaved]}
        </span>
        <span className="ml-auto text-xs font-bold text-gray-400">{open ? "ย่อ ▲" : "ขยาย ▼"}</span>
      </button>
      {open && (
        <div className="px-4 pb-4 space-y-3">
          {load === "idle" && <p className="text-xs font-bold text-gray-500">กำลังอ่านค่าที่ตั้งไว้…</p>}
          {load === "fail" && (
            <p className="text-xs font-bold text-amber-700">
              อ่านค่าที่บันทึกไว้ไม่ได้ (ใช้ค่าเริ่มต้น {fmt(COVER_MS_DEFAULT)} วินาที · แถบดำ = {BARS_TH[BARS_MODE_DEFAULT]} ในช่องด้านล่าง){" "}
              <button type="button" onClick={() => setLoad("idle")} className="underline">ลองอ่านอีกครั้ง</button>
            </p>
          )}
          <p className="text-sm font-bold text-gray-700">
            ถ้าบังตา–หน้าผาก หรือไม่พบหน้า ต่อเนื่องนานเท่านี้ → นับ 1 ครั้ง และข้ามข้อนั้น (ไม่ได้คะแนน)
          </p>
          <div className="flex flex-wrap gap-1.5" role="radiogroup" aria-label="เวลาบังหน้า">
            {PRESETS.map((p) => (
              <button
                key={p.ms}
                type="button"
                role="radio"
                aria-checked={val === p.ms}
                data-cover-preset={p.ms}
                onClick={() => setVal(p.ms)}
                className={`px-3 py-1.5 rounded-xl border-2 text-sm font-black ${val === p.ms ? "border-[#003399] bg-[#003399] text-white" : "border-gray-200 text-gray-700 hover:border-[#003399]/50"}`}
              >
                {p.label} วิ
              </button>
            ))}
          </div>
          <div className="flex items-center gap-3">
            <input
              type="range"
              min={COVER_MS_MIN}
              max={COVER_MS_MAX}
              step={COVER_MS_STEP}
              value={val}
              onChange={(e) => setVal(clampCoverMs(Number(e.target.value)))}
              aria-label="เวลาบังหน้า (วินาที)"
              data-cover-range
              className="flex-1 accent-[#003399]"
            />
            <span className="w-16 text-right text-lg font-black text-[#003399] tabular-nums" data-cover-value>{fmt(val)} วิ</span>
          </div>
          <p className="text-xs font-bold text-gray-500" data-cover-hint>
            {PRESETS.find((p) => p.ms === val)?.hint ?? (val < COVER_MS_DEFAULT ? "เข้มกว่าค่าเริ่มต้น · เสี่ยงทักผิดมากขึ้น" : "ผ่อนปรนกว่าค่าเริ่มต้น · เด็กมีเวลาบังได้นานขึ้น")}
          </p>
          <div className="flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={save}
              disabled={busy || !dirty}
              data-cover-save
              className="px-4 py-2 rounded-xl bg-[#003399] text-white font-black text-sm disabled:opacity-40"
            >
              {busy ? "กำลังบันทึก…" : "บันทึก"}
            </button>
            {val !== COVER_MS_DEFAULT && (
              <button type="button" onClick={() => setVal(COVER_MS_DEFAULT)} className="px-3 py-2 rounded-xl border-2 border-gray-200 text-sm font-black text-gray-600">
                กลับเป็น {fmt(COVER_MS_DEFAULT)} วิ
              </button>
            )}
            {savedAt && (
              <span className="text-[11px] font-bold text-gray-400">
                บันทึกล่าสุด {new Date(savedAt).toLocaleString("th-TH", { dateStyle: "short", timeStyle: "short" })}
              </span>
            )}
          </div>
          {msg && (
            <p className={`text-xs font-bold ${msg.ok ? "text-emerald-700" : "text-rose-700"}`} data-cover-msg>
              {msg.text}
            </p>
          )}
          <ul className="text-[11px] font-bold text-gray-500 list-disc pl-4 space-y-0.5">
            <li>ใช้กับ “บังตา–หน้าผาก / ไม่พบหน้า” เท่านั้น — การเห็นมือถือในภาพไม่ใช้ค่านี้</li>
            <li>เครื่องที่เปิดกล้องค้างอยู่แล้ว จะได้ค่าใหม่เมื่อเปิดกล้องครั้งถัดไป (หรือโหลดหน้าใหม่)</li>
            <li>แนะนำให้ลองในคาบกับ 2–3 เครื่อง: ทักผิดบ่อย → เพิ่มทีละ 0.5 วิ · เด็กหลุดรอดมาก → ลดทีละ 0.3 วิ</li>
          </ul>

          {/* ── v10.4: ตรวจแถบดำ ── */}
          <div className="border-t-2 border-gray-100 pt-3 space-y-3" data-bars-settings>
            <p className="font-black text-gray-800">🎞️ ตรวจแถบดำในภาพกล้อง <span className="text-xs font-bold text-gray-500">(กล้องเสมือน เช่น OBS ที่ซ่อนกล้องซ้อนไว้ในแถบดำบน–ล่าง)</span></p>
            <div className="flex flex-wrap gap-1.5" role="radiogroup" aria-label="โหมดตรวจแถบดำ">
              {BARS_MODES.map((m) => (
                <button
                  key={m.mode}
                  type="button"
                  role="radio"
                  aria-checked={barsVal === m.mode}
                  data-bars-mode={m.mode}
                  onClick={() => setBarsVal(m.mode)}
                  className={`px-3 py-1.5 rounded-xl border-2 text-sm font-black ${barsVal === m.mode ? "border-[#003399] bg-[#003399] text-white" : "border-gray-200 text-gray-700 hover:border-[#003399]/50"}`}
                >
                  {m.label}
                </button>
              ))}
            </div>
            <p className="text-xs font-bold text-gray-500" data-bars-hint>{BARS_MODES.find((m) => m.mode === barsVal)?.hint}</p>
            <div className="flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={saveBars}
                disabled={barsBusy || !barsDirty}
                data-bars-save
                className="px-4 py-2 rounded-xl bg-[#003399] text-white font-black text-sm disabled:opacity-40"
              >
                {barsBusy ? "กำลังบันทึก…" : "บันทึกโหมด"}
              </button>
              {barsAt && (
                <span className="text-[11px] font-bold text-gray-400" data-bars-since>
                  ตั้งโหมด “{BARS_TH[barsSaved]}” เมื่อ {new Date(barsAt).toLocaleString("th-TH", { dateStyle: "short", timeStyle: "short" })}
                  {days != null ? ` (${days} วันที่แล้ว)` : ""}
                </span>
              )}
              {!barsAt && load === "ok" && <span className="text-[11px] font-bold text-gray-400">ยังไม่เคยตั้งโหมด — ใช้ค่าเริ่มต้น “{BARS_TH[BARS_MODE_DEFAULT]}”</span>}
            </div>
            {barsMsg && (
              <p className={`text-xs font-bold ${barsMsg.ok ? "text-emerald-700" : "text-rose-700"}`} data-bars-msg>
                {barsMsg.text}
              </p>
            )}
            {days != null && days >= 7 && barsSaved === "log" && (
              <p className="text-xs font-black text-emerald-700 bg-emerald-50 rounded-lg px-2 py-1.5" data-bars-week>
                ✅ ครบ 7 วันแล้ว — ดูสรุปด้านล่าง ถ้าไม่พบการทักผิด (พบเฉพาะคนที่ใช้กล้องเสมือนจริง) เปลี่ยนเป็น “บังคับ” ได้
              </p>
            )}
            {summary && (
              <div className="rounded-xl bg-gray-50 border border-gray-200 p-3 space-y-2" data-bars-summary>
                <p className="text-sm font-black text-gray-800">
                  สรุปผลตรวจ{barsAt ? ` (ตั้งแต่ตั้งโหมด)` : ` (ทุกรอบที่ตรวจแล้ว)`}:{" "}
                  <span className="tabular-nums" data-bars-rounds>{summary.rounds}</span> รอบที่ใช้กล้อง · พบแถบดำ{" "}
                  <span className="tabular-nums text-violet-700" data-bars-hit>{summary.hitRounds}</span> รอบ จาก{" "}
                  <span className="tabular-nums">{summary.people}</span>/<span className="tabular-nums">{summary.peopleChecked}</span> คน
                </p>
                {summary.rounds === 0 && <p className="text-xs font-bold text-gray-500">ยังไม่มีรอบที่ตรวจแล้ว (นักเรียนต้องทำรอบที่ใช้กล้องด้วยแอปรุ่นใหม่ก่อน)</p>}
                {summary.list.length > 0 && (
                  <div className="overflow-x-auto">
                    <table className="w-full text-xs font-bold text-gray-700">
                      <thead>
                        <tr className="text-left text-gray-500">
                          <th className="pr-3 py-1">นักเรียน</th>
                          <th className="pr-3 py-1">พบ (ครั้ง)</th>
                          <th className="pr-3 py-1">รอบ</th>
                          <th className="pr-3 py-1">นานรวม</th>
                          <th className="py-1">ชื่อกล้อง</th>
                        </tr>
                      </thead>
                      <tbody>
                        {summary.list.slice(0, 20).map((p) => (
                          <tr key={p.id} className="border-t border-gray-200">
                            <td className="pr-3 py-1 break-words">{p.name}</td>
                            <td className="pr-3 py-1 tabular-nums">{p.events}</td>
                            <td className="pr-3 py-1 tabular-nums">{p.hitRounds}/{p.rounds}</td>
                            <td className="pr-3 py-1 tabular-nums">{p.ms ? fmtSec(p.ms) : "–"}</td>
                            <td className="py-1 break-words">{p.device || "–"}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                    {summary.list.length > 20 && <p className="text-[11px] text-gray-400 mt-1">แสดง 20 คนแรกจาก {summary.list.length} คน</p>}
                  </div>
                )}
              </div>
            )}
            <ul className="text-[11px] font-bold text-gray-500 list-disc pl-4 space-y-0.5">
              <li>ตรวจจาก “ภาพดิบ” ของกล้อง: แถบบนและล่าง (หรือซ้ายและขวา) ดำสนิทและเรียบ หนา 6–32% ของภาพ และส่วนกลางต้องมีภาพจริง — ห้องมืด/เสื้อดำ/ปิดเลนส์ไม่ถูกนับ</li>
              <li>ยังตรวจไม่ได้: แถบดำข้างเดียว และแถบที่ถูกเติมด้วยภาพอื่น — กันได้ไม่ครบ 100% ถ้ามีชื่อกล้องเข้าข่ายกล้องเสมือน จะแสดงในตารางให้ครูดูเอง</li>
              <li>ผลเป็นหลักฐานประกอบ ไม่ใช่คำตัดสิน — ควรให้ครูดูรายชื่อก่อนตัดสินใจ โดยเฉพาะคนที่พบซ้ำหลายรอบ</li>
            </ul>
          </div>
        </div>
      )}
    </section>
  );
}
