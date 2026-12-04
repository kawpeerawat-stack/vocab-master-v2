// app/_components/ClozePassage.tsx — v10.6 · บทอ่านสั้นแบบ Cloze (เติมคำ 3 ช่อง) ในตั๋วออก
//   passage มี [[1]] [[2]] [[3]] ตรงช่องว่าง · ช่องที่ถามอยู่ถูกไฮไลต์ · ช่องที่ตอบไปแล้วแสดงคำถูก (สีเขียว) · ช่องที่ยังไม่ถึงเป็นเส้นจาง
//   ไม่ import อะไรจากแอปอื่น (ใช้เฉพาะ React) — ใช้ร่วมกันได้ทั้งห้องเรียนและหน้าตรวจสอบ
import React from "react";

export function ClozePassage({
  passage,
  blank,
  filled,
  total = 3,
}: {
  passage: string;
  blank: number;                   // ช่องที่กำลังถาม (เริ่ม 1)
  filled: Record<number, string>;  // ช่อง → คำที่ถูก (ช่องที่ตอบแล้ว / เฉลยแล้ว)
  total?: number;
}) {
  const parts = passage.split(/(\[\[\d\]\])/g);
  return (
    <div data-cloze="1" data-cloze-blank={blank}>
      <div className="text-[11px] font-black text-[#003399]/70 mb-2">
        📖 บทอ่านสั้นแบบข้อสอบ (Cloze) · ช่อง ({blank}/{total})
      </div>
      <p className="text-base md:text-lg font-bold text-gray-900 leading-loose">
        {parts.map((p, i) => {
          const m = p.match(/^\[\[(\d)\]\]$/);
          if (!m) return <React.Fragment key={i}>{p}</React.Fragment>;
          const k = Number(m[1]);
          const word = filled[k];
          if (word) {
            return (
              <span key={i} data-blank={k} data-state="filled" className="font-black text-emerald-700 underline decoration-emerald-400 decoration-2 underline-offset-4">
                {word}
              </span>
            );
          }
          if (k === blank) {
            return (
              <span key={i} data-blank={k} data-state="current" className="inline-block min-w-[6rem] text-center font-black text-[#003399] bg-[#FFD700]/50 border-b-4 border-[#003399] rounded px-1">
                ({k}) ______
              </span>
            );
          }
          return (
            <span key={i} data-blank={k} data-state="later" className="font-bold text-gray-400">
              ({k}) ______
            </span>
          );
        })}
      </p>
    </div>
  );
}
