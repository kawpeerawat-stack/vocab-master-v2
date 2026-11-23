"use client";
// app/admin/_parts/WeakPanel.tsx — 🔎 จุดอ่อน (v10.1 · 23 พ.ย. 2569)
// รายงานฝั่งครูจากข้อที่นักเรียนตอบผิดจริงในคาบ (อ่านอย่างเดียว) — ใช้ปรับการสอนคาบถัดไป เช่น ทวน 2 นาทีต้นคาบ
// ไม่ใช้คะแนน Pretest แบ่งกลุ่ม · ไม่มีผลต่อคะแนนหรือกติกาของนักเรียน
import React, { useMemo, useState } from "react";
import type { Course } from "../../lib/courses";
import { MIN_ASKED, MIN_LESSONS, MIN_STUDENTS, RETRY_FLAG, buildWeakReport, pct, type TypeStat, type WeakRow } from "../../lib/weak";

const rateColor = (r: number | null) =>
  r == null ? "bg-gray-100 text-gray-400" : r >= 0.4 ? "bg-rose-100 text-rose-700" : r >= 0.25 ? "bg-amber-100 text-amber-800" : "bg-emerald-50 text-emerald-700";

function TypeBars({ stats }: { stats: TypeStat[] }) {
  if (!stats.length) return <p className="text-xs text-gray-400">ยังไม่มีข้อมูล</p>;
  return (
    <ul className="space-y-1.5">
      {stats.map((t) => (
        <li key={t.type} className="flex items-center gap-2 text-sm">
          <span className="w-36 shrink-0 font-bold text-gray-800">{t.label}</span>
          <span className="flex-1 h-3 rounded-full bg-gray-100 overflow-hidden">
            <span className={`block h-full ${t.rate == null ? "bg-gray-300" : t.rate >= 0.4 ? "bg-rose-500" : t.rate >= 0.25 ? "bg-amber-400" : "bg-emerald-400"}`} style={{ width: `${Math.round((t.rate ?? 0) * 100)}%` }} />
          </span>
          <span className={`w-28 shrink-0 text-right text-xs font-black px-2 py-0.5 rounded-full tabular-nums ${rateColor(t.rate)}`} title={`ผิด ${t.missed} ครั้ง จากข้อประเภทนี้ที่ออกให้ทำ ${t.asked} ข้อ`}>
            {t.rate == null ? `ข้อมูลน้อย (${t.asked})` : `พลาด ${pct(t.rate)}`}
          </span>
        </li>
      ))}
    </ul>
  );
}

export function WeakPanel({
  course,
  rows,
  roomFilter,
  scopeLabel,
}: {
  course: Course;
  rows: (WeakRow & { inRoster: boolean })[];
  roomFilter: string;
  scopeLabel: string;
}) {
  const L = course.lessonWord ?? "บท";
  const list = useMemo(() => rows.filter((r) => r.inRoster), [rows]); // นับเฉพาะนักเรียนที่จับคู่รายชื่อได้
  const rep = useMemo(() => buildWeakReport(course, list), [course, list]);
  // เทียบรายห้อง (เมื่อดูหลายห้อง)
  const rooms = useMemo(() => Array.from(new Set(list.map((r) => r.room).filter((x): x is string => !!x))).sort(), [list]);
  const byRoom = useMemo(() => (roomFilter === "ALL" && rooms.length > 1 ? rooms.map((rm) => ({ room: rm, rep: buildWeakReport(course, list.filter((r) => r.room === rm)) })) : []), [course, list, rooms, roomFilter]);
  const [open, setOpen] = useState<string>("");

  return (
    <div className="mb-5 space-y-4">
      <div className={`rounded-2xl p-3 text-sm font-bold ${rep.preliminary ? "bg-amber-50 text-amber-800 border border-amber-200" : "bg-emerald-50 text-emerald-800 border border-emerald-200"}`}>
        {rep.preliminary
          ? `⚠️ ข้อมูลเบื้องต้น — มี${L}ที่นักเรียนทำแล้ว ≥ ${MIN_STUDENTS} คน เพียง ${rep.dataLessons} ${L} (ควรรอ ≥ ${MIN_LESSONS} ${L}) ใช้ดูแนวโน้มได้ แต่ยังไม่ควรสรุปรายคน`
          : `✓ ข้อมูลพอสำหรับดูแนวโน้ม (${rep.dataLessons} ${L} ที่มีนักเรียน ≥ ${MIN_STUDENTS} คน)`}
        <span className="block text-xs font-normal mt-0.5">
          {scopeLabel} · นักเรียนที่เคยทำ {rep.students} คน · นับเฉพาะผลที่นับคะแนน (ไม่รวมที่ทำล่วงหน้า) · อัตราพลาด = ผิดกี่ครั้ง ÷ ข้อประเภทนั้นที่ออกให้ทำ (ต้องมี ≥ {MIN_ASKED} ข้อจึงแสดง)
        </span>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div className="bg-white rounded-2xl border border-gray-100 p-4">
          <h3 className="font-black text-gray-900 mb-1">ประเภทโจทย์ที่พลาดมากที่สุด (รวมทุก{L})</h3>
          <p className="text-[11px] text-gray-500 mb-2">ใช้เลือกว่าจะทวนอะไร 2 นาทีต้นคาบ — ถ้า “เติมรูปคำ” สูง ให้ทวนตำแหน่ง → รหัสท้ายคำ</p>
          <TypeBars stats={rep.types} />
        </div>

        <div className="bg-white rounded-2xl border border-gray-100 p-4">
          <h3 className="font-black text-gray-900 mb-1">เทียบรายห้อง</h3>
          {byRoom.length === 0 ? (
            <p className="text-xs text-gray-400">เลือก “ทุกห้อง” เพื่อดูเทียบรายห้อง</p>
          ) : (
            <div className="space-y-3">
              {byRoom.map(({ room, rep: rr }) => (
                <div key={room}>
                  <div className="text-sm font-black text-[#003399] mb-1">ม.{room} <span className="text-xs text-gray-500 font-bold">· {rr.students} คน · {rr.dataLessons} {L}ที่มีข้อมูลพอ</span></div>
                  <TypeBars stats={rr.types} />
                </div>
              ))}
            </div>
          )}
        </div>
      </div>

      <div className="bg-white rounded-2xl border border-gray-100 overflow-hidden">
        <div className="px-4 py-2 font-black text-sm bg-gray-50 text-gray-800">ราย{L}: คนทำ · ผ่าน · คะแนนรอบแรกเฉลี่ย · ประเภทที่พลาดมากที่สุด (กดดูข้อที่พลาด)</div>
        {rep.lessons.length === 0 && <p className="px-4 py-3 text-xs text-gray-400">ยังไม่มีนักเรียนทำ{L}ใดเลย</p>}
        <ul className="divide-y divide-gray-50">
          {rep.lessons.map((l) => {
            const worst = l.types.find((t) => t.rate != null);
            const isOpen = open === l.id;
            return (
              <li key={l.id} className="px-4 py-2">
                <button type="button" onClick={() => setOpen(isOpen ? "" : l.id)} className="w-full flex flex-wrap items-center gap-x-4 gap-y-1 text-left">
                  <span className="font-black text-gray-900 w-44 shrink-0">{L} {l.hour} · {l.titleTh}</span>
                  <span className="text-xs text-gray-600 tabular-nums">ทำ {l.students} คน · ผ่าน {l.passed} ({pct(l.students ? l.passed / l.students : null)}) · รอบแรกเฉลี่ย {pct(l.firstAvgPct)} · เฉลี่ย {(l.attempts / l.students).toFixed(1)} รอบ</span>
                  <span className="ml-auto text-xs font-black">
                    {worst ? <span className={`px-2 py-0.5 rounded-full ${rateColor(worst.rate)}`}>{worst.label} พลาด {pct(worst.rate)}</span> : <span className="text-gray-400">ข้อมูลน้อย</span>}
                    <span className="ml-2 text-gray-400">{isOpen ? "▲" : "▼"}</span>
                  </span>
                </button>
                {isOpen && (
                  <div className="mt-2 grid grid-cols-1 md:grid-cols-2 gap-4">
                    <TypeBars stats={l.types} />
                    <ol className="space-y-1.5">
                      {l.top.length === 0 && <li className="text-xs text-gray-400">ยังไม่มีข้อที่พลาด</li>}
                      {l.top.map((q) => (
                        <li key={q.id} className="text-sm border-b border-gray-50 pb-1.5">
                          <div className="flex justify-between gap-3">
                            <span className="font-bold text-gray-900">{q.q}</span>
                            <span className="shrink-0 text-xs font-black text-rose-600">{q.people} คน · {q.times} ครั้ง</span>
                          </div>
                          <div className="text-xs text-emerald-700">เฉลย: {q.answer} <span className="text-gray-400">· {q.type}</span></div>
                        </li>
                      ))}
                    </ol>
                  </div>
                )}
              </li>
            );
          })}
        </ul>
      </div>

      <div className="bg-white rounded-2xl border border-gray-100 overflow-hidden">
        <div className="px-4 py-2 font-black text-sm bg-gray-50 text-gray-800">นักเรียนที่ควรดูแลต่อ · {rep.watch.length} คน</div>
        <p className="px-4 pt-2 text-[11px] text-gray-500">
          ติดธงเมื่อ: ทำซ้ำ ≥ {RETRY_FLAG} รอบ · ทำแล้วยังไม่ผ่าน · คะแนนรอบแรกต่ำกว่า 50% — ใช้ประกอบการสังเกตในห้อง ไม่ใช่การจัดกลุ่มตามคะแนน และไม่ควรประกาศรายชื่อให้นักเรียนเห็น
          {rep.preliminary ? " · ข้อมูลยังเบื้องต้น ให้ดูเฉพาะคนที่ติดธงหลาย" + L : ""}
        </p>
        <ul className="divide-y divide-gray-50 max-h-[420px] overflow-y-auto">
          {rep.watch.length === 0 && <li className="px-4 py-3 text-xs text-gray-400">ยังไม่มีใครติดธง</li>}
          {rep.watch.map((w) => (
            <li key={w.key} className="px-4 py-1.5 text-sm flex flex-wrap gap-x-3 gap-y-0.5">
              <span className="font-bold text-gray-900">{roomFilter === "ALL" && w.room ? `ม.${w.room} ` : ""}{w.no != null ? `${w.no}. ` : ""}{w.name}</span>
              <span className="text-xs text-gray-600">
                {w.flags.map((f) => `${L} ${f.hour}: ${f.attempts} รอบ${f.passed ? "" : " ไม่ผ่าน"}${f.firstPct != null ? ` · แรก ${pct(f.firstPct)}` : ""}`).join("  |  ")}
              </span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
