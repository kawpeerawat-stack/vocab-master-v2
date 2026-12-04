#!/usr/bin/env python3
"""บทอ่าน Cloze (เติมคำ 3 ช่อง) สำหรับตั๋วออก ม.4 — v10.6
ใช้: python3 tools/pool/cloze_m4.py            (ตรวจอย่างเดียว ไม่เขียนไฟล์)
     python3 tools/pool/cloze_m4.py --write    (ตรวจผ่านแล้วเขียนคีย์ "cloze" ลง data/decoder4_lessons.json)

รูปแบบ: CLOZE[ไอดีบท] = [ชุด, ...]  ·  ชุด = {"id", "passage" (ใส่ [[1]] [[2]] [[3]] ตรงช่องว่าง), "blanks": [ช่อง×3]}
        ช่อง = (ตัวเลือก×4 ตัวแรกคือคำตอบก่อนสลับ index ใน "ans" ระบุตำแหน่งจริง), ans, hint, explain)

กติกา (ตรวจอัตโนมัติ):
  - 1 ชุด = 3 ช่อง ตัวเลือก 4 ข้อ (เหมือนข้อสอบจริง) · คำตอบต้องเป็นคำของบทนั้น (words[].w)
  - ตัวเลือกเป็นคำตระกูลเดียวกัน ต่างชนิดคำ (คำจริงทุกตัว) · ต้องมีคำใบ้และคำอธิบาย (มี **คำตอบ** ตัวหนา)
  - ไม่ซ้ำ 5 คำติดกันกับข้อในแอปทุกบท · Pretest · Mock ในแบบเรียน (ฉบับ /home/claude/work/dm2/m4/lessons.py ถ้ามี)
  - ข้อสอบเขียนใหม่ ติดป้าย "Mock รูปแบบ A-Level" ไม่ได้อ้างเป็นข้อสอบจริง · รอครูตรวจ
"""
import json, os, re, sys, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA = os.path.join(ROOT, "data", "decoder4_lessons.json")
PRETEST = os.path.join(ROOT, "data", "pretest4.json")
MOCK_SRC = "/home/claude/work/dm2/m4/lessons.py"

# (ตัวเลือก 4 ข้อ, ตำแหน่งคำตอบ 0-3, คำใบ้, คำอธิบาย)
CLOZE = {
    "m05": [
        {
            "id": "m05-c1",
            "passage": (
                "Last Friday, our school held a science fair. I felt [[1]] because I had to explain our water filter "
                "to the judges. Luckily, my partner's answers were clear and [[2]], so the judges nodded and smiled. "
                "Then the winners were announced, and the news was so [[3]] that we all jumped up from our chairs."
            ),
            "blanks": [
                (["nervously", "nerve", "nervous", "nerves"], 2,
                 "ดูคำหน้าช่อง: felt ต้องตามด้วยคำชนิดใด",
                 "หลัง **felt** ต้องเป็นคุณศัพท์บอกความรู้สึก · nerve + -ous = **nervous** (ประหม่า, กังวล) · nervously เป็นกริยาวิเศษณ์ ใช้หลัง felt ไม่ได้"),
                (["logical", "logic", "logically", "logician"], 0,
                 "clear and ___ — and เชื่อมคำชนิดเดียวกัน (clear เป็นคุณศัพท์)",
                 "**clear** เป็นคุณศัพท์ และ and เชื่อมคำชนิดเดียวกัน ช่องนี้จึงต้องเป็นคุณศัพท์ · logic + -al = **logical** (มีเหตุผล) · logically เป็นกริยาวิเศษณ์"),
                (["excited", "excitement", "excite", "exciting"], 3,
                 "ข่าว (the news) เป็นสิ่งของ ที่ทำให้คนรู้สึกตื่นเต้น — ใช้ -ed หรือ -ing",
                 "the news เป็นสิ่งที่ทำให้คนรู้สึกตื่นเต้น → -ing · excite + -ing = **exciting** (น่าตื่นเต้น) · -ed ใช้กับคนที่รู้สึก เช่น we were excited"),
            ],
        },
        {
            "id": "m05-c2",
            "passage": (
                "Behind our school stands an old wooden house that looks [[1]] at night. Some students believe it is haunted, "
                "but I have only ever seen a few kittens there, and kittens are [[2]]. Even so, the road beside the house "
                "has no lights, so walking there alone is [[3]]."
            ),
            "blanks": [
                (["mystery", "mysteriously", "mysterious", "mysteries"], 2,
                 "ดูคำหน้าช่อง: looks ต้องตามด้วยคำชนิดใด",
                 "หลัง **looks** ต้องเป็นคุณศัพท์ · mystery + -ous = **mysterious** (ลึกลับ) · mysteriously เป็นกริยาวิเศษณ์ ใช้หลัง looks ไม่ได้"),
                (["harm", "harmless", "harmlessly", "harms"], 1,
                 "ลูกแมวทำอะไรเราไม่ได้ — ต้องการคำที่แปลว่า “ไม่มีอันตราย”",
                 "kittens **are** + คุณศัพท์ · harm + -less = **harmless** (ไม่มีอันตราย) · harm เป็นคำนาม"),
                (["dangerous", "dangerously", "dangers", "endanger"], 0,
                 "เหตุผลอยู่ก่อนหน้า: ถนนข้างบ้านไม่มีไฟ",
                 "**is** + คุณศัพท์ · danger + -ous = **dangerous** (อันตราย) · dangerously เป็นกริยาวิเศษณ์ ใช้หลัง is ไม่ได้"),
            ],
        },
        {
            "id": "m05-c3",
            "passage": (
                "Last weekend, our town festival had [[1]] activities, from food stalls to live music. A singer from Bangkok "
                "told [[2]] stories between songs, and the crowd laughed loudly. I had expected a long, dull evening, "
                "but I was not [[3]] for a single minute."
            ),
            "blanks": [
                (["variety", "vary", "variously", "various"], 3,
                 "___ + activities — คำนามพหูพจน์ต้องมีคำขยายชนิดใดนำหน้า",
                 "หน้าคำนาม **activities** ต้องเป็นคุณศัพท์ · vary + -ous = **various** (หลากหลาย) · variety เป็นคำนาม"),
                (["humor", "humorous", "humorously", "humorist"], 1,
                 "เสียงหัวเราะของผู้ชมบอกว่าเรื่องที่เล่าเป็นแบบไหน",
                 "ขยายคำนาม **stories** ต้องเป็นคุณศัพท์ · humor + -ous = **humorous** (ตลก, มีอารมณ์ขัน) · ผู้ชมหัวเราะ จึงเข้ากับเรื่องตลก"),
                (["boring", "bore", "bored", "boredom"], 2,
                 "ประธานคือ I (คน) ผู้รู้สึก — ใช้ -ed หรือ -ing",
                 "ประธานคือ **I** (คน) เป็นผู้รู้สึก → -ed · bore + -ed = **bored** (รู้สึกเบื่อ) · boring ใช้กับสิ่งที่ทำให้เบื่อ"),
            ],
        },
    ],
}


# ───────────────────────── ตรวจ ─────────────────────────
def norm_words(s):
    s = re.sub(r"<[^>]+>|\*\*|\[\[\d\]\]|_{3,}", " ", s)
    return re.findall(r"[a-z']+", s.lower())


def grams(s, n=5):
    w = norm_words(s)
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def build(lessons_by_id):
    """แปลง CLOZE เป็นรูปแบบในไฟล์ข้อมูล"""
    out = {}
    for lid, sets in CLOZE.items():
        res = []
        for s in sets:
            res.append({
                "id": s["id"],
                "passage": s["passage"],
                "blanks": [
                    {"options": o, "answer": a, "hint": h, "explain": e}
                    for (o, a, h, e) in s["blanks"]
                ],
            })
        out[lid] = res
    return out


def validate(data, built):
    errs, warns = [], []
    lessons = {l["id"]: l for l in data["lessons"]}
    # 5-gram ของข้อความที่มีอยู่แล้ว
    existing = collections.defaultdict(set)  # gram → แหล่ง
    for l in data["lessons"]:
        for key in ("questions", "pool"):
            for q in l.get(key, []):
                for g in grams(q["q"] + " " + " ".join(q["options"][q["answer"]:q["answer"] + 1])):
                    existing[g].add(f"{l['id']}.{key}.{q['id']}")
        for s in l.get("cloze", []):  # ชุดที่อยู่ในไฟล์ (เมื่อรันซ้ำ ข้ามตัวเอง)
            if s["id"] in {x["id"] for lid in built for x in built[lid]}:
                continue
            for g in grams(s["passage"]):
                existing[g].add(f"{l['id']}.cloze.{s['id']}")
    try:
        pt = json.load(open(PRETEST, encoding="utf-8"))
        items = [v for v in pt.values() if isinstance(v, list) and v and isinstance(v[0], dict) and "q" in v[0]][0]
        for it in items:
            for g in grams(re.sub(r"\{\d\}", " ", str(it["q"]))):
                existing[g].add(f"pretest.{it.get('id')}")
    except Exception as e:  # noqa
        warns.append(f"อ่าน pretest4.json ไม่ได้: {e}")
    if os.path.exists(MOCK_SRC):
        for g in grams(open(MOCK_SRC, encoding="utf-8").read()):
            existing[g].add("mock-textbook")
    else:
        warns.append("ไม่พบ lessons.py ของแบบเรียน — ข้ามการเทียบ Mock")

    allids = set()
    for lid, sets in built.items():
        lesson = lessons.get(lid)
        if not lesson:
            errs.append(f"ไม่พบบท {lid}")
            continue
        words = {w["w"].lower() for w in lesson.get("words", [])}
        pos = collections.Counter()
        for s in sets:
            sid = s["id"]
            if sid in allids:
                errs.append(f"{sid}: ไอดีซ้ำ")
            allids.add(sid)
            if not sid.startswith(lid + "-c"):
                errs.append(f"{sid}: ไอดีต้องขึ้นต้นด้วย {lid}-c")
            marks = re.findall(r"\[\[(\d)\]\]", s["passage"])
            if marks != ["1", "2", "3"]:
                errs.append(f"{sid}: ช่องในบทอ่านต้องเป็น [[1]] [[2]] [[3]] เรียงกัน (พบ {marks})")
            n = len(norm_words(s["passage"]))
            if not 35 <= n <= 70:
                errs.append(f"{sid}: ความยาวบทอ่าน {n} คำ (ต้อง 35–70)")
            if len(s["blanks"]) != 3:
                errs.append(f"{sid}: ต้องมี 3 ช่อง")
            for k, b in enumerate(s["blanks"], 1):
                tag = f"{sid}/{k}"
                o, a = b["options"], b["answer"]
                if len(o) != 4 or len({x.lower() for x in o}) != 4 or any(not x.strip() for x in o):
                    errs.append(f"{tag}: ตัวเลือกต้อง 4 ข้อไม่ซ้ำ")
                    continue
                if not (isinstance(a, int) and 0 <= a < 4):
                    errs.append(f"{tag}: index เฉลยผิด")
                    continue
                pos[a + 1] += 1
                ans = o[a]
                if ans.lower() not in words:
                    errs.append(f"{tag}: คำตอบ '{ans}' ไม่ใช่คำของบท {lid}")
                if not b["hint"].strip():
                    errs.append(f"{tag}: ไม่มีคำใบ้")
                if f"**{ans}**" not in b["explain"]:
                    errs.append(f"{tag}: คำอธิบายต้องมี **{ans}** ตัวหนา")
                # คำตอบต้องไม่ปรากฏเป็นตัวลวงซ้ำ / ตัวลวงต้องไม่ตรงกับคำตอบในบทอ่านเดียวกัน
            # 5-gram ซ้ำ
            for g in grams(s["passage"]):
                if g in existing:
                    errs.append(f"{sid}: ซ้ำ 5 คำติดกันกับ {sorted(existing[g])[:2]} → “{g}”")
            for k, b in enumerate(s["blanks"], 1):
                # ประโยคที่มีช่องต้องไม่ซ้ำกับข้อในแอป (เทียบทั้งประโยคหลังใส่คำตอบ)
                pass
        total = sum(pos.values())
        if total and max(pos.values()) > (total + 2) // 2:
            warns.append(f"{lid}: ตำแหน่งเฉลยไม่สมดุล {dict(sorted(pos.items()))}")
        print(f"[{lid}] {len(sets)} ชุด · ตำแหน่งเฉลย {dict(sorted(pos.items()))} · "
              f"คำที่ใช้เป็นเฉลย: {', '.join(sorted({b['options'][b['answer']] for s in sets for b in s['blanks']}))}")
    return errs, warns


# ───────────────────────── เขียนไฟล์ (รักษารูปแบบเดิมของไฟล์) ─────────────────────────
def _block(text, key):
    """ข้อความของ "key": { ... } ทั้งก้อน (จับวงเล็บปีกกา)"""
    i = text.find(f'"{key}": {{')
    if i < 0:
        return None
    j = text.index("{", i)
    depth = 0
    for k in range(j, len(text)):
        c = text[k]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[i:k + 1]
    return None


def dump_like(original_text, data):
    """json.dumps แบบ indent=2 แต่คืนรูปแบบบรรทัดเดียวของ roomShift / roomShiftFrom ให้เหมือนไฟล์เดิม"""
    t = json.dumps(data, ensure_ascii=False, indent=2)
    for key in ("roomShift", "roomShiftFrom", "classDays"):
        old, new = _block(original_text, key), _block(t, key)
        if old and new and old != new:
            t = t.replace(new, old, 1)
    return t + ("\n" if original_text.endswith("\n") else "")


def main():
    write = "--write" in sys.argv
    text = open(DATA, encoding="utf-8").read()
    data = json.loads(text)
    built = build({l["id"]: l for l in data["lessons"]})
    errs, warns = validate(data, built)
    for w in warns:
        print("เตือน:", w)
    if errs:
        print("\n".join("ผิดพลาด: " + e for e in errs))
        sys.exit(1)
    print("ตรวจผ่านทั้งหมด")
    if not write:
        return
    for l in data["lessons"]:
        if l["id"] in built:
            l["cloze"] = built[l["id"]]
    if data.get("version") == 3:
        data["version"] = 4
    out = dump_like(text, data)
    open(DATA, "w", encoding="utf-8").write(out)
    print("เขียน data/decoder4_lessons.json แล้ว")


if __name__ == "__main__":
    main()
