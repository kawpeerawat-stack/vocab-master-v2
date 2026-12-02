"use client";
// app/admin/_parts/AccountsPanel.tsx — 🩺 ตรวจบัญชีซ้ำ / 🔗 รวมผลของคนเดียวกัน (v10.3 · 2 ธ.ค. 2569)
//   ที่มา: นักเรียนคนเดียวกันที่พิมพ์อีเมล/ชื่อต่างกันจะมีหลายเอกสาร → หลังบ้านรวมให้เขียว ✓ แต่นักเรียนเห็นเฉพาะเอกสารของอีเมลที่เข้า (เห็นว่าค้าง/หาย)
//   แผงนี้: ตรวจหา → ดูว่าใครขาดบทไหน (+ดาวน์โหลด CSV) → ดาวน์โหลดไฟล์สำรอง → พิมพ์ "รวม" ยืนยัน → เติมผลที่ผ่านแล้วให้ทุกเอกสารของคนนั้น
//   ปลอดภัย: เติมอย่างเดียว ค่าที่ผ่านแล้วไม่ลด · ไม่สร้าง/ลบเอกสาร · ไม่แตะชื่อ · ผลทำล่วงหน้าจริง (⏩) ไม่ถูกเติมให้ · ทำซ้ำกี่ครั้งก็ได้
//   ขอบเขต: 🧩 ถอดรหัสคำศัพท์ ม.4 และ ม.6 (ชุด 📚 คำศัพท์แกนไม่รวม)
import React, { useState } from "react";
import { COURSE_REGISTRY, healDoc, loadCourse } from "../../lib/courses";
import { judgeResult } from "../../lib/judge";
import { scanAccounts, type AcctDoc, type AcctGroup } from "../../lib/accounts";
import { downloadCsv, fmtThaiTime, matchRoster, rosterKey } from "../../lib/roster";

type Phase = "idle" | "scanning" | "preview" | "running" | "done";
interface CRow {
  courseId: string;
  courseTitle: string;
  lessonWord: string;
  group: AcctGroup;
}

export function AccountsPanel({ docs }: { docs: AcctDoc[] }) {
  const [open, setOpen] = useState(false);
  const [phase, setPhase] = useState<Phase>("idle");
  const [rows, setRows] = useState<CRow[]>([]);
  const [multi, setMulti] = useState(0); // คนที่มีหลายบัญชีทั้งหมด (รวมที่ไม่ต้องเติม)
  const [snapshot, setSnapshot] = useState<AcctDoc[]>([]);
  const [backedUp, setBackedUp] = useState(false);
  const [confirm, setConfirm] = useState("");
  const [prog, setProg] = useState({ done: 0, total: 0 });
  const [result, setResult] = useState<{ ok: number; wrote: number; failed: { id: string; error: string }[] } | null>(null);
  const [err, setErr] = useState("");

  const scan = async () => {
    setPhase("scanning");
    setErr("");
    setBackedUp(false);
    setConfirm("");
    setResult(null);
    try {
      const snap = docs.slice();
      const out: CRow[] = [];
      let multiCount = 0;
      for (const reg of COURSE_REGISTRY) {
        const course = await loadCourse(reg.id);
        const lessons = course.lessons.map((l) => ({ id: l.id, hour: l.hour, start: l.start }));
        const groups = scanAccounts(
          snap,
          reg.id,
          lessons,
          (n) => {
            const h = matchRoster(n);
            return h ? { key: rosterKey(h), room: h.room, no: h.no, name: h.name } : null;
          },
          (l, rec, room, unlocked) => judgeResult(course, l.start, room, l.hour, rec, unlocked)
        );
        multiCount = Math.max(multiCount, groups.length);
        for (const g of groups) if (g.needsFix) out.push({ courseId: reg.id, courseTitle: course.title ?? reg.id, lessonWord: course.lessonWord ?? "บท", group: g });
      }
      setSnapshot(snap);
      setRows(out);
      setMulti(multiCount);
      setPhase("preview");
    } catch (e) {
      console.error(e);
      setErr("ตรวจหาไม่สำเร็จ — รีเฟรชหน้าแล้วลองใหม่");
      setPhase("idle");
    }
  };

  const targets = rows.flatMap((r) => r.group.members.filter((m) => m.plan).map((m) => ({ row: r, m })));

  const csv = () => {
    const out: (string | number)[][] = [];
    for (const r of rows)
      for (const m of r.group.members)
        out.push([
          r.group.room, r.group.no, r.group.name, r.courseTitle, m.id, m.typedName, m.activeAt ? fmtThaiTime(m.activeAt) : "",
          m.ownPassed, r.group.unionPassed, m.missing.join(" "), m.plan ? "ต้องเติม" : "ครบแล้ว",
        ]);
    downloadCsv(`ตรวจบัญชีซ้ำ-${new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 10)}.csv`, ["ห้อง", "เลขที่", "ชื่อตามรายชื่อ", "คอร์ส", "เอกสาร(อีเมล)", "ชื่อที่พิมพ์", "ใช้งานล่าสุด", "ผ่านในเอกสารนี้", "ผ่านรวมของคนนี้ (หลังบ้านเขียว)", "บทที่ขาดในเอกสารนี้", "สถานะ"], out);
  };

  const download = () => {
    const ids = new Set(targets.map((t) => t.m.id));
    const blob = new Blob(
      [
        JSON.stringify(
          {
            kind: "vocab-master-accounts-backup",
            at: Date.now(),
            note: "ข้อมูลเดิมของเอกสารที่จะถูกเติมผล (ก่อนกด 🔗 รวมบัญชี) · เก็บไว้เผื่อต้องย้อนดู",
            students: snapshot.filter((d) => ids.has(d.id)).map((d) => ({ id: d.id, name: d.name, courses: d.courses ?? null, unlock: d.unlock ?? null })),
          },
          null,
          1
        ),
      ],
      { type: "application/json" }
    );
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    const t = new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 16).replace(/[-:T]/g, "");
    a.href = url;
    a.download = `accounts-backup-${t}.json`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
    setBackedUp(true);
  };

  const run = async () => {
    setPhase("running");
    setProg({ done: 0, total: targets.length });
    const res = { ok: 0, wrote: 0, failed: [] as { id: string; error: string }[] };
    let n = 0;
    for (const { row, m } of targets) {
      try {
        const r = await healDoc(row.courseId, m.id, m.plan!.lessons, m.plan!.unlock);
        if (r.ok) {
          res.ok++;
          res.wrote += r.wrote;
        } else res.failed.push({ id: m.id, error: r.issue });
      } catch (e) {
        res.failed.push({ id: m.id, error: String((e as Error)?.message || e) });
      }
      setProg({ done: ++n, total: targets.length });
    }
    setResult(res);
    setPhase("done");
  };

  const people = new Set(rows.map((r) => r.group.key)).size;

  return (
    <section data-accts className="bg-white rounded-2xl border-2 border-sky-200 mb-5">
      <button onClick={() => setOpen(!open)} className="w-full flex items-center justify-between gap-2 px-4 py-3 text-left">
        <span className="font-black text-gray-900">
          🩺 ตรวจบัญชีซ้ำ / 🔗 รวมผลของคนเดียวกัน <span className="text-xs font-bold text-gray-500">หลังบ้านเขียวแต่นักเรียนเห็นค้าง</span>
        </span>
        <span className="text-xs font-bold text-gray-500">{open ? "ย่อ ▲" : "ขยาย ▼"}</span>
      </button>
      {open && (
        <div className="px-4 pb-4 text-sm">
          <p className="text-xs text-gray-600 leading-relaxed mb-3">
            นักเรียนคนเดียวกันที่พิมพ์อีเมล/ชื่อต่างกันจะมีหลายเอกสาร — หลังบ้านรวมให้เห็นเขียว ✓ แต่นักเรียนที่เข้าด้วยอีเมลหนึ่งเห็นเฉพาะเอกสารของอีเมลนั้น ·
            แผงนี้หาว่า <b>ใครขาดบทไหน</b> แล้วเติมผลที่ผ่านแล้วให้ทุกเอกสารของคนนั้น · <b>เติมอย่างเดียว ไม่ลดค่า ไม่ลบ ไม่สร้างเอกสารใหม่ ไม่แก้ชื่อ</b> · ผลที่ทำล่วงหน้าจริง (⏩) ไม่ถูกเติมให้ · 🧩 ม.4 และ ม.6
          </p>

          {(phase === "idle" || phase === "scanning") && (
            <button data-accts-scan onClick={scan} disabled={phase === "scanning"} className="px-4 py-2 bg-[#003399] text-[#FFD700] font-black rounded-xl disabled:opacity-60">
              {phase === "scanning" ? "⏳ กำลังตรวจ..." : "🔍 ตรวจหาบัญชีที่ผลไม่ตรงกัน"}
            </button>
          )}
          {err && <p className="text-rose-600 text-xs font-bold mt-2">{err}</p>}

          {phase === "preview" && (
            <div>
              {rows.length === 0 ? (
                <p data-accts-summary className="text-emerald-700 font-bold">✅ ไม่พบบัญชีที่ผลไม่ตรงกัน{multi ? ` (คนที่มีหลายบัญชี ${multi} คน — ผลครบทุกบัญชีแล้ว)` : ""}</p>
              ) : (
                <>
                  <p data-accts-summary className="font-bold text-gray-800 mb-2">
                    พบ {people} คน · {targets.length} เอกสารที่ต้องเติม{multi ? <span className="text-gray-500 font-normal"> · คนที่มีหลายบัญชีทั้งหมด {multi} คน</span> : null}
                  </p>
                  <div className="max-h-72 overflow-auto border border-gray-200 rounded-xl mb-3">
                    <table className="w-full text-xs">
                      <thead className="bg-gray-50 text-gray-500 sticky top-0">
                        <tr><th className="text-left px-2 py-1.5">ห้อง/เลขที่</th><th className="text-left px-2 py-1.5">นักเรียน</th><th className="text-left px-2 py-1.5">เอกสาร (อีเมล) → ขาด</th></tr>
                      </thead>
                      <tbody>
                        {rows.map((r) => (
                          <tr key={`${r.courseId}|${r.group.key}`} data-accts-row={r.group.key} className="border-t border-gray-100 align-top">
                            <td className="px-2 py-1.5 whitespace-nowrap">{r.group.room} · {r.group.no}</td>
                            <td className="px-2 py-1.5">{r.group.name}<div className="text-[10px] text-gray-400">{r.courseId === "decoder4" ? "ม.4" : "ม.6"} · หลังบ้านเขียว {r.group.unionPassed} {r.lessonWord}{r.group.legacy ? ` (รวมป้าย อ ${r.group.legacy})` : ""}</div></td>
                            <td className="px-2 py-1.5">
                              {r.group.members.map((m) => (
                                <div key={m.id} className={m.plan ? "text-rose-700" : "text-gray-500"}>
                                  <span className="font-bold">{m.id}</span> · ผ่านเอง {m.ownPassed}
                                  {m.missing.length > 0 && <> → ขาด {r.lessonWord} {m.missing.join(", ")}</>}
                                  {m.unlockBehind && m.missing.length === 0 && <> → ขาดสิทธิ์ที่ครูเปิดล่วงหน้า</>}
                                  {!m.plan && " ✓ ครบ"}
                                </div>
                              ))}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>

                  <ol className="flex flex-col gap-3">
                    <li className="flex flex-wrap items-center gap-2">
                      <span className="font-black text-gray-700">① สำรองข้อมูล</span>
                      <button onClick={csv} className="px-3 py-1.5 border-2 border-gray-200 text-gray-700 font-bold rounded-lg text-xs">📄 รายงาน CSV</button>
                      <button data-accts-backup onClick={download} className="px-3 py-1.5 border-2 border-[#003399]/30 text-[#003399] font-bold rounded-lg text-xs">⬇️ ดาวน์โหลดไฟล์สำรอง (.json)</button>
                      {backedUp && <span className="text-emerald-700 text-xs font-bold">✓ ดาวน์โหลดแล้ว</span>}
                    </li>
                    <li className="flex flex-wrap items-center gap-2">
                      <span className="font-black text-gray-700">② พิมพ์คำว่า “รวม” เพื่อยืนยัน</span>
                      <input data-accts-confirm value={confirm} onChange={(e) => setConfirm(e.target.value)} disabled={!backedUp} placeholder="รวม" className="w-24 border-2 border-gray-200 rounded-lg px-2 py-1 outline-none focus:border-sky-400 disabled:bg-gray-100" />
                      <button data-accts-run onClick={run} disabled={!backedUp || confirm.trim() !== "รวม"} className="px-4 py-1.5 bg-sky-700 text-white font-black rounded-lg text-xs disabled:opacity-40">
                        🔗 เติมผลให้ {targets.length} เอกสาร
                      </button>
                    </li>
                  </ol>
                </>
              )}
              <button onClick={() => setPhase("idle")} className="mt-3 text-xs font-bold text-gray-500 underline">ยกเลิก / ตรวจใหม่</button>
            </div>
          )}

          {phase === "running" && <p data-accts-progress className="font-bold text-gray-700">⏳ กำลังเติมผล {prog.done}/{prog.total} เอกสาร — อย่าปิดหน้านี้</p>}

          {phase === "done" && result && (
            <div data-accts-result>
              <p className={`font-black ${result.failed.length ? "text-amber-700" : "text-emerald-700"}`}>
                เติมสำเร็จ {result.ok} เอกสาร ({result.wrote} รายการ){result.failed.length ? ` · ไม่สำเร็จ ${result.failed.length}` : ""}
              </p>
              {result.failed.length > 0 && (
                <ul className="text-xs text-rose-600 mt-1 list-disc pl-5">
                  {result.failed.map((f) => <li key={f.id}>{f.id} — {f.error}</li>)}
                </ul>
              )}
              <p className="text-xs text-gray-500 mt-2">ตารางจะอัปเดตเอง · กด “ตรวจใหม่” เพื่อยืนยันว่าไม่เหลืออะไร (ที่ไม่สำเร็จจะกลับมาในรายการ — ทำซ้ำได้อย่างปลอดภัย)</p>
              <button onClick={() => setPhase("idle")} className="mt-2 px-3 py-1.5 border-2 border-gray-200 font-bold rounded-lg text-xs">ตรวจใหม่</button>
            </div>
          )}
        </div>
      )}
    </section>
  );
}
