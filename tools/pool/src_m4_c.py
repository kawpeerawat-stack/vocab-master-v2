# ม.4 คาบที่ 10–14 (อุปสรรคทิศทาง/จำนวน/ความสัมพันธ์ + ราก + สรุป)
LESSONS = {}

LESSONS["m10"] = [
    ("F", "Thailand is famous for ______ rice to many countries.", "exporting", ["importing", "including", "expanding", "returning"], "ex- = ออก", "ex- (ออก) + port (ขนส่ง) + -ing = ส่งออก", "ส่งออก", "choose"),
    ("F", "The company wants to ______ its business to Laos.", "expand", ["reflect", "include", "export", "produce"], "ต้องการทำให้ธุรกิจใหญ่ขึ้น", "ex- (ออก) + pand (กาง) = ขยายออก", "ขยาย", "choose"),
    ("F", "Thailand ______ many cars from Japan.", "imports", ["exports", "includes", "returns", "reflects"], "im- = เข้า", "im- (เข้า) + port = นำเข้า (ประธานเอกพจน์ + s)", "นำเข้า", "choose"),
    ("F", "I am making good ______ in my English class.", "progress", ["income", "uniform", "export", "import"], "making good + ช่องว่าง", "pro- (ไปข้างหน้า) + gress (ก้าว) = ความก้าวหน้า", "ความก้าวหน้า", "choose"),
    ("F", "She will ______ from her trip on Sunday.", "return", ["export", "include", "reflect", "express"], "re- = กลับ", "re- (กลับ) + turn (หมุน) = กลับมา", "กลับมา", "choose"),
    ("F", "Students must wear a clean ______ to school.", "uniform", ["progress", "income", "import", "return"], "uni- = หนึ่ง", "uni- (หนึ่ง) + form (รูปแบบ) = เครื่องแบบ (แบบเดียวกัน)", "เครื่องแบบ", "choose"),
    ("F", "The mirror can ______ light.", "reflect", ["import", "include", "express", "progress"], "re- = กลับ", "re- (กลับ) + flect (งอ) = สะท้อนกลับ", "สะท้อน", "choose"),
    ("F", "My father's monthly ______ is not high, so we save money.", "income", ["uniform", "import", "reflect", "include"], "in- = เข้า", "in (เข้า) + come (มา) = เงินที่เข้ามา = รายได้", "รายได้", "choose"),
    ("F", "Please ______ the environment by using less plastic.", "protect", ["protection", "protected", "protective", "protector"], "Please + ช่องว่าง + the environment", "Please + กริยาช่อง 1 pro- + tect", "ปกป้อง", "form"),
    ("F", "This factory can ______ 500 cars a month.", "produce", ["product", "production", "producer", "producing"], "can + ช่องว่าง", "หลัง can ต้องเป็นกริยาช่อง 1 pro- + duce", "ผลิต", "form"),
    ("F", "My cousin is ______; she speaks Thai and English.", "bilingual", ["language", "linguistic", "bilingualism", "bilinguals"], "is + ช่องว่าง", "หลัง is ต้องเป็นคุณศัพท์ bi- (สอง) + lingual (ภาษา)", "พูดได้สองภาษา", "form"),
    ("F", "Every fingerprint is ______; no two people have the same one.", "unique", ["uniquely", "uniqueness", "uniform", "unite"], "no two people have the same one", "uni- (หนึ่ง) + que → unique = มีหนึ่งเดียวในโลก", "ไม่เหมือนใคร", "form"),

    ("T", "trap", "**in-** ในคำว่า **income** ต่างจาก **in-** ในคำว่า **incorrect** อย่างไร", "income: in- = เข้า · incorrect: in- = ไม่", ["ทั้งสองคำ in- = ไม่", "ทั้งสองคำ in- = เข้า", "income: in- = ไม่ · incorrect: in- = เข้า", "ทั้งสองคำ in- = ก่อน"], "ดูความหมายของทั้งสองคำ", "income = เงินที่เข้ามา (in = เข้า) · incorrect = ไม่ถูกต้อง (in = ไม่)"),
    ("T", "trap", "ข้อใดเป็นคู่คำที่มีความหมายตรงข้ามกัน เพราะรหัสหน้าคำต่างกัน", "export – import", ["express – expand", "produce – protect", "include – income", "reflect – return"], "ex- = ออก · im- = เข้า", "export (ส่งออก) ตรงข้ามกับ import (นำเข้า) เพราะ ex- = ออก ส่วน im- = เข้า"),

    ("T", "context", "\"She **expressed** her feelings in a letter.\" คำที่เน้นแปลว่าอะไร", "แสดงออก", ["ส่งออก", "นำเข้า", "ขยาย", "สะท้อน"], "ex- = ออก", "ex- (ออก) + press (กด) = กดออกมา = **แสดงออก**"),
    ("T", "context", "\"The tour fee **includes** lunch and a hotel room.\" คำที่เน้นแปลว่าอะไร", "รวมอยู่ด้วย", ["ส่งออก", "ผลิต", "ปกป้อง", "ย้อนกลับ"], "in- = เข้า", "in- (เข้า) + clude (ปิด) = ปิดไว้ข้างใน = **รวมอยู่ด้วย**"),
]

LESSONS["m11"] = [
    ("F", "Please don't ______ me while I am speaking.", "interrupt", ["transfer", "combine", "transport", "translate"], "inter- = ระหว่าง", "inter- (ระหว่าง) + rupt (ขาด) = ขัดจังหวะ", "ขัดจังหวะ", "choose"),
    ("F", "The reporter will ______ the famous singer tomorrow.", "interview", ["translate", "transport", "connect", "transform"], "inter- = ระหว่าง", "inter- (ระหว่าง) + view (ดู) = สัมภาษณ์ (พบหน้ากัน)", "สัมภาษณ์", "choose"),
    ("F", "Can you ______ this sentence from Thai into English?", "translate", ["interview", "interrupt", "connect", "contact"], "from Thai into English", "trans- (ข้าม) + late (นำ) = แปลข้ามภาษา", "แปล", "choose"),
    ("F", "This movie has English ______, so I can read the words.", "subtitles", ["supermarkets", "transport", "superstars", "interactions"], "sub- = ใต้", "sub- (ใต้) + title = ข้อความใต้ภาพ = คำบรรยายใต้ภาพ", "คำบรรยายใต้ภาพ", "choose"),
    ("F", "I buy fruit and milk at the ______.", "supermarket", ["subtitle", "superstar", "transport", "interview"], "super- = เหนือ / ใหญ่", "super- (ใหญ่ / เหนือ) + market = ตลาดขนาดใหญ่", "ซูเปอร์มาร์เก็ต", "choose"),
    ("F", "Please ______ the phone to the charger.", "connect", ["interrupt", "translate", "combine", "interview"], "con- = ด้วยกัน", "con- (ด้วยกัน) + nect (ผูก) = เชื่อมต่อ", "เชื่อมต่อ", "choose"),
    ("F", "Many tourists use public ______ in Bangkok, such as buses and trains.", "transport", ["translate", "transfer", "subtitle", "interview"], "trans- = ข้าม", "trans- (ข้าม) + port (ขนส่ง) = การขนส่ง", "การขนส่ง", "choose"),
    ("F", "Mix the flour and sugar. Then ______ them with eggs.", "combine", ["interrupt", "translate", "contact", "transport"], "com- = ด้วยกัน", "com- (ด้วยกัน) + bine (สอง) = รวมเข้าด้วยกัน", "ผสม, รวม", "choose"),
    ("F", "The company will ______ the old bus into a mobile library.", "transform", ["transformer", "transformation", "transformed", "transforming"], "will + ช่องว่าง", "หลัง will ต้องเป็นกริยาช่อง 1 trans- (ข้าม) + form (รูปแบบ)", "เปลี่ยนรูป", "form"),
    ("F", "The Olympic Games are an ______ event.", "international", ["nation", "nationally", "nationality", "internationally"], "an + ช่องว่าง + event", "อยู่หน้าคำนาม event ต้องเป็นคุณศัพท์ inter- (ระหว่าง) + national", "ระหว่างประเทศ", "form"),
    ("F", "There was good ______ between the teacher and the students.", "interaction", ["interact", "interacted", "interactive", "interacting"], "good + ช่องว่าง + between", "หลัง good ต้องเป็นคำนาม inter- + action", "การโต้ตอบ", "form"),
    ("F", "He is shy and very ______; he never talks to others.", "antisocial", ["social", "socially", "society", "socialize"], "never talks to others", "หลัง is very ต้องเป็นคุณศัพท์ anti- (ต่อต้าน) + social", "ไม่ชอบสังคม", "form"),
]

LESSONS["m12"] = [
    ("F", "I ______ to get a good score because I studied hard.", "expect", ["respect", "suspect", "predict", "provide"], "I + ช่องว่าง + to V", "expect + to V = คาดหวังว่าจะ… ex- (ออก) + spect (ดู)", "คาดหวัง", "choose"),
    ("F", "Scientists ______ that it will rain heavily tomorrow.", "predict", ["respect", "describe", "provide", "audition"], "ทำนายสิ่งที่จะเกิดขึ้น", "pre- (ก่อน) + dict (พูด) = พูดล่วงหน้า = ทำนาย", "ทำนาย", "choose"),
    ("F", "If you don't know a word, look it up in a ______.", "dictionary", ["audience", "vision", "evidence", "aspect"], "look it up in a + ช่องว่าง", "dict (พูด / คำ) → dictionary = พจนานุกรม", "พจนานุกรม", "choose"),
    ("F", "The hotel will ______ breakfast for all guests.", "provide", ["respect", "describe", "suspect", "predict"], "will + ช่องว่าง + breakfast", "pro- (ล่วงหน้า) + vide (เห็น) = จัดเตรียมไว้ให้", "จัดหาให้", "choose"),
    ("F", "Please ______ the picture in your own words.", "describe", ["description", "describing", "described", "describes"], "Please + ช่องว่าง", "Please + กริยาช่อง 1 de- + scribe (เขียน)", "บรรยาย", "form"),
    ("F", "Thousands of ______ cheered loudly when the team scored.", "spectators", ["spectator", "spectate", "spectacular", "spectacle"], "Thousands of + ช่องว่าง + cheered", "หลัง Thousands of ต้องเป็นคำนามพหูพจน์ spect (ดู) + -ator", "ผู้ชม (กีฬา)", "form"),
    ("F", "The police found no ______ that he stole the bike.", "evidence", ["evident", "evidently", "evidenced", "evidencing"], "found no + ช่องว่าง", "หลัง no ต้องเป็นคำนาม e- + vid (เห็น) + -ence = สิ่งที่มองเห็นชัด = หลักฐาน", "หลักฐาน", "form"),
    ("F", "She wears glasses because her ______ is poor.", "vision", ["visual", "visually", "visible", "visit"], "her + ช่องว่าง + is poor", "หลัง her ต้องเป็นคำนาม vis (ดู) + -ion", "สายตา", "form"),

    ("T", "context", "\"The **audience** listened carefully to the speech.\" คำที่เน้นแปลว่าอะไร", "ผู้ฟัง, ผู้ชม", ["ผู้พูด", "ผู้กำกับ", "ผู้เขียน", "ผู้ตัดสิน"], "aud = ได้ยิน", "aud (ได้ยิน) + -ience → ผู้ฟัง / ผู้ชม"),
    ("T", "context", "\"The police **suspect** that he is lying.\" คำที่เน้นแปลว่าอะไร", "สงสัย", ["เคารพ", "คาดหวัง", "ทำนาย", "อธิบาย"], "sus- = ใต้ · spect = ดู", "sus- (ใต้) + spect (ดู) = มองด้วยความไม่ไว้ใจ = **สงสัย**"),
    ("T", "context", "\"Her **description** of the thief was very clear.\" คำที่เน้นแปลว่าอะไร", "คำบรรยาย", ["คำพยากรณ์", "หลักฐาน", "คำแปล", "บทสัมภาษณ์"], "de- + script (เขียน)", "de- + script (เขียน) + -ion = การเขียน / พรรณนา = **คำบรรยาย**"),
    ("T", "context", "\"She has an **audition** for the school play tomorrow.\" คำที่เน้นแปลว่าอะไร", "การทดสอบการแสดงเพื่อคัดตัว", ["การแสดงสด", "การซ้อมใหญ่", "การประกวดแต่งกาย", "การขายตั๋ว"], "aud = ได้ยิน", "aud (ได้ยิน) + -ition = ให้ผู้อื่นได้ยิน / ได้เห็นฝีมือเพื่อคัดตัว"),
]

LESSONS["m13"] = [
    ("F", "My parents always ______ me when I make decisions.", "support", ["reject", "remove", "distract", "project"], "sup- = ใต้ · port = แบก", "sup- (ใต้) + port (แบก) = ค้ำจุน = สนับสนุน", "สนับสนุน", "choose"),
    ("F", "The new zoo will ______ many tourists.", "attract", ["reject", "distract", "report", "object"], "tract = ดึง", "at- (ไปทาง) + tract (ดึง) = ดึงดูด", "ดึงดูด", "choose"),
    ("F", "The editor decided to ______ the story because it was too short.", "reject", ["attract", "support", "project", "motivate"], "ject = โยน", "re- (กลับ) + ject (โยน) = โยนกลับ = ปฏิเสธ", "ปฏิเสธ", "choose"),
    ("F", "Please ______ your shoes before you enter the temple.", "remove", ["reject", "project", "report", "distract"], "mov = เคลื่อน", "re- (ออก / กลับ) + move = เอาออก", "ถอดออก, เอาออก", "choose"),
    ("F", "You need a ______ to travel to another country.", "passport", ["airport", "projector", "movement", "emotion"], "port = ขนส่ง / ท่า", "pass (ผ่าน) + port = เอกสารผ่านท่า = หนังสือเดินทาง", "หนังสือเดินทาง", "choose"),
    ("F", "Our plane will leave from the ______ at 8 a.m.", "airport", ["passport", "projector", "attraction", "emotion"], "port = ท่า", "air (อากาศ) + port (ท่า) = ท่าอากาศยาน", "สนามบิน", "choose"),
    ("F", "The teacher uses a ______ to show slides on the wall.", "projector", ["passport", "airport", "attraction", "movement"], "ject = โยน", "pro- (ไปข้างหน้า) + ject (โยน) + -or = เครื่องฉาย", "เครื่องฉายภาพ", "choose"),
    ("F", "The loud music will ______ the students from studying.", "distract", ["attract", "support", "motivate", "report"], "dis- = แยกออก · tract = ดึง", "dis- (แยกออก) + tract (ดึง) = ดึงความสนใจออกไป", "ทำให้เสียสมาธิ", "choose"),
    ("F", "She cried with strong ______ when she heard the news.", "emotion", ["emotional", "emotionally", "emotive", "emotionless"], "with strong + ช่องว่าง", "หลัง strong ต้องเป็นคำนาม e- + mot (เคลื่อน) + -ion", "อารมณ์, ความรู้สึก", "form"),
    ("F", "There was a lot of ______ in the crowd as the parade started.", "movement", ["move", "moved", "moving", "movable"], "a lot of + ช่องว่าง", "หลัง a lot of ต้องเป็นคำนามนับไม่ได้ move + -ment", "การเคลื่อนไหว", "form"),
    ("F", "The main ______ of our city is the old temple.", "attraction", ["attract", "attracted", "attractive", "attractively"], "The main + ช่องว่าง + of …", "หลัง main ต้องเป็นคำนาม attract + -ion", "สิ่งดึงดูดใจ", "form"),
    ("F", "Her teacher's praise will ______ her to study harder.", "motivate", ["motivation", "motivated", "motivating", "motivational"], "will + ช่องว่าง + her", "หลัง will ต้องเป็นกริยาช่อง 1 mot (เคลื่อน) + -ate", "กระตุ้น, สร้างแรงจูงใจ", "form"),

    ("T", "context", "\"The new movie really **attracted** a large audience.\" คำที่เน้นแปลว่าอะไร", "ดึงดูด", ["ปฏิเสธ", "สนับสนุน", "เคลื่อนย้ายออก", "รายงาน"], "tract = ดึง", "at- + tract (ดึง) = **ดึงดูด**"),
    ("T", "context", "\"The boy tried to **reject** the offer of a free ticket.\" คำที่เน้นแปลว่าอะไร", "ปฏิเสธ", ["ยอมรับ", "ส่งออก", "ฉายภาพ", "สนับสนุน"], "ject = โยน", "re- (กลับ) + ject (โยน) = โยนกลับ = **ปฏิเสธ**"),
]

LESSONS["m14"] = [
    ("T", "part", "คำว่า **unhappiness** แยกเป็นชิ้นส่วนได้อย่างไร", "un- + happy + -ness", ["un- + hap + -piness", "unhap- + py + -ness", "u- + nhappi + -ness", "un- + happi + -ly"], "ถอดจากนอกเข้าใน", "un- (ไม่) + happy (มีความสุข) + -ness (ความ…) = ความไม่มีความสุข (happy → happi เมื่อเติม -ness)"),
    ("T", "part", "คำว่า **carelessly** แยกเป็นชิ้นส่วนได้อย่างไร", "care + -less + -ly", ["car + -eless + -ly", "care + -lessly", "carel + -ess + -ly", "care + -less + -ness"], "ถอดจากท้ายคำเข้ามา", "care (ความระมัดระวัง) + -less (ไม่มี) + -ly (อย่าง…) = อย่างไม่ระมัดระวัง"),
    ("T", "part", "รหัสท้ายของ **disagreement** คืออะไร และทำให้เป็นคำชนิดใด", "-ment · คำนาม", ["-ment · กริยา", "-ment · คุณศัพท์", "-ee · คำนาม", "dis- · คำนาม"], "ดูท้ายคำ", "-ment ทำให้เป็นคำนาม: dis- + agree + -ment = ความไม่เห็นด้วย"),
    ("T", "part", "อุปสรรคตัวหน้าสุดของ **misunderstanding** คืออะไร และแปลว่าอะไร", "mis- · ผิด / พลาด", ["re- · อีกครั้ง", "un- · ไม่", "dis- · ตรงข้าม", "pre- · ก่อน"], "ดูหน้าคำ", "mis- = ผิด / พลาด: mis- + understand + -ing = การเข้าใจผิด"),

    ("D", "unhappiness", "ความไม่มีความสุข", ["ความสุขมาก", "อย่างไม่มีความสุข", "ผู้ไม่มีความสุข", "ทำให้มีความสุข"], "un- + happy + -ness", "un- (ไม่) + happy (สุข) + -ness (ความ…) = **ความไม่มีความสุข**"),
    ("D", "reusable", "ใช้ซ้ำได้", ["ใช้ไม่ได้", "ไม่เคยใช้", "ผู้ใช้ซ้ำ", "การใช้ผิด"], "re- + use + -able", "re- (อีกครั้ง) + use (ใช้) + -able (…ได้) = **ใช้ซ้ำได้**"),
    ("D", "helpfulness", "ความช่วยเหลือ, ความเป็นประโยชน์", ["ไร้ประโยชน์", "อย่างเป็นประโยชน์", "ผู้ช่วยเหลือ", "ช่วยเหลืออีกครั้ง"], "help + -ful + -ness", "help (ช่วย) + -ful (เต็มไปด้วย) + -ness (ความ…) = **ความเป็นประโยชน์**"),
    ("D", "dishonest", "ไม่ซื่อสัตย์", ["ซื่อสัตย์มาก", "ความซื่อสัตย์", "อย่างซื่อสัตย์", "ซื่อสัตย์อีกครั้ง"], "dis- + honest", "dis- (ไม่) + honest (ซื่อสัตย์) = **ไม่ซื่อสัตย์**"),
    ("D", "predictable", "คาดการณ์ได้, ทายได้", ["ทายไม่ได้", "ผู้ทำนาย", "การทำนายผิด", "ก่อนทำนาย"], "pre- + dict + -able", "pre- (ก่อน) + dict (พูด) + -able (…ได้) = พูดล่วงหน้าได้ = **คาดการณ์ได้**"),
    ("D", "rebuild", "สร้างใหม่", ["สร้างผิด", "สร้างก่อน", "ไม่สร้าง", "สร้างมากเกินไป"], "re- + build", "re- (อีกครั้ง) + build (สร้าง) = **สร้างใหม่**"),
    ("D", "geography", "ภูมิศาสตร์", ["ชีวประวัติ", "ลายเซ็น", "โทรทัศน์", "ชีววิทยา"], "geo + graph + y", "geo (โลก) + graph (เขียน / ภาพ) + y = การบรรยายเกี่ยวกับโลก = **ภูมิศาสตร์**"),
    ("D", "geology", "ธรณีวิทยา, วิชาที่ศึกษาโลก", ["ชีวประวัติ", "ชีววิทยา", "ลายเซ็น", "ภาพจากที่ไกล"], "geo + logy", "geo (โลก) + logy (วิชา) = **ธรณีวิทยา**"),
    ("D", "biography", "ชีวประวัติ", ["ชีววิทยา", "ลายเซ็น", "ภูมิศาสตร์", "ภาพจากที่ไกล"], "bio + graph + y", "bio (ชีวิต) + graph (เขียน) + y = เรื่องราวชีวิตที่เขียนไว้ = **ชีวประวัติ**"),
    ("D", "autobiography", "อัตชีวประวัติ (เรื่องชีวิตที่เขียนเอง)", ["ชีวประวัติที่คนอื่นเขียน", "ลายเซ็นตัวเอง", "วิชาว่าด้วยชีวิต", "ภาพถ่ายตัวเอง"], "auto + bio + graph + y", "auto (ตัวเอง) + bio (ชีวิต) + graph (เขียน) = เขียนชีวิตตัวเอง = **อัตชีวประวัติ**"),
    ("D", "television", "โทรทัศน์ (ภาพจากที่ไกล)", ["ลายเซ็น", "ชีวประวัติ", "ภูมิศาสตร์", "ชีววิทยา"], "tele + vision", "tele (ไกล) + vision (การมองเห็น / ภาพ) = ภาพจากที่ไกล = **โทรทัศน์**"),
    ("D", "biologist", "นักชีววิทยา", ["นักภูมิศาสตร์", "นักเขียนชีวประวัติ", "นักธรณีวิทยา", "นักแสดง"], "bio + logy + ist", "bio (ชีวิต) + logy (วิชา) + -ist (ผู้…) = **นักชีววิทยา**"),
    ("D", "impatiently", "อย่างใจร้อน, อย่างไม่อดทน", ["อย่างอดทน", "ความไม่อดทน", "ผู้ไม่อดทน", "ไม่อดทนอีกครั้ง"], "im- + patient + -ly", "im- (ไม่) + patient (อดทน) + -ly (อย่าง…) = **อย่างไม่อดทน**"),
    ("D", "carelessness", "ความไม่ระมัดระวัง, ความสะเพร่า", ["อย่างระมัดระวัง", "ผู้ระมัดระวัง", "ระมัดระวังมาก", "ระมัดระวังอีกครั้ง"], "care + -less + -ness", "care (ระมัดระวัง) + -less (ไม่มี) + -ness (ความ…) = **ความไม่ระมัดระวัง**"),

    ("F", "We saw a clear ______ in the town's roads after the project.", "improvement", ["improve", "improved", "improving", "improves"], "a clear + ช่องว่าง", "หลัง a clear ต้องเป็นคำนาม improve + -ment", "ความดีขึ้น", "form"),
    ("F", "Thank you. You were very ______ when I had a problem.", "helpful", ["help", "helpfully", "helper", "helpfulness"], "were very + ช่องว่าง", "หลัง were very ต้องเป็นคุณศัพท์ help + -ful", "เป็นประโยชน์, ช่วยเหลือดี", "form"),
    ("F", "She finished her homework ______ and went out to play.", "quickly", ["quick", "quicker", "quickness", "quicken"], "finished her homework + ช่องว่าง", "ขยายกริยา finished ต้องเป็นกริยาวิเศษณ์ quick + -ly", "อย่างรวดเร็ว", "form"),
    ("F", "The story was so ______ that I read it twice.", "interesting", ["interest", "interested", "interestingly", "interests"], "was so + ช่องว่าง + that …", "สิ่งที่ทำให้คนรู้สึกสนใจ → -ing", "น่าสนใจ", "form"),
    ("F", "My aunt is a ______ for a famous newspaper.", "writer", ["write", "written", "writing", "writes"], "a + ช่องว่าง + for a newspaper", "หลัง a ต้องเป็นคำนามที่เป็นคน write + -er", "นักเขียน", "form"),
    ("F", "It is ______ to swim in the river after heavy rain.", "dangerous", ["danger", "dangerously", "endanger", "dangers"], "It is + ช่องว่าง + to swim", "หลัง It is ต้องเป็นคุณศัพท์ danger + -ous", "อันตราย", "form"),
    ("F", "Please ______ your plastic bottles after use.", "recycle", ["recycled", "recycling", "recycles", "recycler"], "Please + ช่องว่าง", "Please + กริยาช่อง 1 re- + cycle", "นำกลับมาใช้ใหม่", "form"),
    ("F", "A pink elephant is an ______ animal.", "unusual", ["usual", "usually", "unusually", "usualness"], "an + ช่องว่าง + animal", "อยู่หน้าคำนาม animal ต้องเป็นคุณศัพท์ความหมายลบ un- + usual", "ผิดปกติ", "form"),

    ("F", "Her job is to ______ English news into Thai.", "translate", ["transport", "interview", "connect", "protect"], "English news into Thai", "trans- (ข้าม) + late (นำ) = แปลข้ามภาษา", "แปล", "choose"),
    ("F", "Let's ______ the lessons together before the final test.", "review", ["reflect", "reject", "remove", "export"], "re- + view", "re- (อีกครั้ง) + view (ดู) = ดูอีกครั้ง = ทบทวน", "ทบทวน", "choose"),
    ("F", "The team was very ______ about the final match, so they could not sleep.", "nervous", ["unusual", "impossible", "irregular", "dishonest"], "could not sleep", "nerve + -ous = คุณศัพท์ ประหม่า, กังวล", "ประหม่า, กังวล", "choose"),
    ("F", "The ticket ______ lunch and a drink.", "includes", ["reflects", "expands", "returns", "protects"], "in- + clude", "in- (เข้า) + clude (ปิด) = รวมอยู่ด้วย", "รวมอยู่ด้วย", "choose"),
]
