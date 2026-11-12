# ม.6 บทที่ 9–12 (รากศัพท์)
LESSONS = {}

LESSONS["b09"] = [
    ("T", "context", "\"Students must **respect** their teachers and classmates.\" คำที่เน้นแปลว่าอะไร", "เคารพ", ["ขอบคุณ", "คาดหวัง", "บรรยาย", "ปฏิเสธ"], "re (กลับ) + spect (มอง)", "re (กลับ) + spect (มอง) = มองกลับด้วยความนับถือ → **เคารพ**"),
    ("T", "context", "\"The book looks at the problem from many **aspects**.\" คำที่เน้นแปลว่าอะไร", "แง่มุม, ด้าน", ["ผู้ชม", "หลักฐาน", "คำศัพท์", "ข้อมูล"], "a (ไปยัง) + spect (มอง)", "a (ไปยัง) + spect (มอง) = ด้านที่มองไปเห็น → **แง่มุม / ด้าน**"),
    ("T", "context", "\"Scientists **predict** that the sea level will rise.\" คำที่เน้นแปลว่าอะไร", "ทำนาย", ["บรรยาย", "ระบุ", "สนับสนุน", "ห้าม"], "pre (ก่อน) + dict (พูด)", "pre (ก่อน) + dict (พูด) = พูดล่วงหน้า → **ทำนาย**"),
    ("T", "context", "\"The red light **indicates** that the machine is on.\" คำที่เน้นแปลว่าอะไร", "บ่งชี้", ["ทำนาย", "บรรยาย", "ขีดเส้นใต้", "คาดว่า"], "in (เข้า) + dic (ชี้)", "in + dic (พูด / ชี้) + -ate = ชี้ให้เห็น → **บ่งชี้**"),
    ("T", "context", "\"A **dictionary** helps you find the meaning of new words.\" คำที่เน้นแปลว่าอะไร", "พจนานุกรม", ["คำศัพท์", "บทละคร", "ผู้ชม", "หลักฐาน"], "dic = พูด", "dic (พูด) → หนังสือที่รวมคำพูดและความหมาย → **พจนานุกรม**"),
    ("T", "context", "\"The police found strong **evidence** at the scene.\" คำที่เน้นแปลว่าอะไร", "หลักฐาน", ["แง่มุม", "ข้อสงสัย", "มุมมอง", "บทสรุป"], "e (ออก) + vid (เห็น)", "e (ออก) + vid (เห็น) + ence = สิ่งที่ทำให้เห็นชัด → **หลักฐาน**"),
    ("T", "context", "\"She wrote a short **script** for the school play.\" คำที่เน้นแปลว่าอะไร", "บท (ละคร)", ["พจนานุกรม", "ผู้ชม", "คำบรรยายภาพ", "เพลงประกอบ"], "script = เขียน", "script (เขียน) → ข้อความที่เขียนไว้ให้นักแสดง → **บท (ละคร)**"),
    ("T", "context", "\"The teacher used a **visual** aid to explain the story.\" คำที่เน้นแปลว่าอะไร", "ทางการมองเห็น", ["ทางการได้ยิน", "ทางการเขียน", "ทางการพูด", "ทางการสัมผัส"], "vis = เห็น", "vis (เห็น) + -ual → เกี่ยวกับการมองเห็น → **ทางการมองเห็น**"),

    ("F", "We ______ you to arrive at 8 a.m.", "expect", ["inspect", "respect", "aspect", "suspect"], "We + ช่องว่าง + you to … (คาดว่าคุณจะมา)", "ต้องเป็นกริยาที่ตามด้วย you to … ex (ออก) + spect (มอง) = มองออกไปรอ", "คาดหวัง"),
    ("F", "The hotel will ______ breakfast for all guests.", "provide", ["provision", "provided", "providing", "provoke"], "will + ช่องว่าง", "หลัง will ต้องเป็นกริยาช่อง 1 pro (หน้า) + vide (เห็น)", "จัดหาให้"),
    ("F", "Last week, she ______ the accident to the police.", "described", ["describe", "describes", "describing", "description"], "Last week → เหตุการณ์ในอดีต", "Last week ต้องเป็นกริยาช่อง 2 de (ลง) + scribe (เขียน)", "บรรยาย"),
    ("F", "These symbols can ______ the way to the exit.", "indicate", ["indication", "indicated", "indicating", "indicator"], "can + ช่องว่าง", "หลัง can ต้องเป็นกริยาช่อง 1 in + dic + -ate", "บ่งชี้"),
    ("F", "The new word list will help you build your ______.", "vocabulary", ["vocal", "vocation", "advocate", "voice"], "build your + ช่องว่าง (เป็นกรรม)", "build your + คำนาม voc (เรียก / เสียง) → คำศัพท์", "คำศัพท์"),
    ("F", "The teacher used ______ aids such as pictures and charts.", "visual", ["visualize", "visually", "visibility", "invisible"], "ช่องว่างอยู่หน้า aids (คำนาม)", "อยู่หน้าคำนาม aids ต้องเป็นคุณศัพท์ vis (เห็น) + -ual", "ทางการมองเห็น"),
]

LESSONS["b10"] = [
    ("F", "Trucks ______ goods from the factory to the shops every day.", "transport", ["transports", "transported", "transporting", "transportation"], "Trucks (พหูพจน์) + ช่องว่าง + every day", "ประธานพหูพจน์ในปัจจุบันใช้กริยาช่อง 1 trans (ข้าม) + port (ขน)", "ขนส่ง"),
    ("F", "You must ______ your homework before Friday.", "submit", ["permit", "commit", "transmit", "admit"], "must + ช่องว่าง + your homework", "หลัง must ต้องเป็นกริยาช่อง 1 sub (ใต้) + mit (ส่ง) = ส่งให้ผู้ที่อยู่เหนือกว่า", "ส่ง (งาน)"),
    ("F", "The school does not ______ students to use phones in class.", "permit", ["permission", "permitted", "submit", "promise"], "does not + ช่องว่าง", "หลัง does not ต้องเป็นกริยาช่อง 1 per (ผ่าน) + mit (ส่ง) = ปล่อยให้ผ่าน", "อนุญาต"),
    ("F", "Factories ______ millions of cars every year.", "produce", ["product", "production", "productive", "reduce"], "Factories + ช่องว่าง + millions of cars", "หลังประธานพหูพจน์ต้องเป็นกริยา pro (ไปข้างหน้า) + duce (นำ)", "ผลิต"),
    ("F", "Electric cars help ______ air pollution.", "reduce", ["produce", "introduce", "reduction", "reduced"], "help + ช่องว่าง (ช่วยให้มลพิษ…)", "หลัง help ต้องเป็นกริยาช่อง 1 และมลพิษควรลดลง → re (กลับ) + duce (นำ)", "ลด"),
    ("F", "The bright colors ______ many visitors to the shop.", "attract", ["attraction", "attractive", "attracted", "distract"], "colors (พหูพจน์) + ช่องว่าง + visitors to the shop", "หลังประธานพหูพจน์ต้องเป็นกริยา และดึงคนเข้าร้าน → at (ไปยัง) + tract (ดึง)", "ดึงดูด"),
    ("F", "Loud music can ______ students from studying.", "distract", ["attract", "distraction", "distracted", "contract"], "can + ช่องว่าง + students from studying", "หลัง can ต้องเป็นกริยาช่อง 1 และ from studying = ทำให้เสียสมาธิ → dis (แยก) + tract (ดึง)", "ทำให้เสียสมาธิ"),
    ("F", "The two companies signed a ______ to work together for five years.", "contract", ["contact", "contrast", "conduct", "content"], "signed a + ช่องว่าง", "signed a + คำนาม con (ร่วม) + tract (ดึง) = ดึงเข้าหากัน → สัญญา", "สัญญา"),
    ("F", "The police will ______ a full investigation.", "conduct", ["conductor", "conducted", "induce", "deduct"], "will + ช่องว่าง + a full investigation", "หลัง will ต้องเป็นกริยาช่อง 1 con + duct ใช้กับ investigation / study / experiment", "ดำเนินการ, จัด"),
    ("F", "The class is working on a science ______ about recycling.", "project", ["projection", "projector", "object", "reject"], "a science + ช่องว่าง", "a science + ช่องว่าง ต้องเป็นคำนามเอกพจน์ pro (ไปข้างหน้า) + ject (โยน) = สิ่งที่โยนไปข้างหน้า", "โครงการ"),
    ("F", "The manager decided to ______ my request because the budget was full.", "reject", ["rejection", "rejected", "subject", "inject"], "decided to + ช่องว่าง", "หลัง decided to ต้องเป็นกริยาช่อง 1 re (กลับ) + ject (โยน) = โยนกลับ", "ปฏิเสธ"),
    ("F", "Learning a language needs strong ______.", "motivation", ["motivate", "motivated", "motion", "emotion"], "needs strong + ช่องว่าง", "หลัง strong ต้องเป็นคำนาม mot (เคลื่อน) → motivation", "แรงจูงใจ"),

    ("T", "trap", "ข้อใดเป็นคู่คำจากรากศัพท์ **tract** ที่อุปสรรคทำให้ความหมายต่างกัน", "attract ↔ distract", ["export ↔ import", "reduce ↔ produce", "submit ↔ permit", "project ↔ reject"], "tract = ดึง", "at·tract (ดึงเข้า) ↔ dis·tract (ดึงออก) ส่วนคู่อื่นเป็นรากอื่น (port, duc, mit, ject)"),
    ("T", "trap", "รากศัพท์ **port** ในคำว่า **opportunity** (โอกาส) แปลว่าอะไร", "ท่าเรือ", ["ขน, แบก", "ส่ง", "นำ", "ดึง"], "op (ไปยัง) + port + -unity", "ใน opportunity ราก port มาจากคำว่า \"ท่าเรือ\" → ลมพาเรือเข้าท่า = **โอกาส** ไม่ได้แปลว่า ขน เหมือนใน transport"),

    ("T", "context", "\"The company will **introduce** a new phone next month.\" คำที่เน้นแปลว่าอะไร", "เปิดตัว, แนะนำ", ["ผลิต", "ปฏิเสธ", "ส่ง", "ดึงดูด"], "intro (เข้าไป) + duce (นำ)", "intro (เข้าไป) + duce (นำ) = นำเข้ามาให้รู้จัก → **แนะนำ / เปิดตัว**"),
    ("T", "context", "\"The study was **conducted** at three schools.\" คำที่เน้นแปลว่าอะไร", "ดำเนินการ, จัดทำ", ["ผลิต", "ส่ง", "ปฏิเสธ", "โยน"], "con + duct", "con + duct (นำ) = นำพาให้เกิดขึ้น → **ดำเนินการ / จัดทำ**"),
]

LESSONS["b11"] = [
    ("F", "Which writer do you ______: Shakespeare or Dickens?", "prefer", ["preference", "preferred", "refer", "infer"], "do you + ช่องว่าง + A or B", "หลัง do you ต้องเป็นกริยาช่อง 1 pre (ก่อน) + fer (นำ) = เลือกก่อน", "ชอบ…มากกว่า"),
    ("F", "The writer never says it directly, but he ______ that the project is difficult.", "implies", ["infers", "imply", "implication", "implied"], "ผู้เขียนไม่พูดตรง ๆ (ประธานเอกพจน์ ปัจจุบัน)", "ผู้เขียน **บอกเป็นนัย** = implies (ส่วน infer เป็นหน้าที่ของผู้อ่าน) และประธานเอกพจน์เติม -s", "บอกเป็นนัย"),
    ("F", "From the facts, we can ______ that sales will increase.", "infer", ["imply", "refer", "prefer", "differ"], "จากข้อเท็จจริง ผู้อ่านสรุปเอง", "ผู้อ่านสรุปเองจากหลักฐาน = infer", "อนุมาน, สรุปเอง"),
    ("F", "The word \"it\" in line 3 can ______ to the new law.", "refer", ["refers", "referred", "reference", "prefer"], "can + ช่องว่าง + to …", "หลัง can ต้องเป็นกริยาช่อง 1 refer to = หมายถึง", "กล่าวถึง, หมายถึง"),
    ("F", "The writer will ______ the essay with a strong message.", "conclude", ["conclusion", "concluded", "conclusive", "include"], "will + ช่องว่าง + the essay", "หลัง will ต้องเป็นกริยาช่อง 1 con + clude (ปิด) = ปิดท้าย", "สรุป"),
    ("F", "Teenagers ______ too much sugar in soft drinks.", "consume", ["consumer", "consumption", "consumed", "assume"], "Teenagers (พหูพจน์) + ช่องว่าง + too much sugar", "หลังประธานพหูพจน์ปัจจุบันต้องเป็นกริยาช่อง 1 con + sume (เอา, ใช้)", "บริโภค, ใช้"),
    ("F", "People often ______ their feelings through music.", "express", ["expression", "pressure", "impress", "depress"], "People often + ช่องว่าง + their feelings", "ต้องเป็นกริยา ex (ออก) + press (กด) = กดออกมา", "แสดงออก"),
    ("F", "Exam stress can ______ your sleep and your health.", "affect", ["effect", "effective", "affection", "infect"], "can + ช่องว่าง + your sleep", "หลัง can ต้องเป็นกริยา affect (v.) = ส่งผลต่อ", "ส่งผลต่อ"),
    ("F", "Smoking has a bad ______ on health.", "effect", ["affect", "effective", "affection", "defect"], "a bad + ช่องว่าง + on health", "หลัง a bad ต้องเป็นคำนาม effect (n.) = ผล", "ผล"),
    ("F", "There is a ______ difference between the two groups.", "significant", ["signify", "significance", "significantly", "signature"], "a + ช่องว่าง + difference", "อยู่หน้าคำนาม difference ต้องเป็นคุณศัพท์ sign + -ific + -ant", "สำคัญ, มีนัยสำคัญ"),

    ("T", "trap", "ข้อใดอธิบายความต่างระหว่าง **infer** กับ **imply** ได้ถูกต้อง", "infer = ผู้อ่านสรุปเอง · imply = ผู้เขียนบอกเป็นนัย", ["imply = ผู้อ่านสรุปเอง · infer = ผู้เขียนบอกเป็นนัย", "ทั้งสองคำแปลว่า สรุป เหมือนกัน", "infer = ตอบกลับ · imply = กด", "infer = สมัคร · imply = ปฏิเสธ"], "ใครเป็นคนทำ: ผู้อ่านหรือผู้เขียน", "**infer** = ผู้อ่านสรุปเองจากหลักฐาน · **imply** = ผู้เขียนบอกเป็นนัย (พับความหมายไว้ข้างใน)"),
    ("T", "trap", "ข้อใดแปล **affect** และ **effect** ได้ถูกต้อง", "affect (v.) = ส่งผลต่อ · effect (n.) = ผล", ["affect (n.) = ผล · effect (v.) = ส่งผลต่อ", "affect = effect ใช้แทนกันได้", "affect (v.) = สรุป · effect (n.) = การสรุป", "affect (n.) = ความรัก · effect (v.) = ปฏิเสธ"], "ดูตำแหน่งตามบทที่ 1", "**affect** (v.) = ส่งผลต่อ · **effect** (n.) = ผล ข้อสอบชอบสลับให้เลือก"),

    ("T", "context", "\"The passage **implies** that the writer is worried.\" คำที่เน้นแปลว่าอะไร", "บอกเป็นนัย", ["สรุปเอง", "ชอบมากกว่า", "ปฏิเสธ", "ตอบกลับ"], "im + ply (พับ)", "im + ply (พับ) = พับความหมายไว้ข้างใน → **บอกเป็นนัย** (ไม่พูดตรง ๆ)"),
    ("T", "context", "\"Please **refer** to page 10 for more details.\" คำที่เน้นแปลว่าอะไร", "อ้างถึง, กล่าวถึง", ["ชอบมากกว่า", "แตกต่าง", "สรุป", "ทึกทัก"], "re (กลับ) + fer (นำ)", "re (กลับ) + fer (นำ) = นำกลับไปหา → **อ้างถึง / กล่าวถึง**"),
    ("T", "context", "\"I **assume** you have finished the homework.\" คำที่เน้นแปลว่าอะไร", "ทึกทัก, สันนิษฐาน", ["บริโภค", "ตอบกลับ", "แสดงออก", "ปิด"], "as (ไปยัง) + sume (เอา)", "as (ไปยัง) + sume (เอา) = หยิบความเชื่อมาถือไว้ก่อน → **ทึกทัก / สันนิษฐาน**"),
    ("T", "context", "\"Tom **replied** to my message immediately.\" คำที่เน้นแปลว่าอะไร", "ตอบกลับ", ["สมัคร", "บอกเป็นนัย", "คูณ", "ชอบ"], "re (กลับ) + ply (พับ)", "re (กลับ) + ply (พับ) = พับกลับไป → **ตอบกลับ**"),
    ("T", "context", "\"He tried to **apply** for the scholarship.\" คำที่เน้นแปลว่าอะไร", "สมัคร", ["ตอบกลับ", "บอกเป็นนัย", "ส่งผลต่อ", "สรุป"], "ap (ไปยัง) + ply (พับ)", "apply for = ยื่นเรื่อง → **สมัคร** (apply to = นำไปใช้)"),
    ("T", "context", "\"The weather is a major **factor** in the festival's success.\" คำที่เน้นแปลว่าอะไร", "ปัจจัย", ["ผลลัพธ์", "โรงงาน", "ผลกระทบ", "ข้อสรุป"], "fac = ทำ", "fac (ทำ) → สิ่งที่ทำให้เกิดผล → **ปัจจัย** (ไม่ใช่ factory = โรงงาน)"),
]

LESSONS["b12"] = [
    ("F", "Washing your hands helps ______ the spread of germs.", "prevent", ["prevention", "prevented", "preventive", "invent"], "helps + ช่องว่าง + the spread", "หลัง helps ต้องเป็นกริยาช่อง 1 pre (ก่อน) + vent (มา) = มาก่อนเพื่อกัน", "ป้องกัน"),
    ("F", "The school festival is a big ______ in our town.", "event", ["events", "eventual", "invent", "prevent"], "a big + ช่องว่าง (คำนามเอกพจน์)", "หลัง a big ต้องเป็นคำนามเอกพจน์ e (ออก) + vent (มา) = สิ่งที่เกิดขึ้น", "เหตุการณ์, งาน"),
    ("F", "The ______ of this building is very strong.", "structure", ["structural", "structured", "construct", "instruct"], "The + ช่องว่าง + of this building", "หลัง The ต้องเป็นคำนาม struct (สร้าง) + -ure", "โครงสร้าง"),
    ("F", "Workers will ______ a new bridge over the river.", "construct", ["construction", "constructive", "constructed", "instruct"], "will + ช่องว่าง + a new bridge", "หลัง will ต้องเป็นกริยาช่อง 1 con (ร่วม) + struct (สร้าง)", "ก่อสร้าง"),
    ("F", "Please read the ______ carefully before using the machine.", "instructions", ["instruct", "instructor", "instructive", "structures"], "read the + ช่องว่าง + before using the machine", "หลัง the ต้องเป็นคำนาม in + struct + -ion (สิ่งที่บอกวิธีทำ)", "คำสั่ง, คำแนะนำ"),
    ("F", "Our teacher will ______ us about the exam date.", "inform", ["information", "informal", "informed", "transform"], "will + ช่องว่าง + us", "หลัง will ต้องเป็นกริยาช่อง 1 in + form (รูป) = ให้รูปร่างความรู้แก่ผู้ฟัง", "แจ้ง, บอก"),
    ("F", "Caterpillars ______ into butterflies.", "transform", ["transformation", "transforms", "uniform", "inform"], "Caterpillars (พหูพจน์) + ช่องว่าง + into …", "ประธานพหูพจน์ปัจจุบันใช้กริยาช่อง 1 trans (ข้าม) + form (รูป) = เปลี่ยนรูป", "เปลี่ยนรูป, แปลงโฉม"),
    ("F", "The ______ of the speech is to inspire young people.", "purpose", ["propose", "position", "suppose", "postpone"], "The + ช่องว่าง + of the speech + is to …", "หลัง The ต้องเป็นคำนาม pur (ไปข้างหน้า) + pose (วาง) = เป้าที่วางไว้", "จุดประสงค์"),
    ("F", "She will ______ a new plan to reduce waste.", "propose", ["proposal", "proposed", "purpose", "postpone"], "will + ช่องว่าง + a new plan", "หลัง will ต้องเป็นกริยาช่อง 1 pro (ข้างหน้า) + pose (วาง) = วางไว้ให้พิจารณา", "เสนอ"),
    ("F", "My brother's ______ in the company is manager.", "position", ["positive", "positioned", "purpose", "postpone"], "My brother's + ช่องว่าง", "หลังคำแสดงความเป็นเจ้าของต้องเป็นคำนาม pos (วาง) + -ition = ที่ที่ถูกวางไว้", "ตำแหน่ง"),
    ("F", "It is hard to ______ that he made such a big mistake.", "accept", ["acceptable", "acceptance", "accepted", "except"], "hard to + ช่องว่าง + that …", "หลัง to ต้องเป็นกริยาช่อง 1 ac (ไปยัง) + cept (รับ)", "ยอมรับ"),
    ("F", "I did not ______ your message until this morning.", "receive", ["receipt", "reception", "received", "deceive"], "did not + ช่องว่าง", "หลัง did not ต้องเป็นกริยาช่อง 1 re + ceive (รับ)", "ได้รับ"),

    ("T", "trap", "**propose** กับ **postpone** ต่างกันอย่างไร", "propose = วางไปข้างหน้า → เสนอ · postpone = วางไว้ข้างหลัง → เลื่อน", ["propose = วางไว้ข้างหลัง → เลื่อน · postpone = วางไปข้างหน้า → เสนอ", "ทั้งสองคำแปลว่า เสนอ", "ทั้งสองคำแปลว่า เลื่อน", "propose = รับ · postpone = ส่ง"], "pro = ไปข้างหน้า · post = หลัง", "pos / pon = วาง · **pro**pose = วางไปข้างหน้า → เสนอ · **post**pone = วางไว้ข้างหลัง → เลื่อน"),
    ("T", "trap", "**accept** กับ **except** ต่างกันอย่างไร", "accept = รับ · except = เอาออก → ยกเว้น", ["accept = เอาออก · except = รับ", "สองคำนี้ความหมายเหมือนกัน", "accept = สร้าง · except = วาง", "accept = ป้องกัน · except = เสนอ"], "cept = รับ, จับ · ex = ออก", "**ac**cept (ไปยัง + รับ) = ยอมรับ · **ex**cept (ออก + รับ) = รับออก → เอาออก → ยกเว้น"),

    ("T", "context", "\"She was able to **maintain** a healthy weight.\" คำที่เน้นแปลว่าอะไร", "รักษาไว้", ["ได้รับ", "ยอมรับ", "เสนอ", "ป้องกัน"], "main (มือ) + tain (ถือ)", "main (มือ) + tain (ถือ) = ถือไว้ด้วยมือ → **รักษาไว้**"),
    ("T", "context", "\"The report **contains** ten main ideas.\" คำที่เน้นแปลว่าอะไร", "มีอยู่, บรรจุ", ["ได้มา", "รักษา", "สร้าง", "ป้องกัน"], "con (ร่วม) + tain (ถือ)", "con + tain (ถือ) = ถือไว้ด้วยกัน → **บรรจุ / มีอยู่**"),
    ("T", "context", "\"The company plans to **obtain** a license soon.\" คำที่เน้นแปลว่าอะไร", "ได้มา", ["รักษาไว้", "ยอมรับ", "เสนอ", "ป้องกัน"], "ob (เข้าหา) + tain (ถือ)", "ob + tain (ถือ) = เอื้อมไปถือไว้ → **ได้มา**"),
    ("T", "context", "\"The new law is designed to **prevent** accidents.\" คำที่เน้นแปลว่าอะไร", "ป้องกัน", ["เสนอ", "ยอมรับ", "ก่อสร้าง", "เปลี่ยนรูป"], "pre (ก่อน) + vent (มา)", "pre (ก่อน) + vent (มา) = มาก่อนเพื่อกัน → **ป้องกัน**"),
]
