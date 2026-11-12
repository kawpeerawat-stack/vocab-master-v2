# ม.6 บทที่ 13–14 (ถอดคำยาว + ทบทวนรวม)
LESSONS = {}

def D(word, th, ds, parts, why):
    return ("D", word, th, ds, parts, f"{parts} = **{th}** {why}".strip())

LESSONS["b13"] = [
    D("unpredictable", "คาดเดาไม่ได้", ["คาดเดาได้", "ไม่น่าเชื่อ", "การคาดการณ์", "ผู้ทำนาย"], "un (ไม่) + pre (ก่อน) + dict (พูด) + able (ได้)", ""),
    D("internationally", "ในระดับนานาชาติ", ["ระหว่างประเทศ (คุณศัพท์)", "ชาติพันธุ์", "ความเป็นชาติ", "ภายในประเทศ"], "inter (ระหว่าง) + nation + al + ly (อย่าง…)", "ชิ้นสุดท้าย -ly บอกว่าเป็นกริยาวิเศษณ์"),
    D("misunderstanding", "ความเข้าใจผิด", ["ความเข้าใจ", "เข้าใจผิด (กริยา)", "ที่เข้าใจยาก", "ผู้เข้าใจผิด"], "mis (ผิด) + under + stand + ing", "ลงท้ายด้วย -ing เป็นคำนาม"),
    D("irresponsible", "ไม่รับผิดชอบ", ["รับผิดชอบ", "ความรับผิดชอบ", "อย่างรับผิดชอบ", "ตอบสนองเร็ว"], "ir (ไม่) + respons + ible (…ได้ → คุณศัพท์)", ""),
    D("disagreement", "ความไม่เห็นด้วย", ["ไม่เห็นด้วย (กริยา)", "ความเห็นด้วย", "ที่เห็นด้วย", "ผู้ไม่เห็นด้วย"], "dis (ไม่) + agree + ment (การ… → คำนาม)", ""),
    D("recognition", "การยอมรับ, การจำได้", ["ตระหนัก (กริยา)", "ที่จดจำได้", "ผู้ยอมรับ", "การเตือนความจำ"], "re + cogn (รู้) + ition (การ…)", "ลงท้ายด้วย -ition เป็นคำนาม"),
    D("transportation", "การขนส่ง", ["ขนส่ง (กริยา)", "ผู้ขนส่ง", "ที่ขนส่งได้", "การส่งออก"], "trans (ข้าม) + port (ขน) + ation (การ…)", ""),
    D("unemployment", "การว่างงาน", ["การจ้างงาน", "ลูกจ้าง", "นายจ้าง", "ไม่ถูกจ้าง (คุณศัพท์)"], "un (ไม่) + employ (จ้าง) + ment (การ…)", ""),
    D("preparation", "การเตรียมการ", ["เตรียม (กริยา)", "การซ่อมแซม", "ที่เตรียมไว้แล้ว", "ผู้เตรียม"], "pre (ก่อน) + par (เตรียม) + ation (การ…)", ""),
    D("reduction", "การลดลง", ["ลด (กริยา)", "การผลิต", "ที่ลดได้", "การเพิ่มขึ้น"], "re + duct (นำ) + ion (การ…)", ""),
    D("inappropriately", "อย่างไม่เหมาะสม", ["ไม่เหมาะสม (คุณศัพท์)", "อย่างเหมาะสม", "ความไม่เหมาะสม", "ทำให้เหมาะสม"], "in (ไม่) + appropriate + ly (อย่าง…)", ""),
    D("unexpectedly", "อย่างไม่คาดคิด", ["อย่างที่คาดไว้", "ที่ไม่คาดคิด (คุณศัพท์)", "ความไม่คาดคิด", "ผู้คาดหวัง"], "un (ไม่) + expect + ed + ly (อย่าง…)", ""),
    D("environmental", "เกี่ยวกับสิ่งแวดล้อม", ["สิ่งแวดล้อม (คำนาม)", "ผู้รักสิ่งแวดล้อม", "อย่างเป็นมิตรต่อสิ่งแวดล้อม", "ทำให้สกปรก"], "environ + ment + al (เกี่ยวกับ…)", ""),
    D("impossibility", "ความเป็นไปไม่ได้", ["เป็นไปไม่ได้ (คุณศัพท์)", "ความเป็นไปได้", "อย่างเป็นไปไม่ได้", "ผู้ทำให้เป็นไปได้"], "im (ไม่) + poss + ibility (ความ…)", ""),
    D("uncomfortable", "ไม่สบาย, อึดอัด", ["สบาย", "ความสบาย", "ปลอบใจ (กริยา)", "ผู้ปลอบใจ"], "un (ไม่) + com + fort + able", ""),
    D("introduction", "การแนะนำ, บทนำ", ["แนะนำ (กริยา)", "การผลิต", "ที่แนะนำได้", "ผู้แนะนำ"], "intro (เข้าไป) + duct (นำ) + ion (การ…)", ""),
    D("predictable", "คาดเดาได้", ["คาดเดาไม่ได้", "การคาดการณ์", "ผู้ทำนาย", "คาดเดา (กริยา)"], "pre (ก่อน) + dict (พูด) + able (…ได้)", ""),
    D("contributor", "ผู้มีส่วนร่วม, ผู้บริจาค", ["การบริจาค", "ที่ช่วยให้เกิด", "ส่งผลต่อ", "ผู้บริโภค"], "con + tribut (ให้) + or (ผู้ทำ)", ""),
    D("inexpensive", "ราคาไม่แพง", ["ราคาแพงมาก", "ค่าใช้จ่าย", "อย่างแพง", "ใช้จ่าย (กริยา)"], "in (ไม่) + expense + ive", ""),
    D("submission", "การส่ง (งาน)", ["ส่ง (กริยา)", "ภารกิจ", "การอนุญาต", "การโยน"], "sub + miss (ส่ง) + ion (การ…)", ""),
    D("incredible", "เหลือเชื่อ", ["น่าเชื่อถือ", "ความเชื่อ", "อย่างน่าเชื่อ", "ผู้ไม่เชื่อ"], "in (ไม่) + cred (เชื่อ) + ible (…ได้)", ""),
    D("disappearance", "การหายไป", ["ปรากฏ (กริยา)", "การปรากฏตัว", "ที่หายไป (คุณศัพท์)", "ผู้หายตัวไป"], "dis (ไม่) + appear + ance (การ…)", ""),

    ("T", "part", "ข้อใดแยกคำว่า **disagreement** ได้ถูกต้อง", "dis | agree | ment", ["di | sagree | ment", "disag | ree | ment", "dis | agr | eement", "d | isagree | ment"], "หาอุปสรรคหน้า คำเดิม และปัจจัยท้าย", "dis (ไม่) + agree (เห็นด้วย) + ment (การ…) = ความไม่เห็นด้วย ตัวเลือกอื่นตัดผิดตำแหน่ง"),
    ("T", "part", "ชิ้นสุดท้ายของคำว่า **unemployment** บอกว่าเป็นคำชนิดใด", "คำนาม", ["กริยา", "คุณศัพท์", "กริยาวิเศษณ์", "คำบุพบท"], "ปัจจัยซ้อนได้ — ดูชิ้นสุดท้ายสุด", "ชิ้นสุดท้ายคือ **-ment** (การ…) จึงเป็นคำนาม"),
    ("T", "part", "ข้อใดแยกคำว่า **inappropriately** ได้ถูกต้อง", "in | appropriate | ly", ["inap | propri | ately", "i | nappropri | ately", "in | appropriat | ely", "inappro | priate | ly"], "ตัดปัจจัย -ly ก่อน แล้วหาอุปสรรค", "in (ไม่) + appropriate (เหมาะสม) + ly (อย่าง…) = อย่างไม่เหมาะสม"),
    ("T", "part", "ในคำว่า **uncomfortable** ชิ้นใดทำให้ความหมายกลับเป็นตรงข้าม", "un-", ["com-", "-fort", "-able", "-ible"], "อุปสรรคปฏิเสธอยู่ต้นคำ", "**un-** (ไม่) ทำให้ความหมายกลับด้าน: comfortable (สบาย) → uncomfortable (ไม่สบาย)"),
    ("T", "part", "คำว่า **misunderstanding** ลงท้ายด้วย -ing ทำให้เป็นคำชนิดใด", "คำนาม (ความเข้าใจผิด)", ["กริยา (กำลังเข้าใจผิด)", "คุณศัพท์", "กริยาวิเศษณ์", "คำบุพบท"], "a misunderstanding (มี a นำหน้า)", "mis + understand + -ing ในที่นี้เป็น **คำนาม** (a misunderstanding = ความเข้าใจผิด) ดูจากตำแหน่งในประโยค"),
    ("T", "part", "ข้อใดเรียงปัจจัยซ้อนของคำว่า **internationally** ได้ถูกต้อง", "nation → national → international → internationally", ["nation → international → national → internationally", "national → nation → internationally → international", "international → nation → national → internationally", "nation → national → internationally → international"], "ค่อย ๆ เติมทีละชั้น", "nation → national (-al) → international (inter-) → internationally (-ly) ชิ้นสุดท้ายบอกชนิดคำ"),

    ("T", "context", "\"The results were **unexpectedly** good.\" คำที่เน้นแปลว่าอะไร", "อย่างไม่คาดคิด", ["อย่างที่คาดไว้", "ที่ไม่คาดคิด (คุณศัพท์)", "ความไม่คาดคิด", "ผู้คาดหวัง"], "un + expect + ed + ly", "un (ไม่) + expect + -ed + -ly (อย่าง…) = **อย่างไม่คาดคิด** ขยายคุณศัพท์ good"),
    ("T", "context", "\"Her **indifference** surprised the teacher.\" คำที่เน้นแปลว่าอะไร", "ความเฉยเมย", ["ความแตกต่าง", "ความมั่นใจ", "ความขัดแย้ง", "ความรับผิดชอบ"], "in (ไม่) + dif + fer + ence", "in (ไม่) + differ + ence = ความไม่ใส่ใจ → **ความเฉยเมย** ไม่ใช่ความแตกต่าง (ถ้าลืม in- จะแปลกลับด้าน)"),
]

LESSONS["b14"] = [
    ("F", "Many students feel ______ after practicing a lot.", "confident", ["confidence", "confidently", "confide", "confidential"], "feel + ช่องว่าง", "feel + คุณศัพท์ → confident", "มั่นใจ"),
    ("F", "The government will ______ a new law to protect rivers.", "introduce", ["introduction", "introduced", "introductory", "reduce"], "will + ช่องว่าง + a new law", "หลัง will ต้องเป็นกริยาช่อง 1 intro + duce (บทที่ 10)", "เปิดตัว, แนะนำ"),
    ("F", "Exercise has a positive ______ on our mood.", "effect", ["affect", "effective", "effectively", "affection"], "a positive + ช่องว่าง + on …", "หลัง a positive ต้องเป็นคำนาม effect (n.) = ผล (บทที่ 11)", "ผล"),
    ("F", "The speaker explained the idea ______.", "clearly", ["clear", "clarity", "clarify", "clearer"], "ขยายกริยา explained", "ขยายกริยาต้องเป็นกริยาวิเศษณ์ clear + -ly (บทที่ 1)", "อย่างชัดเจน"),
    ("F", "The students were ______ when they heard the exam results.", "surprised", ["surprise", "surprising", "surprisingly", "surprises"], "were + ช่องว่าง (นักเรียนเป็นผู้รู้สึก)", "คนเป็นผู้รู้สึก → -ed (บทที่ 4)", "ประหลาดใจ"),
    ("F", "The tour guide gave us a very ______ talk about the old temple.", "informative", ["inform", "information", "informed", "informally"], "a very + ช่องว่าง + talk", "อยู่หน้าคำนาม talk ต้องเป็นคุณศัพท์ inform + -ative (บทที่ 1)", "ให้ข้อมูล"),
    ("F", "It is ______ to bring a calculator because the test has no math.", "unnecessary", ["necessary", "necessarily", "necessity", "unnecessarily"], "has no math → จำเป็นหรือไม่จำเป็น", "หลัง It is ต้องเป็นคุณศัพท์ และความหมายลบ → un- + necessary (บทที่ 5)", "ไม่จำเป็น"),
    ("F", "The workers asked the boss to ______ their salaries.", "increase", ["decrease", "increased", "increasing", "decline"], "ขอให้เจ้านายทำอะไรกับเงินเดือน", "asked … to + กริยาช่อง 1 และพนักงานต้องการเพิ่ม → in + crease (บทที่ 7)", "เพิ่มขึ้น"),
    ("F", "Smartphones can be very ______ for studying.", "useful", ["use", "usefully", "usefulness", "used"], "can be very + ช่องว่าง", "หลัง very ต้องเป็นคุณศัพท์ use + -ful (บทที่ 1)", "มีประโยชน์"),
    ("F", "Only one ______ will get the scholarship.", "applicant", ["apply", "applied", "application", "applicants"], "Only one + ช่องว่าง", "หลัง Only one ต้องเป็นคำนามเอกพจน์ที่เป็นคน apply → applicant (บทที่ 3)", "ผู้สมัคร"),
    ("F", "The ______ for the exam starts two months before the test date.", "preparation", ["prepare", "prepared", "preparing", "prepares"], "The + ช่องว่าง + for the exam", "หลัง The ต้องเป็นคำนาม prepare + -ation (บทที่ 6)", "การเตรียมการ"),
    ("F", "Please ______ the form to the office by Monday.", "submit", ["submission", "submitted", "permit", "commit"], "Please + ช่องว่าง + the form", "Please + กริยาช่อง 1 sub + mit (ส่ง) (บทที่ 10)", "ส่ง (งาน)"),
    ("F", "The two scientists ______ about the cause of the disease.", "disagree", ["agree", "agreement", "disagreement", "agreeable"], "ประธาน + ช่องว่าง + about …", "ต้องเป็นกริยาช่อง 1 และความหมายลบ dis- + agree (บทที่ 5)", "ไม่เห็นด้วย"),
    ("F", "The movie was so ______ that everyone left early.", "disappointing", ["disappoint", "disappointed", "disappointment", "disappointingly"], "หนัง (สิ่งของ) ทำให้คนรู้สึกอย่างไร", "สิ่งที่ทำให้คนรู้สึก → -ing (บทที่ 4)", "น่าผิดหวัง"),
    ("F", "Please ______ the picture in your own words.", "describe", ["predict", "indicate", "expect", "respect"], "Please + ช่องว่าง + the picture in your own words", "บรรยายภาพด้วยคำพูดตัวเอง → de (ลง) + scribe (เขียน) (บทที่ 9)", "บรรยาย"),
    ("F", "Our class will ______ with the school next door to hold a sports day.", "cooperate", ["compete", "communicate", "contribute", "conclude"], "will + ช่องว่าง + with the school … to hold", "ทำงานร่วมกันกับอีกโรงเรียน → co (ร่วม) + operate (บทที่ 8)", "ร่วมมือ"),
    ("F", "Vaccines ______ people from serious diseases.", "protect", ["project", "promote", "reflect", "reject"], "Vaccines + ช่องว่าง + people from diseases", "ต้องเป็นกริยาที่ตามด้วย from → pro + tect (คลุม) (บทที่ 7)", "ปกป้อง"),
    ("F", "A translator can ______ English into Thai.", "translate", ["transfer", "transform", "transport", "transmit"], "can + ช่องว่าง + English into Thai", "แปลภาษา → trans (ข้าม) + late (บทที่ 8)", "แปล"),
    ("F", "The detective collected ______ from the crime scene.", "evidence", ["evident", "evidently", "event", "provide"], "collected + ช่องว่าง (เป็นกรรม)", "เป็นกรรมของ collected ต้องเป็นคำนาม e + vid + ence (บทที่ 9)", "หลักฐาน"),
    ("F", "The singer waved to the ______ at the end of the show.", "audience", ["audio", "auditorium", "audition", "advocate"], "waved to the + ช่องว่าง", "หลัง the ต้องเป็นคำนามที่เป็นกลุ่มคน aud (ฟัง) + -ience (บทที่ 9)", "ผู้ชม, ผู้ฟัง"),
    ("F", "The two sisters look alike, but their personalities ______ greatly.", "differ", ["different", "difference", "differently", "defer"], "their personalities + ช่องว่าง + greatly", "หลังประธานพหูพจน์ต้องเป็นกริยา dif + fer (บทที่ 11)", "แตกต่าง"),
    ("F", "She was ______ to a higher position after two years.", "promoted", ["promote", "promotion", "promoting", "protected"], "was + ช่องว่าง + to a higher position", "was + กริยาช่อง 3 (ถูกกระทำ) pro + mote (บทที่ 7)", "เลื่อนตำแหน่ง"),

    ("T", "review", "\"**Participants** in the study were asked to keep a diary.\" คำว่า participants ใกล้เคียงกับข้อใด", "people who take part", ["people who pay", "people who write books", "people who teach", "people who judge"], "participate + -ant", "participate (เข้าร่วม) + -ant (ผู้ทำ) = ผู้เข้าร่วม (บทที่ 3)"),
    ("T", "review", "\"The company decided to **postpone** the meeting until next week.\" คำว่า postpone ใกล้เคียงกับข้อใด", "delay", ["cancel", "start", "record", "repeat"], "post (หลัง) + pone (วาง)", "post (หลัง) + pone (วาง) = วางไว้ข้างหลัง → เลื่อน = delay (บทที่ 12)"),
    ("T", "review", "\"She tried to **overcome** her fear of water.\" คำว่า overcome ใกล้เคียงกับข้อใด", "defeat", ["increase", "avoid", "describe", "remember"], "over (ข้าม) + come", "over (ข้าม) + come = ก้าวข้ามไปได้ → เอาชนะ = defeat (บทที่ 6)"),
    ("T", "review", "\"The new policy will **reduce** plastic waste.\" คำว่า reduce ใกล้เคียงกับข้อใด", "make less", ["make more", "make again", "make clear", "make early"], "re + duce (นำ)", "reduce = ลด = make less (บทที่ 10)"),
    ("T", "review", "\"The manager **rejected** the plan because it cost too much.\" คำว่า rejected ใกล้เคียงกับข้อใด", "refused", ["approved", "published", "delayed", "recorded"], "re (กลับ) + ject (โยน)", "re + ject (โยน) = โยนกลับ → ปฏิเสธ = refused (บทที่ 10)"),
    ("T", "review", "\"Their **conflict** lasted for several years.\" คำว่า conflict ใกล้เคียงกับข้อใด", "serious disagreement", ["strong friendship", "long journey", "big celebration", "full agreement"], "con + flict (ตี)", "con + flict (ตี) = ตีกัน → ความขัดแย้ง = serious disagreement (บทที่ 8)"),
    ("T", "review", "\"The teacher asked us to **identify** the main idea.\" คำว่า identify ใกล้เคียงกับข้อใด", "find and name", ["change", "ignore", "copy", "memorize"], "ident(ity) + -ify", "identity + -ify = ทำให้รู้ว่าเป็นอะไร → ระบุ = find and name (บทที่ 2)"),
    ("T", "review", "\"It is **unlikely** that it will rain today.\" คำว่า unlikely ใกล้เคียงกับข้อใด", "not probable", ["very probable", "dangerous", "already happened", "unfair"], "un (ไม่) + likely", "un (ไม่) + likely (น่าจะ) = ไม่น่าจะเกิด = not probable (บทที่ 5)"),
]
