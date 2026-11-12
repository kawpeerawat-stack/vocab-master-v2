# ม.6 บทที่ 5–8 (อุปสรรค)
LESSONS = {}

LESSONS["b05"] = [
    ("F", "The teacher marked my answer as ______ because I wrote the wrong date.", "incorrect", ["correct", "correctly", "correction", "corrected"], "ครูให้ว่าผิด → ความหมายบวกหรือลบ", "หลัง as (ถูกให้เป็น…) ต้องเป็นคุณศัพท์ และความหมายลบ (wrong date) → in- + correct", "ไม่ถูกต้อง"),
    ("F", "Wearing shorts to a formal meeting is ______.", "inappropriate", ["appropriate", "appropriately", "appropriateness", "inappropriately"], "formal meeting + shorts → เหมาะหรือไม่เหมาะ", "หลัง is ต้องเป็นคุณศัพท์ และความหมายลบ → in- + appropriate", "ไม่เหมาะสม"),
    ("F", "It is ______ to be in two places at the same time.", "impossible", ["possible", "possibly", "impossibly", "possibility"], "หลัง It is ต้องเป็นคุณศัพท์ · ความหมายเป็นลบ", "ความหมายลบ และ p ใช้ im- → im- + possible", "เป็นไปไม่ได้"),
    ("F", "The customers became ______ after waiting an hour for their food.", "impatient", ["patient", "patiently", "patience", "impatiently"], "รอตั้งชั่วโมง → รู้สึกอย่างไร", "หลัง became ต้องเป็นคุณศัพท์ และความหมายลบ p ใช้ im- → im- + patient", "ใจร้อน"),
    ("F", "Copying music without permission is ______ in many countries.", "illegal", ["legal", "legally", "illegally", "legality"], "ทำโดยไม่ได้รับอนุญาต → ถูกหรือผิดกฎหมาย", "หลัง is ต้องเป็นคุณศัพท์ และความหมายลบ l ใช้ il- → il- + legal", "ผิดกฎหมาย"),
    ("F", "His argument was ______; the conclusion did not follow from the facts.", "illogical", ["logical", "logic", "logically", "illogically"], "สรุปไม่ตรงกับข้อเท็จจริง", "หลัง was ต้องเป็นคุณศัพท์ และความหมายลบ l ใช้ il- → il- + logical", "ไม่มีเหตุผล"),
    ("F", "Please don't mention that. It is ______ to our discussion.", "irrelevant", ["relevant", "relevance", "relevantly", "irrelevance"], "ไม่ควรพูดถึง → เกี่ยวข้องหรือไม่เกี่ยวข้อง", "หลัง is ต้องเป็นคุณศัพท์ และความหมายลบ r ใช้ ir- → ir- + relevant", "ไม่เกี่ยวข้อง"),
    ("F", "It was ______ of him to leave the baby alone at home.", "irresponsible", ["responsible", "responsibly", "responsibility", "irresponsibly"], "ปล่อยทารกไว้ลำพัง → ควรชมหรือตำหนิ", "หลัง It was … of him ต้องเป็นคุณศัพท์ และความหมายลบ r ใช้ ir-", "ไม่รับผิดชอบ"),
    ("F", "Many students ______ with the new rule and asked for a change.", "disagree", ["agree", "agreement", "agreeable", "disagreement"], "ขอให้เปลี่ยนกฎ → เห็นด้วยหรือไม่เห็นด้วย", "หลังประธาน (Many students) ต้องเป็นกริยา และความหมายลบ → dis- + agree", "ไม่เห็นด้วย"),
    ("F", "One ______ of living in the city is the noise.", "disadvantage", ["advantage", "advantages", "advantageous", "disadvantaged"], "เสียงดังเป็นข้อดีหรือข้อเสีย", "หลัง One ต้องเป็นคำนามเอกพจน์ และ noise เป็นข้อเสีย → dis- + advantage", "ข้อเสีย"),
    ("F", "Bad weather may ______ tourists from visiting the island.", "discourage", ["courage", "encourage", "courageous", "discouraging"], "may + ช่องว่าง + tourists from visiting", "หลัง may ต้องเป็นกริยา และ from visiting แปลว่าห้ามไม่ให้ไป → dis- + courage", "ทำให้ท้อ, ห้ามปราม"),
    ("F", "Heavy rain in April is ______ in this region, so people were surprised.", "unexpected", ["expected", "expect", "expectation", "unexpectedly"], "คนประหลาดใจ → เป็นสิ่งที่คาดไว้หรือไม่", "หลัง is ต้องเป็นคุณศัพท์ และความหมายลบ (people were surprised) → un- + expected", "ที่ไม่คาดคิด"),
    ("F", "This is a ______ area, so please do not smoke.", "non-smoking", ["smoking", "smoker", "smoked", "smokeless"], "please do not smoke", "อยู่หน้าคำนาม area และห้ามสูบ → non- + smoking", "ห้ามสูบบุหรี่"),
    ("F", "I'm ______ about which university to choose; I need more time.", "uncertain", ["certain", "certainly", "certainty", "uncertainly"], "ต้องการเวลาเพิ่ม → แน่ใจหรือไม่แน่ใจ", "หลัง I'm ต้องเป็นคุณศัพท์ และความหมายลบ → un- + certain", "ไม่แน่ใจ"),

    ("T", "part", "คำตรงข้ามของ **regular** (สม่ำเสมอ) สะกดอย่างไร", "irregular", ["unregular", "inregular", "imregular", "disregular"], "regular ขึ้นต้นด้วยตัวอักษร r", "ขึ้นต้นด้วย r ใช้ ir- → **irregular** (ไม่สม่ำเสมอ)"),
    ("T", "part", "คำตรงข้ามของ **logical** สะกดอย่างไร", "illogical", ["unlogical", "inlogical", "imlogical", "dislogical"], "logical ขึ้นต้นด้วยตัวอักษร l", "ขึ้นต้นด้วย l ใช้ il- → **illogical** (ไม่มีเหตุผล)"),
    ("T", "part", "คำตรงข้ามของ **patient** (อดทน) สะกดอย่างไร", "impatient", ["unpatient", "dispatient", "irpatient", "nonpatient"], "patient ขึ้นต้นด้วยตัวอักษร p", "ขึ้นต้นด้วย p ใช้ im- → **impatient** (ใจร้อน)"),
    ("T", "part", "คำตรงข้ามของ **agree** (เห็นด้วย) สะกดอย่างไร", "disagree", ["unagree", "inagree", "imagree", "nonagree"], "กริยามักใช้ dis-", "กริยา agree ใช้ dis- → **disagree** (ไม่เห็นด้วย)"),
    ("T", "part", "อุปสรรคปฏิเสธ เช่น un- และ dis- เปลี่ยนอะไรของคำเดิม", "เปลี่ยนความหมายเป็นตรงข้าม แต่ชนิดคำเหมือนเดิม", ["เปลี่ยนชนิดคำเป็นคำนามเสมอ", "เปลี่ยนเวลาของกริยาเป็นอดีต", "ทำให้คำเป็นพหูพจน์", "ไม่เปลี่ยนอะไรเลย"], "fair (adj.) → unfair (?)", "อุปสรรคปฏิเสธเปลี่ยนความหมายเป็นตรงข้าม แต่ **ชนิดคำเหมือนเดิม** เช่น fair (adj.) → unfair (adj.)"),

    ("T", "trap", "คำใดขึ้นต้นด้วย in- แต่ **ไม่ได้** แปลว่า \"ไม่\"", "income", ["incorrect", "inappropriate", "incomplete", "invisible"], "ตัด in- ออกแล้วต้องได้คำที่มีความหมายตรงข้าม", "**income** = in (เข้า) + come (มา) = เงินที่เข้ามา → รายได้ ตัด in- แล้วไม่ได้คำตรงข้าม ส่วนตัวเลือกอื่นตัด in- แล้วได้คำที่มีความหมายตรงข้าม"),
    ("T", "trap", "คำตรงข้ามของ **encourage** (ให้กำลังใจ) คือข้อใด", "discourage", ["courage", "encouragement", "ensure", "enable"], "เปลี่ยน en- เป็นอุปสรรคปฏิเสธ", "en- ถูกแทนที่ด้วย dis- → **discourage** (ทำให้ท้อ, ห้ามปราม)"),
]

LESSONS["b06"] = [
    ("F", "I'm sorry, I ______ your question. Could you repeat it?", "misunderstood", ["understood", "understand", "misunderstand", "understanding"], "ขอให้พูดซ้ำ → เข้าใจผิดหรือเข้าใจถูก", "ต้องเป็นกริยาช่อง 2 (เล่าเหตุการณ์ที่ผ่านมา) และเกิดความผิดพลาด → mis- + understood", "เข้าใจผิด"),
    ("F", "Don't let the title ______ you; the book is actually very good.", "mislead", ["lead", "leading", "misled", "misleading"], "Don't let you + กริยาช่อง 1", "หลัง let you ต้องเป็นกริยาช่อง 1 และ title ทำให้เข้าใจผิด → mis- + lead", "ทำให้เข้าใจผิด"),
    ("F", "She has worked ______ for ten years.", "overseas", ["oversee", "overseen", "overseer", "overweight"], "ช่องว่างขยายกริยา worked", "ขยายกริยา worked บอก \"ที่ไหน\" → over- + seas = ต่างประเทศ", "ต่างประเทศ, โพ้นทะเล"),
    ("F", "The doctor told him to lose weight because he is ______.", "overweight", ["underweight", "weightless", "weighing", "outweigh"], "lose weight → น้ำหนักเกินหรือต่ำกว่าเกณฑ์", "หลัง is ต้องเป็นคุณศัพท์ และต้องลดน้ำหนัก → over- + weight", "น้ำหนักเกิน"),
    ("F", "Please ______ the key words in your answer.", "underline", ["under", "underlined", "underlying", "overline"], "Please + ช่องว่าง (ประโยคคำสั่ง)", "Please + กริยาช่อง 1 under- + line = ขีดเส้นใต้", "ขีดเส้นใต้"),
    ("F", "Never ______ your opponent; even weak teams can win.", "underestimate", ["overestimate", "estimate", "estimation", "estimated"], "even weak teams can win → ประเมินต่ำหรือสูงเกินไป", "ประโยคห้าม Never + กริยาช่อง 1 และทีมอ่อนก็ชนะได้ → under- + estimate", "ประเมินต่ำเกินไป"),
    ("F", "She worked hard to ______ her fear of speaking in public.", "overcome", ["overcame", "overcoming", "become", "outcome"], "worked hard to + ช่องว่าง", "หลัง to ต้องเป็นกริยาช่อง 1 over- (ข้าม) + come", "เอาชนะ, ก้าวข้าม"),
    ("F", "We need to ______ the old computers with new ones.", "replace", ["place", "placement", "replaced", "placing"], "need to + ช่องว่าง + … with new ones", "หลัง need to ต้องเป็นกริยาช่อง 1 re- + place = เอาอันใหม่มาวางแทน", "แทนที่"),
    ("F", "Can you ______ the name of the singer in that song?", "recall", ["call", "called", "calling", "recalled"], "Can you + ช่องว่าง", "หลัง Can you ต้องเป็นกริยาช่อง 1 re- + call = เรียกความจำกลับมา", "นึกออก"),
    ("F", "Please ______ plastic bottles instead of throwing them away.", "recycle", ["cycle", "cycling", "recycled", "cyclist"], "Please + ช่องว่าง + … instead of throwing away", "Please + กริยาช่อง 1 re- + cycle = นำกลับมาใช้ใหม่", "นำกลับมาใช้ใหม่"),
    ("F", "The football match was ______ because of the storm.", "postponed", ["postpone", "postponing", "post-war", "postcard"], "was + ช่องว่าง + because of the storm", "was + กริยาช่อง 3 (ถูกกระทำ) post- (หลัง) + pone = เลื่อนไปทีหลัง", "เลื่อนออกไป"),
    ("F", "We should ______ for the exam at least two weeks in advance.", "prepare", ["repair", "prepared", "preparing", "preview"], "should + ช่องว่าง + for the exam", "หลัง should ต้องเป็นกริยาช่อง 1 pre- (ก่อน) + pare", "เตรียม (ไว้ก่อน)"),

    ("T", "trap", "คำใดขึ้นต้นด้วย re- แต่ตัด re- ออกแล้ว **ไม่ได้คำ** (ไม่ได้แปลว่า \"อีกครั้ง\")", "reduce", ["review", "replace", "recycle", "rewrite"], "ตัด re- ออกแล้วส่วนที่เหลือต้องเป็นคำที่มีความหมาย", "reduce = re + duce (duce ไม่ใช่คำ) เป็น re- ติดราก แปลว่า ลด ส่วนตัวเลือกอื่นตัด re- แล้วได้ view, place, cycle, write"),
    ("T", "trap", "อุปสรรค **over-** ในคำว่า **overseas** มีความหมายใด", "ข้าม / โพ้น (ข้ามทะเลไป)", ["มากเกินไป", "ใต้ / น้อยเกินไป", "อีกครั้ง", "ก่อน"], "over- มี 2 ความหมาย: เกินไป กับ เหนือ/ข้าม", "over + seas = ข้ามทะเลไป → **ต่างประเทศ** ต่างจาก overweight ที่ over- แปลว่า มากเกินไป"),

    ("T", "context", "\"Please **recall** what you did last weekend.\" คำที่เน้นแปลว่าอะไร", "นึกออก, ระลึกได้", ["เลื่อนออกไป", "นำกลับมาใช้ใหม่", "ประเมินต่ำเกินไป", "เตรียมตัว"], "re- + call", "re- (กลับ) + call (เรียก) = เรียกความจำกลับมา → **นึกออก**"),
    ("T", "context", "\"**Overall**, the project was a success.\" คำที่เน้นแปลว่าอะไร", "โดยรวม", ["ต่างประเทศ", "มากเกินไป", "อีกครั้ง", "ก่อนหน้านี้"], "over- + all ขึ้นต้นประโยคสรุป", "over- + all = ครอบคลุมทั้งหมด → **โดยรวม** มักขึ้นต้นประโยคสรุป"),
]

LESSONS["b07"] = [
    ("F", "The company plans to ______ its business to Asia next year.", "expand", ["expansion", "expanded", "expanding", "expect"], "plans to + ช่องว่าง", "หลัง plans to ต้องเป็นกริยาช่อง 1 ex (ออก) + pand (กาง)", "ขยาย"),
    ("F", "The price of the ticket ______ tax, so you don't have to pay anything extra.", "includes", ["excludes", "include", "including", "included"], "don't have to pay extra → รวมหรือไม่รวม", "ประธานเอกพจน์ (The price) ใช้ includes และ so you don't have to pay extra แปลว่ารวมไว้แล้ว", "รวมอยู่ด้วย"),
    ("F", "Teachers should ______ every student in group activities.", "involve", ["involved", "involvement", "evolve", "revolve"], "should + ช่องว่าง + every student", "หลัง should ต้องเป็นกริยาช่อง 1 in (ใน) + volve (หมุน) = ดึงเข้ามามีส่วนร่วม", "เกี่ยวข้อง, มีส่วนร่วม"),
    ("F", "The number of smokers has ______ from 30% to 20% over ten years.", "decreased", ["increased", "decrease", "decreasing", "decline"], "จาก 30% เป็น 20% → เพิ่มหรือลด", "has + กริยาช่อง 3 และตัวเลขลดลง → de (ลง) + crease", "ลดลง"),
    ("F", "The mayor wants to ______ tourism to bring more money to the town.", "promote", ["promotion", "promoted", "promoting", "remove"], "wants to + ช่องว่าง", "หลัง wants to ต้องเป็นกริยาช่อง 1 pro (ไปข้างหน้า) + mote (เคลื่อน)", "ส่งเสริม"),
    ("F", "Wearing a helmet can ______ your head from injury.", "protect", ["protection", "protective", "protected", "project"], "can + ช่องว่าง + your head from injury", "หลัง can ต้องเป็นกริยาช่อง 1 pro (หน้า) + tect (คลุม) = ปกป้อง", "ปกป้อง"),
    ("F", "A mirror can ______ light, so you can see yourself in it.", "reflect", ["reflection", "reflective", "reflected", "reveal"], "can + ช่องว่าง + light", "หลัง can ต้องเป็นกริยาช่อง 1 re (กลับ) + flect (งอ)", "สะท้อน"),
    ("F", "The investigation will ______ the truth about the accident.", "reveal", ["revealed", "revelation", "revealing", "reflect"], "will + ช่องว่าง + the truth", "หลัง will ต้องเป็นกริยาช่อง 1 re + veal (ผ้าคลุม) = เปิดผ้าคลุมออก", "เปิดเผย"),
    ("F", "Thailand will ______ rice to more than 100 countries.", "export", ["import", "exports", "exported", "exporter"], "will + ช่องว่าง + rice to countries", "หลัง will ต้องเป็นกริยาช่อง 1 และขาย \"ไปยัง\" ประเทศอื่น → ex (ออก) + port", "ส่งออก"),
    ("F", "Her monthly ______ is not enough to pay for the rent.", "income", ["outcome", "overcome", "incoming", "outcomes"], "her + ช่องว่าง + is not enough to pay", "หลัง her ต้องเป็นคำนามเอกพจน์ เงินที่เข้ามาในแต่ละเดือน → in (เข้า) + come", "รายได้"),
    ("F", "Our success will ______ on how much we practice.", "depend", ["dependent", "dependence", "depended", "independent"], "will + ช่องว่าง + on …", "หลัง will ต้องเป็นกริยาช่อง 1 depend on = ขึ้นอยู่กับ", "พึ่งพา, ขึ้นอยู่กับ"),
    ("F", "A ______ child can speak both Thai and English.", "bilingual", ["multilingual", "unilingual", "bilingualism", "language"], "สองภาษา (Thai + English)", "a + ช่องว่าง + child ต้องเป็นคุณศัพท์ bi- (สอง) + lingual (ภาษา)", "สองภาษา"),

    ("T", "part", "คำใดขึ้นต้นด้วย **ex-** และแปลว่า \"ออก / เกินออกไป\"", "exceed", ["example", "exact", "exam", "expert"], "ex = ออก", "ex (ออก) + ceed (ไป) = ไปเกินออกไป → **exceed** (เกิน) ส่วนตัวเลือกอื่นเป็นคำที่ขึ้นต้นด้วย ex แต่ไม่ได้แปลว่า ออก"),
    ("T", "part", "คำใดขึ้นต้นด้วย **uni-** (หนึ่ง)", "unique", ["bilingual", "triangle", "multiple", "reflect"], "uni = หนึ่ง", "uni (หนึ่ง) + que → **unique** (มีหนึ่งเดียว) ส่วน bi- = สอง tri- = สาม multi- = หลาย"),
    ("T", "part", "คำใดขึ้นต้นด้วย **multi-** (หลาย)", "multinational", ["unique", "bilingual", "triangle", "uniform"], "multi = หลาย", "multi (หลาย) + national → **multinational** (ข้ามชาติ / หลายประเทศ) ส่วน uni = หนึ่ง bi = สอง tri = สาม"),
    ("T", "part", "ข้อใดจับคู่อุปสรรคกับความหมายถูกต้อง", "pro- = ไปข้างหน้า, สนับสนุน", ["de- = ขึ้น", "ex- = เข้า", "re- = ไปข้างหน้า", "in- = ออก"], "ดูจาก promote, progress", "pro- แปลว่า **ไปข้างหน้า, สนับสนุน** (promote, progress) ส่วน de- = ลง, ex- = ออก, re- = กลับ, in- = เข้า"),

    ("T", "trap", "คำใดขึ้นต้นด้วย in- และแปลว่า **\"เข้า / ใน\"** ไม่ใช่ \"ไม่\"", "involve", ["incorrect", "inappropriate", "incomplete", "invisible"], "ตัด in- ออกแล้วต้องได้คำที่มีความหมายตรงข้าม", "involve = in (เข้า) + volve (หมุน) → เกี่ยวข้อง ส่วนตัวเลือกอื่น in- แปลว่า ไม่"),
    ("T", "trap", "ข้อใดเป็นคู่คำตรงข้ามที่ถูกต้อง", "export ↔ import", ["include ↔ involve", "promote ↔ protect", "reflect ↔ reveal", "expand ↔ exceed"], "ex- (ออก) ↔ in-/im- (เข้า)", "export (ส่งออก) ↔ **import** (นำเข้า) ส่วนคู่อื่นไม่ใช่คำตรงข้ามกัน"),

    ("T", "context", "\"The company will **expand** into new markets.\" คำที่เน้นแปลว่าอะไร", "ขยาย", ["ลดลง", "รวมอยู่ด้วย", "เปิดเผย", "ปกป้อง"], "ex (ออก) + pand (กาง)", "ex (ออก) + pand (กาง) = กางออก → **ขยาย**"),
    ("T", "context", "\"Prices **depend** on the season.\" คำที่เน้นแปลว่าอะไร", "ขึ้นอยู่กับ", ["ส่งออก", "ลดลง", "ส่งเสริม", "สะท้อน"], "de (ลง) + pend (แขวน)", "de (ลง) + pend (แขวน) = ห้อยอยู่กับสิ่งหนึ่ง → **ขึ้นอยู่กับ / พึ่งพา**"),
]

LESSONS["b08"] = [
    ("F", "Please ______ your laptop to the school Wi-Fi.", "connect", ["connection", "connected", "connecting", "disconnect"], "Please + ช่องว่าง", "Please + กริยาช่อง 1 con (ร่วมกัน) + nect (ผูก)", "เชื่อมต่อ"),
    ("F", "Everyone should ______ to the school fundraising by donating money.", "contribute", ["contribution", "contributed", "contributor", "distribute"], "should + ช่องว่าง + to … by donating", "หลัง should ต้องเป็นกริยาช่อง 1 และใช้ contribute to = มีส่วนทำให้เกิด / บริจาค", "มีส่วนทำให้เกิด, บริจาค"),
    ("F", "The football match is an ______ event with teams from ten countries.", "international", ["nation", "national", "nationally", "internationally"], "teams from ten countries → ในประเทศหรือระหว่างประเทศ", "an + ช่องว่าง + event ต้องเป็นคุณศัพท์ inter (ระหว่าง) + national", "ระหว่างประเทศ"),
    ("F", "The reporter will ______ the winner after the race.", "interview", ["interact", "interviewed", "interviewer", "interpret"], "will + ช่องว่าง + the winner", "หลัง will ต้องเป็นกริยาช่อง 1 inter (ระหว่าง) + view = พูดคุยสอบถามกัน", "สัมภาษณ์"),
    ("F", "Many animals cannot ______ in the desert without water.", "survive", ["survival", "survived", "survivor", "supervise"], "cannot + ช่องว่าง", "หลัง cannot ต้องเป็นกริยาช่อง 1 sur (เกิน) + vive (มีชีวิต)", "รอดชีวิต"),
    ("F", "She asked to ______ to another class because of her schedule.", "transfer", ["transform", "translate", "transport", "transferred"], "asked to + ช่องว่าง + to another class", "หลัง to ต้องเป็นกริยาช่อง 1 trans (ข้าม) + fer (นำ) = ย้ายข้าม", "ย้าย, โอน"),
    ("F", "A teacher will ______ the exam to make sure nobody cheats.", "supervise", ["supervision", "supervisor", "supervised", "survive"], "will + ช่องว่าง + the exam", "หลัง will ต้องเป็นกริยาช่อง 1 super (เหนือ) + vise (เห็น) = มองจากข้างบน", "ดูแล, ควบคุม"),
    ("F", "He took some ______ to fight the infection.", "antibiotics", ["antisocial", "submarines", "subtitles", "subways"], "fight the infection", "took some + คำนามพหูพจน์ anti (ต่อต้าน) + biotic (ชีวภาพ) = ยาต่อต้านเชื้อ", "ยาปฏิชีวนะ"),

    ("F", "The two countries have a long ______ over the border.", "conflict", ["conflicts", "conflicted", "confliction", "inflict"], "a long + ช่องว่าง (คำนามเอกพจน์)", "หลัง a long ต้องเป็นคำนามเอกพจน์ con (ร่วม) + flict (ตี) = ตีกัน", "ความขัดแย้ง"),
    ("F", "Online games allow more ______ between players from different countries.", "interaction", ["interact", "interactive", "interacted", "international"], "more + ช่องว่าง + between", "หลัง more ต้องเป็นคำนาม inter (ระหว่าง) + action", "ปฏิสัมพันธ์"),
    ("F", "The ______ of the film are in English, so I can read along.", "subtitles", ["subtitle", "subways", "submarines", "supervisors"], "are + อ่านตามได้", "ประธานพหูพจน์ (are) sub (ใต้) + title = คำบรรยายใต้ภาพ", "คำบรรยายใต้ภาพ"),
    ("F", "The students must ______ with each other to finish the project.", "cooperate", ["cooperation", "cooperative", "cooperated", "compete"], "must + ช่องว่าง + with each other", "หลัง must ต้องเป็นกริยาช่อง 1 co (ร่วมกัน) + operate", "ร่วมมือ"),

    ("T", "trap", "อุปสรรค **ex-** ที่แปลว่า \"อดีต\" (เช่น ex-president) มีลักษณะเฉพาะอย่างไร", "มีขีดคั่นเสมอ", ["ไม่มีขีดคั่น", "ใช้กับกริยาเท่านั้น", "แปลว่า ออก เหมือน export", "ใช้ท้ายคำ"], "ex- (อดีต) กับ ex- (ออก) เขียนต่างกัน", "ex- ที่แปลว่า **อดีต** มีขีดคั่นเสมอ (ex-president) ต่างจาก ex- ที่แปลว่า ออก (expand, export)"),
    ("T", "trap", "**inter-** กับ **trans-** ต่างกันอย่างไร", "inter = ระหว่าง · trans = ข้าม / เปลี่ยน", ["inter = ข้าม · trans = ระหว่าง", "inter = ใต้ · trans = เหนือ", "inter = ต่อต้าน · trans = ร่วมกัน", "สองตัวนี้ความหมายเหมือนกัน"], "international vs transfer", "inter = อยู่ **ระหว่าง** (international) · trans = **ข้าม**จากที่หนึ่งไปอีกที่ / เปลี่ยนสภาพ (transfer, transform)"),
]
