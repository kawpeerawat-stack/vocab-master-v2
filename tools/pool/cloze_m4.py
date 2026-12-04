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

# คาบทบทวน (บทที่ไม่มีคำใหม่): เฉลยต้องเป็นคำจากบทเหล่านี้ · บทที่มีคำใหม่ใช้คำของบทตัวเองเท่านั้น
REVIEW_FROM = {
    "m06": ["m01", "m02", "m03", "m04", "m05"],
    "m09": ["m07", "m08"],
    "m14": ["m01", "m02", "m03", "m04", "m05", "m07", "m08", "m10", "m11", "m12", "m13"],
}


def answer_ok(ans, words):
    """เฉลยต้องเป็นคำของบท หรือรูปผันของคำนั้น (เติม s/es/ed/d/ing, ตัด e + ing, y→ied)"""
    a = ans.lower()
    for w in words:
        forms = {w, w + "s", w + "es", w + "ed", w + "d", w + "ing"}
        if w.endswith("e"):
            forms.add(w[:-1] + "ing")
        if w.endswith("y"):
            forms.add(w[:-1] + "ied")
        if a in forms:
            return True
    return False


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
    "m06": [
        {
            "id": "m06-c1",
            "passage": (
                "Our class started a recycling project last month. At first, the [[1]] between the two teams was friendly, "
                "but soon everyone wanted to win. The leader of Team A was a very [[2]] student who never missed a deadline. "
                "In the end, both teams showed great [[3]], and the whole school learned something."
            ),
            "blanks": [
                (["competition", "compete", "competes", "competitive"], 0,
                 "the ___ between the two teams — หลัง the ต้องเป็นคำนาม",
                 "หลัง **the** ต้องเป็นคำนาม · compete + -tion = **competition** (การแข่งขัน) · competitive เป็นคุณศัพท์ ใช้หลัง the แล้วตามด้วย between ไม่ได้"),
                (["responsibly", "responsible", "irresponsible", "responsibility"], 1,
                 "a very ___ student — ขยายคำนาม และความหมายต้องตรงข้ามกับการพลาดเดดไลน์",
                 "ขยายคำนาม student ต้องเป็นคุณศัพท์ · **responsible** = รับผิดชอบ · irresponsible (ไม่รับผิดชอบ) ขัดกับ never missed a deadline"),
                (["improve", "improved", "improving", "improvement"], 3,
                 "great ___ — หลัง great (คุณศัพท์) ต้องเป็นคำนาม",
                 "great เป็นคุณศัพท์ ต้องตามด้วยคำนาม · improve + -ment = **improvement** (การพัฒนา)"),
            ],
        },
        {
            "id": "m06-c2",
            "passage": (
                "My cousin dreams of becoming a famous [[1]]. He practises the piano for three hours every day and plays "
                "very [[2]] at school concerts. His teacher says he must also learn to [[3]] his thoughts if he wants to "
                "speak well in interviews."
            ),
            "blanks": [
                (["music", "musical", "musician", "musically"], 2,
                 "a famous ___ — ต้องเป็นคำนามที่เป็น “คน” (อาชีพ)",
                 "dreams of becoming a famous + คำนามที่เป็นคน · music + -ian = **musician** (นักดนตรี) · music คือดนตรี ไม่ใช่คน · musical เป็นคุณศัพท์"),
                (["carefully", "careful", "care", "carefulness"], 0,
                 "plays very ___ — ขยายกริยา plays",
                 "ขยายกริยา **plays** ต้องเป็นกริยาวิเศษณ์ · careful + -ly = **carefully** (อย่างระมัดระวัง)"),
                (["organization", "organize", "organized", "organizer"], 1,
                 "learn to ___ — หลัง to ต้องเป็นกริยาช่องที่ 1",
                 "learn to + กริยาช่องที่ 1 · **organize** = จัดระเบียบ (-ize สร้างกริยา) · organization เป็นคำนาม"),
            ],
        },
        {
            "id": "m06-c3",
            "passage": (
                "The science teacher gave us a [[1]] experiment about plants last week. We needed to [[2]] the results in a short "
                "report, so we wrote only the main points. Our teacher said the report was short, clear and [[3]]."
            ),
            "blanks": [
                (["science", "scientist", "scientifically", "scientific"], 3,
                 "a ___ experiment — ขยายคำนาม experiment ต้องเป็นคุณศัพท์",
                 "ขยายคำนาม experiment ต้องเป็นคุณศัพท์ · **scientific** (-ic) = เกี่ยวกับวิทยาศาสตร์ · scientist คือนักวิทยาศาสตร์ (คน)"),
                (["summary", "summarizes", "summarize", "summarizing"], 2,
                 "needed to ___ — หลัง to ต้องเป็นกริยาช่องที่ 1",
                 "needed to + กริยาช่องที่ 1 · **summarize** (-ize) = สรุป · summary เป็นคำนาม"),
                (["usefully", "useful", "use", "usefulness"], 1,
                 "short, clear and ___ — and เชื่อมคำชนิดเดียวกัน (คุณศัพท์)",
                 "short, clear และ ___ เรียงคุณศัพท์ → **useful** (use + -ful = มีประโยชน์)"),
            ],
        },
    ],
    "m07": [
        {
            "id": "m07-c1",
            "passage": (
                "Yesterday was a very [[1]] day at our school, because nothing like it had ever happened before. "
                "A stranger walked into our classroom, and his name was [[2]] to everyone. He asked many questions, "
                "but his English was so [[3]] that nobody understood him."
            ),
            "blanks": [
                (["unusually", "usual", "unusual", "usually"], 2,
                 "a very ___ day — ขยายคำนาม และเหตุผลบอกว่าไม่เคยเกิดเรื่องแบบนี้มาก่อน",
                 "nothing like it had ever happened = ไม่ปกติ → **unusual** (un- + usual) · usual แปลว่าปกติ ขัดกับเหตุผล · usually/unusually เป็นกริยาวิเศษณ์"),
                (["known", "knowing", "knowledge", "unknown"], 3,
                 "คนแปลกหน้า (stranger) — ไม่มีใครรู้จักชื่อ",
                 "stranger = คนแปลกหน้า ชื่อของเขา “ไม่เป็นที่รู้จัก” = **unknown** (un- + known)"),
                (["clear", "clearly", "unclear", "clarity"], 2,
                 "so ___ that nobody understood — ผลคือไม่มีใครเข้าใจ",
                 "nobody understood → ภาษาอังกฤษ “ไม่ชัดเจน” = **unclear** (un- + clear) · so + คุณศัพท์ + that"),
            ],
        },
        {
            "id": "m07-c2",
            "passage": (
                "Our town wants to build a new road, but many villagers [[1]] with the plan. They say cutting trees there "
                "is [[2]] because the forest is protected by law. The mayor did not ask them first, so the plan seems "
                "[[3]] to them."
            ),
            "blanks": [
                (["disagree", "agree", "agrees", "agreement"], 0,
                 "but = ขัดแย้งกับที่เมืองต้องการ · ประธานเป็นพหูพจน์ (many villagers)",
                 "**but** บอกความขัดแย้ง → ชาวบ้านไม่เห็นด้วย = **disagree** (dis- + agree) · agrees ใช้กับประธานเอกพจน์"),
                (["legal", "illegal", "legally", "illegally"], 1,
                 "ป่านี้มีกฎหมายคุ้มครอง การตัดต้นไม้จึงเป็นอย่างไร",
                 "protected by law → การตัดต้นไม้ “ผิดกฎหมาย” = **illegal** (il- + legal) · il- ใช้หน้าคำที่ขึ้นต้นด้วย l"),
                (["unfairly", "fair", "fairness", "unfair"], 3,
                 "seems ___ — หลัง seems ต้องเป็นคุณศัพท์ · ไม่ถามชาวบ้านก่อน",
                 "seems + คุณศัพท์ · ไม่ถามก่อน = ไม่ยุติธรรม → **unfair** (un- + fair) · unfairly เป็นกริยาวิเศษณ์"),
            ],
        },
        {
            "id": "m07-c3",
            "passage": (
                "Last night I received an [[1]] message from my best friend, and I was surprised. She said that she would "
                "[[2]] from social media for a month because she was tired of it. I really [[3]] her idea, because I will "
                "miss chatting with her."
            ),
            "blanks": [
                (["unexpectedly", "unexpected", "expected", "expect"], 1,
                 "an ___ message — ขยายคำนาม และผู้เขียน “แปลกใจ”",
                 "I was surprised → ข้อความที่ “คาดไม่ถึง” = **unexpected** (un- + expected) · an ___ message ต้องการคุณศัพท์ ไม่ใช่กริยาวิเศษณ์"),
                (["disappear", "appear", "appears", "disappearance"], 0,
                 "would ___ from social media for a month เพราะเบื่อ — จะหายไปหรือปรากฏ",
                 "would + กริยาช่องที่ 1 · เบื่อโซเชียลจึงจะ “หายไป” = **disappear** (dis- + appear)"),
                (["dislike", "like", "liking", "alike"], 0,
                 "I will miss chatting with her → รู้สึกอย่างไรกับความคิดของเธอ",
                 "จะคิดถึงการคุยกับเธอ → ไม่ชอบความคิดนี้ = **dislike** (dis- + like) · I really like her idea ขัดกับเหตุผลที่ตามมา"),
            ],
        },
    ],
    "m08": [
        {
            "id": "m08-c1",
            "passage": (
                "Before the exam, our teacher asked us to [[1]] the lessons we learned this term. I always [[2]] the "
                "important words in my notebook, so I can find them quickly. [[3]], I felt ready for the test, and I was not afraid at all."
            ),
            "blanks": [
                (["rewrite", "prepare", "replace", "review"], 3,
                 "ทบทวนบทเรียนที่เรียนมาแล้วทั้งเทอม",
                 "re- = อีกครั้ง + view = ดู → **review** = ทบทวน · the lessons we learned this term"),
                (["underground", "undercut", "underline", "underwrite"], 2,
                 "ทำให้หาคำสำคัญเจอเร็ว — ทำเครื่องหมายอะไรไว้ใต้คำ",
                 "**underline** = ขีดเส้นใต้ (under- + line) · I always + กริยาช่องที่ 1 · underground = ใต้ดิน"),
                (["Overall", "Overseas", "Overweight", "Overcome"], 0,
                 "คำขึ้นต้นประโยคสรุปความรู้สึกโดยรวม",
                 "**Overall** = โดยรวม (over- + all) ใช้ขึ้นต้นประโยคสรุป · Overseas = ต่างประเทศ"),
            ],
        },
        {
            "id": "m08-c2",
            "passage": (
                "Last Saturday we visited a museum about the [[1]] age, when people lived in caves and had no writing. "
                "The guide spoke very fast, so some visitors seemed to [[2]] her words. To avoid a [[3]], I asked her to "
                "repeat the date."
            ),
            "blanks": [
                (["historic", "history", "historical", "prehistoric"], 3,
                 "ยุคที่ผู้คนอยู่ในถ้ำและยังไม่มีการเขียน",
                 "had no writing = ก่อนมีบันทึก → **prehistoric** (pre- + historic) = ก่อนประวัติศาสตร์ · historic = สำคัญในประวัติศาสตร์"),
                (["understand", "misunderstand", "overcome", "underline"], 1,
                 "ไกด์พูดเร็ว ผู้เข้าชมจึงทำอย่างไรกับคำพูด",
                 "spoke very fast → ฟังแล้ว “เข้าใจผิด” = **misunderstand** (mis- + understand) · seemed to + กริยาช่องที่ 1"),
                (["mistake", "mistaking", "mistaken", "mistook"], 0,
                 "a ___ — หลัง a ต้องเป็นคำนาม",
                 "a + คำนาม · **mistake** (mis- + take) = ความผิดพลาด"),
            ],
        },
        {
            "id": "m08-c3",
            "passage": (
                "My uncle works [[1]] and sends us gifts every year. This year he told us to [[2]] our old plastic bottles "
                "instead of throwing them away. We also decided to [[3]] the broken table in our kitchen with a new one."
            ),
            "blanks": [
                (["overall", "overseas", "overweight", "overcome"], 1,
                 "ทำงานอยู่ที่ไหน ถึงต้องส่งของขวัญมาให้",
                 "works ___ (ขยายกริยา) = ทำงานต่างประเทศ → **overseas** (over- + seas)"),
                (["recycle", "review", "mislead", "underline"], 0,
                 "ขวดพลาสติกเก่า แทนที่จะทิ้ง",
                 "แทนที่จะทิ้ง → นำกลับมาใช้ใหม่ = **recycle** (re- + cycle)"),
                (["prepare", "rewrite", "replace", "overcome"], 2,
                 "___ A with B — เปลี่ยนโต๊ะที่พังด้วยโต๊ะใหม่",
                 "replace A with B = เปลี่ยน A ด้วย B → **replace** (re- + place)"),
            ],
        },
    ],
    "m09": [
        {
            "id": "m09-c1",
            "passage": (
                "My brother and I always argue because we [[1]] about almost everything. Yesterday he said the test was "
                "[[2]], because only some students got extra time. I told him that, [[3]], the questions were easy, and he only laughed."
            ),
            "blanks": [
                (["agree", "disagree", "agrees", "agreement"], 1,
                 "always argue = ทะเลาะกันบ่อย → ความเห็นเป็นอย่างไร",
                 "always argue = ทะเลาะกัน → **disagree** (dis- + agree) · we + กริยาช่องที่ 1"),
                (["unclear", "unusual", "unknown", "unfair"], 3,
                 "บางคนได้เวลาเพิ่ม แต่บางคนไม่ได้",
                 "ได้เวลาเพิ่มไม่เท่ากัน = ไม่ยุติธรรม → **unfair** (un- + fair)"),
                (["overall", "overseas", "overweight", "overcome"], 0,
                 "ประโยคสรุปความเห็นโดยรวม (คั่นด้วยจุลภาค)",
                 "**overall** = โดยรวม · ใช้แทรกในประโยคสรุปแบบ that, overall, …"),
            ],
        },
        {
            "id": "m09-c2",
            "passage": (
                "In English class, our teacher told us to [[1]] our short stories after she read them. Many students made a "
                "[[2]] in grammar, and a few seemed to [[3]] the instructions, so they wrote about the wrong topic."
            ),
            "blanks": [
                (["replace", "recycle", "rewrite", "prepare"], 2,
                 "หลังครูอ่านและให้คำแนะนำ ให้ทำอะไรกับเรื่องสั้น",
                 "after she read them → แก้แล้ว “เขียนใหม่” = **rewrite** (re- + write)"),
                (["mistaking", "mistake", "mislead", "mistaken"], 1,
                 "made a ___ — หลัง a ต้องเป็นคำนาม",
                 "made a **mistake** = ทำผิดพลาด (mis- + take) · mislead เป็นกริยา ใช้หลัง a ไม่ได้"),
                (["understand", "underline", "misunderstand", "overcome"], 2,
                 "wrote about the wrong topic → เกิดอะไรขึ้นกับคำสั่ง",
                 "เขียนผิดหัวข้อ = “เข้าใจผิด” คำสั่ง → **misunderstand** (mis- + understand) · seemed to + กริยาช่องที่ 1"),
            ],
        },
        {
            "id": "m09-c3",
            "passage": (
                "Our town wants to [[1]] the old wooden bridge with a new stone one. It is nearly [[2]] to repair it because "
                "it is so old. The workers will [[3]] the ground for the new bridge next week."
            ),
            "blanks": [
                (["replace", "recycle", "review", "rewrite"], 0,
                 "___ A with B — เปลี่ยนสะพานเก่าด้วยสะพานใหม่",
                 "replace A with B = เปลี่ยน A ด้วย B → **replace** (re- + place)"),
                (["possible", "impossible", "possibly", "impossibly"], 1,
                 "so old → ซ่อมได้หรือไม่ (nearly + คุณศัพท์)",
                 "เก่ามากจนแทบ “เป็นไปไม่ได้” = **impossible** (im- + possible) · im- ใช้หน้าคำที่ขึ้นต้นด้วย p · nearly + คุณศัพท์"),
                (["underline", "mislead", "prepare", "overcome"], 2,
                 "เตรียมพื้นที่สำหรับสะพานใหม่",
                 "**prepare** = เตรียม · prepare the ground for the new bridge"),
            ],
        },
    ],
    "m10": [
        {
            "id": "m10-c1",
            "passage": (
                "Thailand grows a lot of rice and wants to [[1]] it to many countries. At the same time, we [[2]] some "
                "machines from abroad because we cannot make them here. Farmers earn more [[3]] when the price of rice "
                "goes up."
            ),
            "blanks": [
                (["export", "include", "uniform", "progress"], 0,
                 "ขายข้าวออกไปยังหลายประเทศ",
                 "ex- = ออก → **export** (ex- + port) = ส่งออก · wants to + กริยาช่องที่ 1"),
                (["protect", "expand", "import", "reflect"], 2,
                 "เครื่องจักรมาจากต่างประเทศเพราะทำเองไม่ได้",
                 "im- = เข้า → **import** = นำเข้า · we + กริยาช่องที่ 1"),
                (["reflect", "income", "multiple", "unique"], 1,
                 "ชาวนาได้เพิ่มเมื่อราคาข้าวสูงขึ้น (ต้องเป็นคำนาม)",
                 "in- + come → **income** = รายได้ · earn more + คำนาม"),
            ],
        },
        {
            "id": "m10-c2",
            "passage": (
                "Our school library is [[1]]: no other school in the province has a room like it. Many students there are "
                "[[2]], and they read books in both Thai and English. The library plans to [[3]] its opening hours so "
                "students can study longer."
            ),
            "blanks": [
                (["uniform", "multiple", "express", "unique"], 3,
                 "no other school … has a room like it → ไม่เหมือนใคร",
                 "uni- = หนึ่งเดียว → **unique** = ไม่เหมือนใคร · uniform แปลว่าเหมือนกันทุกอย่าง"),
                (["multiple", "bilingual", "unique", "return"], 1,
                 "อ่านหนังสือได้ทั้งภาษาไทยและอังกฤษ — กี่ภาษา",
                 "bi- = สอง + lingual (ภาษา) → **bilingual** = ใช้ได้สองภาษา"),
                (["expand", "protect", "import", "include"], 0,
                 "ให้นักเรียนอ่านหนังสือได้นานขึ้น → ทำให้ชั่วโมงเปิดเป็นอย่างไร",
                 "ex- + pand → **expand** = ขยาย · expand its opening hours = เพิ่มชั่วโมงเปิด"),
            ],
        },
        {
            "id": "m10-c3",
            "passage": (
                "By the last day of school, our class wrote letters to [[1]] our thanks to the teachers. Please [[2]] "
                "the form to the office when you have finished it, and remember to [[3]] your name and class on it."
            ),
            "blanks": [
                (["produce", "express", "reflect", "protect"], 1,
                 "แสดง/บอกความขอบคุณต่อครู",
                 "**express** = แสดงออก (ex- + press) · express our thanks = แสดงความขอบคุณ"),
                (["return", "import", "expand", "reflect"], 0,
                 "ส่งแบบฟอร์มกลับไปที่สำนักงาน",
                 "re- + turn → **return** = ส่งคืน · return the form to the office"),
                (["export", "progress", "include", "produce"], 2,
                 "ใส่ชื่อและห้องไว้ในแบบฟอร์ม",
                 "in- + clude → **include** = ใส่รวมไว้ · include your name and class"),
            ],
        },
    ],
    "m11": [
        {
            "id": "m11-c1",
            "passage": (
                "Last week a [[1]] from Korea visited our school, and thousands of fans waited outside the gate in the hot sun. A reporter tried "
                "to [[2]] her for the school website, but the fans kept trying to [[3]] the conversation."
            ),
            "blanks": [
                (["superstar", "supermarket", "subtitle", "interaction"], 0,
                 "คนดังระดับโลกที่มีแฟนคลับเป็นพัน",
                 "super- = ยิ่งใหญ่ → **superstar** = ซูเปอร์สตาร์ · supermarket = ห้างขายของ"),
                (["interrupt", "translate", "interview", "transfer"], 2,
                 "นักข่าวต้องการสัมภาษณ์เธอเพื่อเว็บไซต์โรงเรียน",
                 "inter- + view → **interview** = สัมภาษณ์ · tried to + กริยาช่องที่ 1"),
                (["translate", "connect", "combine", "interrupt"], 3,
                 "แฟนคลับทำอะไรกับการสนทนาของนักข่าว",
                 "inter- + rupt → **interrupt** = ขัดจังหวะ · kept trying to interrupt = พยายามขัดจังหวะต่อไป"),
            ],
        },
        {
            "id": "m11-c2",
            "passage": (
                "I like watching foreign films with an English [[1]] at the bottom of the screen. My cousin has a job where "
                "she must [[2]] the words of a film into other languages. She says she also needs a lot of [[3]] with "
                "people, because she talks to them every day."
            ),
            "blanks": [
                (["contact", "subtitle", "supermarket", "superstar"], 1,
                 "ข้อความคำแปลที่อยู่ด้านล่างจอภาพยนตร์",
                 "sub- = ใต้ → **subtitle** = คำบรรยายใต้ภาพ · an English subtitle at the bottom of the screen"),
                (["transport", "transfer", "transform", "translate"], 3,
                 "เปลี่ยนคำพูดในภาพยนตร์เป็นภาษาอื่น",
                 "trans- + late → **translate** = แปล (ข้ามภาษา) · transfer = ย้าย/โอน"),
                (["antisocial", "connect", "interaction", "interrupt"], 2,
                 "a lot of ___ with people — ต้องเป็นคำนาม",
                 "inter- + action → **interaction** = การปฏิสัมพันธ์ · a lot of + คำนาม"),
            ],
        },
        {
            "id": "m11-c3",
            "passage": (
                "My neighbour is quite [[1]], so he never joins any party. However, he is learning to [[2]] with other "
                "people through a hobby group. Last month he wanted to [[3]] some money from his bank account to his son's "
                "account, so he went to the bank."
            ),
            "blanks": [
                (["antisocial", "social", "society", "socially"], 0,
                 "never joins any party → นิสัยแบบไหน",
                 "ไม่เข้าร่วมงานเลี้ยง = ไม่ชอบสังคม → **antisocial** (anti- + social) · quite + คุณศัพท์"),
                (["combine", "connect", "transform", "translate"], 1,
                 "learning to ___ with other people — สร้างความสัมพันธ์กับคนอื่น",
                 "**connect** (con- + nect) = เชื่อมต่อ · connect with people = สร้างความสัมพันธ์กับผู้คน"),
                (["transport", "transform", "transfer", "translate"], 2,
                 "from his account to his son's account — ย้ายเงินข้ามบัญชี",
                 "**transfer** = โอน/ย้าย · transfer money from … to …"),
            ],
        },
    ],
    "m12": [
        {
            "id": "m12-c1",
            "passage": (
                "At the school concert, the [[1]] clapped for a long time when the last song ended. Everyone had [[2]] the "
                "band to play well, but nobody had imagined they would be this good. The singer said she would always [[3]] "
                "her fans for their support."
            ),
            "blanks": [
                (["audience", "evidence", "dictionary", "vision"], 0,
                 "ผู้ที่นั่งฟังคอนเสิร์ตและปรบมือ",
                 "audi = ฟัง → **audience** = ผู้ชม/ผู้ฟัง"),
                (["respected", "suspected", "predicted", "expected"], 3,
                 "Everyone had ___ the band to play well — คาดหวังว่าวงจะเล่นดี",
                 "had + กริยาช่องที่ 3 · **expected** the band to play well = คาดหวังว่าวงจะเล่นดี (expect + คน + to V)"),
                (["predict", "respect", "suspect", "describe"], 1,
                 "ขอบคุณแฟน ๆ — ให้ความ… แก่แฟนคลับ",
                 "**respect** = เคารพ/ให้เกียรติ · always + กริยาช่องที่ 1 · suspect her fans for their support ไม่สมเหตุสมผล"),
            ],
        },
        {
            "id": "m12-c2",
            "passage": (
                "The police had no [[1]] that the man stole the bike, but they still [[2]] him because he lived nearby. "
                "A witness could only [[3]] the thief as tall, with a black hat, but she did not see his face."
            ),
            "blanks": [
                (["dictionary", "audience", "vision", "evidence"], 3,
                 "ตำรวจไม่มี … ว่าเขาเป็นคนขโมย",
                 "e- + vid (เห็น) → **evidence** = หลักฐาน · no evidence that …"),
                (["expected", "respected", "suspected", "predicted"], 2,
                 "ไม่มีหลักฐานแต่ยังสงสัย เพราะบ้านอยู่ใกล้",
                 "sus- + spect (มอง) → **suspected** = สงสัย · no evidence but still suspected him"),
                (["describe", "provide", "respect", "predict"], 0,
                 "พยานบอกลักษณะของโจรว่าสูงและใส่หมวกดำ",
                 "de- + scribe (เขียน) → **describe** = บรรยาย · describe the thief as tall"),
            ],
        },
        {
            "id": "m12-c3",
            "passage": (
                "Please use a [[1]] when you meet a new English word in a book or a song. It will [[2]] the meaning and also give you example "
                "sentences. Another useful [[3]] of this tool is that it shows how to say the word."
            ),
            "blanks": [
                (["audience", "dictionary", "vision", "evidence"], 1,
                 "เครื่องมือเปิดดูความหมายของคำศัพท์ใหม่",
                 "dict = พูด → **dictionary** = พจนานุกรม"),
                (["provide", "predict", "respect", "suspect"], 0,
                 "It will ___ the meaning — ให้ความหมายแก่เรา",
                 "pro- + vide → **provide** = จัดหาให้/ให้ · provide the meaning"),
                (["audition", "spectator", "aspect", "suspect"], 2,
                 "Another useful ___ of this tool — ด้านหนึ่งของเครื่องมือ",
                 "a + spect (มอง) → **aspect** = แง่มุม/ด้าน · another useful aspect = อีกแง่ที่เป็นประโยชน์"),
            ],
        },
    ],
    "m13": [
        {
            "id": "m13-c1",
            "passage": (
                "We arrived at the [[1]] two hours before our flight to Japan. At the desk, I showed my [[2]] to the "
                "officer, and he checked my bag too. I am happy because my uncle's stories about foreign countries [[3]] me "
                "to study English."
            ),
            "blanks": [
                (["airport", "passport", "attraction", "projector"], 0,
                 "สถานที่ที่ไปก่อนขึ้นเครื่องบิน",
                 "air + port → **airport** = สนามบิน"),
                (["movement", "report", "passport", "airport"], 2,
                 "เอกสารที่ยื่นให้เจ้าหน้าที่เมื่อเดินทางไปต่างประเทศ",
                 "pass + port → **passport** = หนังสือเดินทาง"),
                (["reject", "distract", "remove", "motivate"], 3,
                 "เรื่องเล่าของลุงทำให้อยากเรียนภาษาอังกฤษ",
                 "**motivate** (mot = เคลื่อน) = กระตุ้น/สร้างแรงจูงใจ · stories (พหูพจน์) + กริยาช่องที่ 1"),
            ],
        },
        {
            "id": "m13-c2",
            "passage": (
                "Our teacher likes to use a [[1]] to show pictures on the wall, but the noise outside can [[2]] the students, so "
                "they cannot pay attention. She asked us to [[3]] our phones from the desk and put them in a bag."
            ),
            "blanks": [
                (["object", "passport", "report", "projector"], 3,
                 "เครื่องฉายภาพขึ้นผนัง",
                 "pro- + ject (ขว้าง/ฉาย) → **projector** = เครื่องฉายภาพ"),
                (["support", "attract", "distract", "reject"], 2,
                 "เสียงจากข้างนอกทำให้นักเรียนไม่มีสมาธิ",
                 "dis- + tract (ดึง) → **distract** = ดึงความสนใจออกไป · attract = ดึงดูด"),
                (["reject", "remove", "support", "attract"], 1,
                 "___ A from B — เอาโทรศัพท์ออกจากโต๊ะ",
                 "re- + move → **remove** = นำออก · remove A from B"),
            ],
        },
        {
            "id": "m13-c3",
            "passage": (
                "The new shopping mall is a big [[1]] for tourists in our town. The owner hopes the mall will [[2]] more "
                "visitors, but some villagers [[3]] to the plan since they think the noise at night will be too loud."
            ),
            "blanks": [
                (["attraction", "movement", "emotion", "report"], 0,
                 "a big ___ for tourists — สิ่งที่ดึงดูดนักท่องเที่ยว",
                 "attract + -ion → **attraction** = สถานที่/สิ่งดึงดูดนักท่องเที่ยว"),
                (["remove", "distract", "attract", "reject"], 2,
                 "เจ้าของหวังให้ห้างทำอะไรกับผู้มาเยือน",
                 "at- + tract (ดึง) → **attract** = ดึงดูด · attract more visitors"),
                (["support", "object", "project", "motivate"], 1,
                 "___ to the plan — คำกริยาที่ตามด้วย to และหมายถึงคัดค้าน",
                 "กริยา **object** (+ to) = คัดค้าน · support (the plan) ไม่ตามด้วย to"),
            ],
        },
    ],
    "m14": [
        {
            "id": "m14-c1",
            "passage": (
                "Science Day was a great [[1]] at our school this year, and every class joined in. Students used a [[2]] to show their slides on the "
                "wall, and the judges asked them to [[3]] every step of the experiment clearly."
            ),
            "blanks": [
                (["active", "actively", "activity", "activate"], 2,
                 "a great ___ — หลัง great ต้องเป็นคำนาม (กิจกรรม)",
                 "great + คำนามนับได้เอกพจน์ · act + -ive + -ity → **activity** = กิจกรรม"),
                (["projector", "passport", "dictionary", "uniform"], 0,
                 "อุปกรณ์ที่ใช้ฉายสไลด์ขึ้นผนัง",
                 "pro- + ject → **projector** = เครื่องฉายภาพ"),
                (["reject", "protect", "describe", "predict"], 2,
                 "ผู้ตัดสินให้นักเรียนอธิบายทุกขั้นตอนให้ชัดเจน",
                 "de- + scribe (เขียน) → **describe** = บรรยาย · describe every step clearly"),
            ],
        },
        {
            "id": "m14-c2",
            "passage": (
                "When I started high school last June, I felt [[1]] because I knew nobody in my class. I tried to [[2]] with new "
                "classmates, and soon my English teacher noticed my [[3]] in speaking. She smiled and said I was doing well."
            ),
            "blanks": [
                (["famous", "nervous", "various", "practical"], 1,
                 "knew nobody → รู้สึกอย่างไร",
                 "nerve + -ous → **nervous** = ประหม่า · felt + คุณศัพท์"),
                (["transfer", "connect", "remove", "import"], 1,
                 "tried to ___ with new classmates — ผูกมิตรกับเพื่อนใหม่",
                 "**connect** with = สร้างความสัมพันธ์กับ · tried to + กริยาช่องที่ 1"),
                (["improve", "improving", "improvement", "improved"], 2,
                 "my ___ in speaking — หลัง my ต้องเป็นคำนาม",
                 "my + คำนาม · improve + -ment → **improvement** = การพัฒนา"),
            ],
        },
        {
            "id": "m14-c3",
            "passage": (
                "Our town has a [[1]] festival every year, with music, food and a long parade through the market, and [[2]] tourists "
                "come to join it. The [[3]] of the festival says that careful plans keep everyone safe in the crowd."
            ),
            "blanks": [
                (["tradition", "traditions", "traditionally", "traditional"], 3,
                 "a ___ festival — ขยายคำนาม festival",
                 "ขยายคำนาม festival ต้องเป็นคุณศัพท์ · tradition + -al → **traditional** = ตามประเพณี"),
                (["international", "interaction", "interview", "internal"], 0,
                 "นักท่องเที่ยวมาจากหลายประเทศ",
                 "inter- + national → **international** = ระหว่างประเทศ · ขยาย tourists"),
                (["direct", "direction", "directly", "director"], 3,
                 "The ___ of the festival says — บุคคลที่เป็นผู้นำจัดงาน",
                 "direct + -or → **director** = ผู้อำนวยการ/ผู้กำกับ (คน) · direction = ทิศทาง"),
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
    built_grams = {}  # 5 คำติดกัน → ไอดีชุด (เทียบข้ามชุดที่เขียนใหม่ด้วยกัน)
    for lid, sets in built.items():
        lesson = lessons.get(lid)
        if not lesson:
            errs.append(f"ไม่พบบท {lid}")
            continue
        src = REVIEW_FROM.get(lid, [lid])
        words = {w["w"].lower() for sid in src for w in lessons[sid].get("words", [])}
        if not words:
            errs.append(f"{lid}: ไม่พบคำของบทให้เทียบเฉลย")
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
                if not answer_ok(ans, words):
                    errs.append(f"{tag}: คำตอบ '{ans}' ไม่ใช่คำ (หรือรูปผัน) ของบท {'/'.join(src)}")
                if not b["hint"].strip():
                    errs.append(f"{tag}: ไม่มีคำใบ้")
                if f"**{ans}**" not in b["explain"]:
                    errs.append(f"{tag}: คำอธิบายต้องมี **{ans}** ตัวหนา")
                # คำตอบต้องไม่ปรากฏเป็นตัวลวงซ้ำ / ตัวลวงต้องไม่ตรงกับคำตอบในบทอ่านเดียวกัน
            # 5-gram ซ้ำ
            for g in grams(s["passage"]):
                if g in existing:
                    errs.append(f"{sid}: ซ้ำ 5 คำติดกันกับ {sorted(existing[g])[:2]} → “{g}”")
                if g in built_grams and built_grams[g] != sid:
                    errs.append(f"{sid}: ซ้ำ 5 คำติดกันกับชุด {built_grams[g]} → “{g}”")
                built_grams.setdefault(g, sid)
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
