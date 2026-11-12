# ม.6 บทที่ 1–4 (คลังโจทย์ใหม่ 30 ข้อ/บท: part และ decode เติมอัตโนมัติ)
POS_N = "คำนาม"
LESSONS = {}

LESSONS["b01"] = [
    ("F", "The ______ to close the school was announced yesterday.", "decision", ["decide", "decisive", "decisively", "decided"], "หลัง The ต้องการคำชนิดใด", "หลัง The ต้องเป็นคำนาม (-sion)", "การตัดสินใจ"),
    ("F", "Good ______ is the key to saving money.", "management", ["manage", "managed", "manageable", "manageably"], "Good (คุณศัพท์) + ช่องว่าง เป็นประธานของประโยค", "คุณศัพท์ Good ขยายคำนาม และช่องว่างเป็นประธาน → ต้องเป็นคำนาม (-ment)", "การจัดการ"),
    ("F", "Her ______ to speak three languages impressed the interviewer.", "ability", ["able", "ably", "unable", "enable"], "หลัง Her (คำแสดงความเป็นเจ้าของ)", "หลัง her ต้องเป็นคำนาม able → ability (-ity)", "ความสามารถ"),
    ("F", "This website is very ______ for learning new words.", "useful", ["use", "usefully", "usefulness", "user"], "is very + ช่องว่าง", "หลัง is very ต้องเป็นคุณศัพท์ (-ful)", "มีประโยชน์"),
    ("F", "The medicine was ______, and the fever went down within a day.", "effective", ["effect", "effectively", "effectiveness", "effects"], "หลัง was ต้องการคำชนิดใด", "หลัง was (be) ต้องเป็นคุณศัพท์ (-ive)", "ได้ผล"),
    ("F", "Tickets for the concert are still ______ online.", "available", ["availability", "avail", "availing", "availed"], "are still + ช่องว่าง", "หลัง are still ต้องเป็นคุณศัพท์ (-able)", "มีให้ใช้, ว่าง"),
    ("F", "She listened ______ to the doctor's advice.", "carefully", ["careful", "care", "carefulness", "careless"], "ขยายกริยา listened", "ขยายกริยา listened ต้องเป็นกริยาวิเศษณ์ (-ly)", "อย่างระมัดระวัง"),
    ("F", "Students should take ______ for their own learning.", "responsibility", ["responsible", "responsibly", "irresponsible", "respond"], "take + ช่องว่าง + for … (เป็นกรรมของ take)", "เป็นกรรมของ take ต้องเป็นคำนาม responsible → responsibility", "ความรับผิดชอบ"),
    ("F", "The video aims to raise ______ about plastic waste.", "awareness", ["aware", "awarely", "unaware", "awaring"], "raise + ช่องว่าง (เป็นกรรม)", "เป็นกรรมของ raise ต้องเป็นคำนาม (-ness)", "ความตระหนัก"),
    ("F", "Thank you for your ______ during my illness.", "kindness", ["kind", "kindly", "kinder", "unkind"], "หลัง your ต้องการคำชนิดใด", "หลัง your ต้องเป็นคำนาม (-ness)", "ความใจดี"),
    ("F", "The teacher gave us a ______ project to design a poster.", "creative", ["create", "creation", "creatively", "creator"], "a + ช่องว่าง + project (อยู่หน้าคำนาม)", "อยู่หน้าคำนาม project ต้องเป็นคุณศัพท์ (-ive)", "สร้างสรรค์"),
    ("F", "It is ______ to finish the work in two days if we all help.", "possible", ["possibility", "possibly", "impossibility", "possibilities"], "It is + ช่องว่าง + to …", "หลัง It is ต้องเป็นคุณศัพท์ (-ible)", "เป็นไปได้"),
    ("F", "Many shops now sell ______ friendly bags.", "environmentally", ["environmental", "environment", "environments", "environmentalist"], "ช่องว่างขยายคำว่า friendly (คุณศัพท์)", "ขยายคุณศัพท์ friendly ต้องเป็นกริยาวิเศษณ์ (-ly)", "อย่างเป็นมิตรต่อสิ่งแวดล้อม"),
    ("F", "The website gives useful ______ about university courses.", "information", ["inform", "informed", "informative", "informally"], "useful (คุณศัพท์) + ช่องว่าง", "หลังคุณศัพท์ useful ต้องเป็นคำนาม inform → information", "ข้อมูล"),
    ("F", "The city's rapid ______ has created thousands of new jobs.", "development", ["develop", "developed", "developing", "developmental"], "rapid (คุณศัพท์) + ช่องว่าง เป็นประธาน", "หลังคุณศัพท์ rapid และเป็นประธาน ต้องเป็นคำนาม (-ment)", "การพัฒนา"),
    ("F", "The team worked ______ and finished before noon.", "effectively", ["effective", "effect", "effectiveness", "effects"], "ขยายกริยา worked", "ขยายกริยา worked ต้องเป็นกริยาวิเศษณ์ effective + -ly", "อย่างได้ผล"),
    ("F", "She became a very ______ writer after winning the prize.", "successful", ["success", "succeed", "successfully", "succession"], "a very + ช่องว่าง + writer", "อยู่หน้าคำนาม writer และมี very นำหน้า ต้องเป็นคุณศัพท์ (-ful)", "ประสบความสำเร็จ"),
    ("F", "Winning the first prize was a great ______ for the whole class.", "success", ["succeed", "successful", "successfully", "succession"], "a great + ช่องว่าง", "หลัง a great ต้องเป็นคำนาม", "ความสำเร็จ"),
    ("F", "The team won the ______ championship last year.", "national", ["nation", "nationally", "nations", "nationality"], "the + ช่องว่าง + championship", "อยู่หน้าคำนาม championship ต้องเป็นคุณศัพท์ nation → national (-al)", "ระดับชาติ"),
    ("F", "Children show great ______ when they draw.", "creativity", ["create", "creative", "creatively", "creator"], "great + ช่องว่าง (เป็นกรรมของ show)", "หลัง great เป็นกรรมของ show ต้องเป็นคำนาม creative → creativity (-ity)", "ความคิดสร้างสรรค์"),

    ("T", "trap", "ข้อใดลงท้ายด้วย -ly แต่ทำหน้าที่เป็น **คุณศัพท์**", "lovely", ["slowly", "quickly", "happily", "easily"], "คำไหนมาจากคำนาม + -ly (ไม่ใช่คุณศัพท์ + -ly)", "love (คำนาม) + -ly = **lovely** (น่ารัก) เป็นคุณศัพท์ เช่น a lovely garden ส่วนตัวเลือกอื่นมาจากคุณศัพท์ + -ly จึงเป็นกริยาวิเศษณ์"),
    ("T", "trap", "คำใดลงท้ายด้วย -al แต่เป็น **คำนาม** ไม่ใช่คุณศัพท์", "arrival", ["traditional", "personal", "medical", "cultural"], "คำไหนมาจากกริยา + -al แล้วแปลว่า \"การมา…\"", "arrive (กริยา) + -al = **arrival** (การมาถึง) เป็นคำนาม ส่วนตัวเลือกอื่นเป็นคุณศัพท์ (เกี่ยวกับ…)"),
    ("T", "trap", "คำนามที่มาจาก **responsible** (รับผิดชอบ) สะกดอย่างไรจึงถูกต้อง", "responsibility", ["responsibleness", "responsibly", "responsiblity", "responsibilty"], "able / ible เปลี่ยนเป็น -ility เมื่อเป็นคำนาม", "responsible → **responsibility** (ตัด -le แล้วเติม -ility) ส่วน responsibly เป็นกริยาวิเศษณ์ และอีก 2 ตัวสะกดผิด"),
    ("T", "trap", "ข้อใดสะกดกริยาวิเศษณ์ของ **careful** ได้ถูกต้อง", "carefully", ["carefuly", "carefull", "carefulley", "carefulily"], "careful ลงท้ายด้วย l อยู่แล้ว แล้วเติม -ly", "careful + -ly = **carefully** (มี l สองตัวติดกัน) ตัวเลือกอื่นสะกดผิด"),

    ("T", "context", "ในประโยค \"The ______ of the new rule surprised everyone.\" ช่องว่างต้องการคำชนิดใด", "คำนาม (n.)", ["กริยา (v.)", "คุณศัพท์ (adj.)", "กริยาวิเศษณ์ (adv.)", "คำบุพบท"], "ดูคำที่อยู่หน้าช่องว่าง: The", "หลัง The และเป็นประธานของประโยค (…surprised everyone) ต้องเป็น **คำนาม** เช่น announcement, decision"),
    ("T", "context", "ในประโยค \"She spoke very ______ in the interview.\" ช่องว่างต้องการคำชนิดใด", "กริยาวิเศษณ์ (adv.)", ["คำนาม (n.)", "คุณศัพท์ (adj.)", "กริยา (v.)", "คำสันธาน"], "ขยายกริยา spoke และมี very ขยายอีกชั้น", "ขยายกริยา spoke บอกว่าพูด \"อย่างไร\" จึงต้องเป็น **กริยาวิเศษณ์** เช่น clearly, politely"),
]

LESSONS["b02"] = [
    ("F", "The teacher asked us to ______ the main ideas of the text.", "identify", ["identity", "identical", "identification", "identifiable"], "หลัง to ต้องการคำชนิดใด", "หลัง to ต้องเป็นกริยา (-ify)", "ระบุ, ชี้ตัว"),
    ("F", "Using pictures can ______ the lesson for young learners.", "simplify", ["simple", "simply", "simplicity", "simplified"], "หลัง can ต้องการกริยาช่อง 1", "หลัง can ต้องเป็นกริยาช่อง 1 simple → simplify (-ify)", "ทำให้ง่ายขึ้น"),
    ("F", "Could you ______ what you mean by \"fair\"?", "clarify", ["clear", "clearly", "clarity", "clarification"], "หลัง Could you ต้องการกริยาช่อง 1", "หลัง Could you ต้องเป็นกริยาช่อง 1 clear → clarify (-ify)", "ทำให้ชัดเจน"),
    ("F", "The city plans to ______ the main road next year.", "widen", ["wide", "widely", "width", "wider"], "plans to + ช่องว่าง", "หลัง plans to ต้องเป็นกริยาช่อง 1 wide + -en", "ขยายให้กว้าง"),
    ("F", "Positive feedback will ______ students to try harder.", "encourage", ["courage", "encouragement", "courageous", "encouraged"], "หลัง will ต้องการกริยาช่อง 1", "หลัง will ต้องเป็นกริยาช่อง 1 en- + courage", "สนับสนุน, ให้กำลังใจ"),
    ("F", "He didn't ______ his files, so nobody could find anything.", "organize", ["organized", "organization", "organizer", "organizational"], "didn't + ช่องว่าง", "หลัง didn't ต้องเป็นกริยาช่อง 1 organ + -ize", "จัดระเบียบ"),
    ("F", "The new software is meant to ______ the quality of our photos.", "enhance", ["enhancement", "enhanced", "enhancing", "enhances"], "is meant to + ช่องว่าง", "หลัง to ต้องเป็นกริยาช่อง 1 en- + hance", "ทำให้ดีขึ้น"),
    ("F", "The school must ______ the safety of every student.", "ensure", ["sure", "surely", "unsure", "surety"], "หลัง must ต้องการกริยาช่อง 1", "หลัง must ต้องเป็นกริยาช่อง 1 en- + sure", "ทำให้แน่ใจ"),
    ("F", "Do you ______ the man standing near the gate?", "recognize", ["recognition", "recognized", "recognizable", "recognizing"], "Do you + ช่องว่าง", "หลัง Do you ต้องเป็นกริยาช่อง 1 re + cogn + -ize", "จำได้"),
    ("F", "Many people ______ that exercise is important, but few do it.", "realize", ["realization", "real", "reality", "really"], "ประธาน Many people + ช่องว่าง + that …", "หลังประธาน (Many people) ต้องเป็นกริยา real + -ize", "ตระหนัก, รู้ตัว"),
    ("F", "The company wants to ______ its costs to make more profit.", "minimize", ["minimum", "minimal", "minimally", "minimization"], "wants to + ช่องว่าง", "หลัง wants to ต้องเป็นกริยาช่อง 1 minimum → minimize (-ize)", "ลดให้น้อยที่สุด"),
    ("F", "It is easy to ______ other people, but hard to accept criticism.", "criticize", ["critic", "critical", "critically", "criticism"], "easy to + ช่องว่าง", "หลัง to ต้องเป็นกริยาช่อง 1 critic + -ize", "วิจารณ์, ติ"),
    ("F", "The two countries signed an agreement to ______ their friendship.", "strengthen", ["strong", "strongly", "strength", "stronger"], "an agreement to + ช่องว่าง", "หลัง to ต้องเป็นกริยาช่อง 1 strength + -en", "ทำให้แข็งแรงขึ้น"),
    ("F", "A good dictionary can ______ you to learn new words by yourself.", "enable", ["able", "ably", "ability", "unable"], "can + ช่องว่าง + you to …", "หลัง can ต้องเป็นกริยาช่อง 1 en- + able (enable someone to do)", "ทำให้สามารถ"),
    ("F", "Let's ______ a farewell party for our teacher.", "organize", ["organization", "organized", "organizer", "organizational"], "Let's + ช่องว่าง", "หลัง Let's ต้องเป็นกริยาช่อง 1", "จัด, จัดระเบียบ"),
    ("F", "It took me a minute to ______ my old teacher at the market.", "recognize", ["recognition", "recognizable", "recognized", "recognizing"], "took me a minute to + ช่องว่าง", "หลัง to ต้องเป็นกริยาช่อง 1", "จำได้"),
    ("F", "I didn't ______ it was so late.", "realize", ["realization", "realized", "realizing", "realistic"], "didn't + ช่องว่าง", "หลัง didn't ต้องเป็นกริยาช่อง 1", "ตระหนัก, รู้ตัว"),
    ("F", "We use strong passwords to ______ our accounts are safe.", "ensure", ["sure", "surely", "unsure", "surety"], "use … to + ช่องว่าง + (that) …", "หลัง to ต้องเป็นกริยาช่อง 1 และตามด้วยประโยค (ensure that …)", "ทำให้แน่ใจ"),

    ("T", "trap", "ข้อใดลงท้ายด้วย -en แต่ทำหน้าที่เป็น **คุณศัพท์**", "golden", ["shorten", "lengthen", "sharpen", "loosen"], "คำไหนแปลว่า \"ทำด้วย…\" แล้ววางหน้าคำนามได้", "gold + -en = **golden** (ทำด้วยทอง / สีทอง) เป็นคุณศัพท์ เช่น a golden ring ส่วนตัวเลือกอื่นเป็นกริยา \"ทำให้…ขึ้น\""),
    ("T", "trap", "คำใดลงท้ายด้วย -en แต่ใช้เป็น **คุณศัพท์** โดยมาจากรูปช่อง 3 ของกริยา", "broken", ["weaken", "deepen", "tighten", "soften"], "คำไหนเป็นรูปช่อง 3 ของ break ที่ใช้ขยายคำนาม", "**broken** มาจาก break (ช่อง 3) ใช้เป็นคุณศัพท์ (a broken window) ส่วนตัวเลือกอื่นเป็นกริยา \"ทำให้…ขึ้น\""),

    ("T", "context", "ในประโยค \"They were able to ______ the problem quickly.\" ช่องว่างต้องการคำชนิดใด", "กริยา (v.)", ["คำนาม (n.)", "คุณศัพท์ (adj.)", "กริยาวิเศษณ์ (adv.)", "คำบุพบท"], "ดูคำที่อยู่หน้าช่องว่าง: able to", "หลัง to ต้องเป็น **กริยาช่อง 1** จึงต้องหาตัวเลือกที่มีรหัสสร้างกริยา เช่น simplify, solve"),
    ("T", "context", "\"She **ensured** that the door was locked.\" คำที่เน้นแปลว่าอะไร", "ทำให้แน่ใจ", ["ทำให้สามารถ", "ให้กำลังใจ", "ทำให้แข็งแรงขึ้น", "ระบุตัว"], "en- + sure (แน่ใจ)", "en- (ทำให้…) + sure (แน่ใจ) = **ทำให้แน่ใจ**"),
]

LESSONS["b03"] = [
    ("F", "Each ______ will receive a salary at the end of the month.", "employee", ["employ", "employer", "employment", "employed"], "ได้รับเงินเดือน → เป็นลูกจ้างหรือนายจ้าง", "ต้องเป็นคำนามที่เป็นคน และผู้รับเงินเดือนคือ **ลูกจ้าง** (-ee = ผู้ถูกกระทำ)", "ลูกจ้าง"),
    ("F", "The ______ who owns the factory pays his workers every Friday.", "employer", ["employ", "employee", "employment", "employed"], "คนที่จ่ายเงินให้คนงาน", "ต้องเป็นคำนามที่เป็นคน และคนที่จ่ายเงินคือ **นายจ้าง** (-er = ผู้ทำ)", "นายจ้าง"),
    ("F", "A group of ______ studied the effect of sleep on memory.", "researchers", ["research", "researching", "researched", "researchable"], "A group of + ช่องว่าง", "หลัง A group of ต้องเป็นคำนามพหูพจน์ (คนที่ทำวิจัย) research + -er", "นักวิจัย"),
    ("F", "Every ______ must wear a name tag at the conference.", "participant", ["participate", "participation", "participating", "participated"], "Every + ช่องว่าง + must …", "หลัง Every ต้องเป็นคำนามเอกพจน์ที่เป็นคน participate → participant (-ant)", "ผู้เข้าร่วม"),
    ("F", "The ______ of the team improved after the new coach arrived.", "performance", ["perform", "performer", "performing", "performed"], "The + ช่องว่าง + of the team", "หลัง The ต้องเป็นคำนามที่หมายถึงผลงาน perform + -ance", "ผลงาน, การแสดง"),
    ("F", "There is a big ______ between living in a city and in a village.", "difference", ["different", "differ", "differently", "differences"], "a big + ช่องว่าง", "หลัง a big ต้องเป็นคำนามเอกพจน์ different → difference (-ence)", "ความแตกต่าง"),
    ("F", "Speaking in front of people takes a lot of ______.", "confidence", ["confident", "confidently", "confide", "confidential"], "a lot of + ช่องว่าง", "หลัง a lot of ต้องเป็นคำนาม confident → confidence (-ence)", "ความมั่นใจ"),
    ("F", "She spoke ______, and everyone believed her.", "confidently", ["confident", "confidence", "confidences", "confide"], "ขยายกริยา spoke", "ขยายกริยา spoke ต้องเป็นกริยาวิเศษณ์ confident + -ly", "อย่างมั่นใจ"),
    ("F", "The ______ between the two sisters is very close.", "relationship", ["relate", "related", "relative", "relatively"], "The + ช่องว่าง + between …", "หลัง The ต้องเป็นคำนาม relation + -ship", "ความสัมพันธ์"),
    ("F", "Good ______ means listening to every member of the team.", "leadership", ["lead", "led", "leading", "leaders"], "Good + ช่องว่าง + means …", "ต้องเป็นคำนามที่เป็นประธานเอกพจน์ lead + -ership (ภาวะผู้นำ)", "ภาวะผู้นำ"),
    ("F", "Many ______ visit Thailand every year to enjoy the beaches.", "tourists", ["tour", "tourism", "tours", "tourist"], "Many + ช่องว่าง + visit", "หลัง Many ต้องเป็นคำนามพหูพจน์ที่เป็นคน tour + -ist", "นักท่องเที่ยว"),
    ("F", "A ______ must listen to the voters.", "politician", ["politics", "political", "politically", "politicians"], "A + ช่องว่าง + must …", "หลัง A ต้องเป็นคำนามเอกพจน์ที่เป็นคน (-ian)", "นักการเมือง"),
    ("F", "He played the piano like a professional ______.", "musician", ["music", "musical", "musically", "musicians"], "a professional + ช่องว่าง", "หลัง a professional ต้องเป็นคำนามเอกพจน์ที่เป็นคน music + -ian", "นักดนตรี"),
    ("F", "Every ______ in this building must follow the safety rules.", "resident", ["reside", "residential", "residing", "residents"], "Every + ช่องว่าง + in this building", "หลัง Every ต้องเป็นคำนามเอกพจน์ที่เป็นคน reside → resident (-ent)", "ผู้อยู่อาศัย"),
    ("F", "The ______ was nervous before the job interview.", "applicant", ["apply", "application", "applied", "applicants"], "The + ช่องว่าง + was nervous (คนรู้สึกประหม่า)", "ต้องเป็นคำนามเอกพจน์ที่เป็นคน apply → applicant (-ant)", "ผู้สมัคร"),
    ("F", "She is a ______ at a bank and learns from senior staff.", "trainee", ["train", "trainer", "training", "trained"], "learns from senior staff → เป็นผู้ฝึกหรือผู้ถูกฝึก", "ต้องเป็นคำนามที่เป็นคน และผู้ที่ถูกฝึกคือ **ผู้ฝึกงาน** (-ee)", "ผู้ฝึกงาน"),
    ("F", "Marie Curie was a famous ______ who won two Nobel Prizes.", "scientist", ["science", "scientific", "scientifically", "sciences"], "a famous + ช่องว่าง + who …", "หลัง a famous และตามด้วย who ต้องเป็นคำนามที่เป็นคน science + -ist", "นักวิทยาศาสตร์"),
    ("F", "A ______ buys goods or services for personal use.", "consumer", ["consume", "consumed", "consuming", "consumers"], "A + ช่องว่าง + buys …", "หลัง A ต้องเป็นคำนามเอกพจน์ที่เป็นคน consume + -er", "ผู้บริโภค"),

    ("T", "trap", "คำใดลงท้ายด้วย -ent แต่เป็น **คุณศัพท์** ไม่ใช่คำนามที่เป็นคน", "recent", ["resident", "student", "president", "accident"], "คำไหนวางหน้าคำนามเพื่อบอกลักษณะ (a ___ event)", "**recent** (เมื่อไม่นานมานี้) เป็นคุณศัพท์ ส่วน resident, student, president เป็นคนและ accident เป็นคำนาม"),
    ("T", "trap", "ข้อใดแปลความหมายของ **employee** ได้ถูกต้อง", "ลูกจ้าง (คนที่ถูกจ้าง)", ["นายจ้าง (คนจ้าง)", "ผู้ฝึกสอน", "การจ้างงาน", "ผู้สมัครงาน"], "-ee = ผู้ถูกกระทำ / ผู้รับ", "employ + -ee = ผู้ถูกจ้าง → **ลูกจ้าง** ส่วนนายจ้างคือ employer (-er = ผู้ทำ)"),

    ("T", "context", "\"The **trainee** learned how to use the machine.\" คำที่เน้นแปลว่าอะไร", "ผู้ฝึกงาน", ["ผู้ฝึกสอน", "นายจ้าง", "ผู้เข้าชม", "นักวิจัย"], "train + -ee", "train (ฝึก) + -ee (ผู้ถูกกระทำ) = คนที่ถูกฝึก → **ผู้ฝึกงาน** ส่วนผู้ฝึกสอนคือ trainer"),
    ("T", "context", "\"Teachers want to build a good **relationship** with parents.\" คำที่เน้นแปลว่าอะไร", "ความสัมพันธ์", ["ความแตกต่าง", "ความมั่นใจ", "การแสดง", "ผู้เข้าร่วม"], "relation + -ship", "relation (ความเกี่ยวข้อง) + -ship (ภาวะ) = **ความสัมพันธ์**"),
]

LESSONS["b04"] = [
    ("F", "Smoking is ______ to your health.", "dangerous", ["danger", "dangerously", "endanger", "dangers"], "is + ช่องว่าง + to your health", "หลัง is ต้องเป็นคุณศัพท์ danger + -ous", "อันตราย"),
    ("F", "There are ______ ways to learn English online.", "various", ["vary", "variety", "variously", "variation"], "ช่องว่างอยู่หน้า ways (คำนามพหูพจน์)", "อยู่หน้าคำนาม ways ต้องเป็นคุณศัพท์ vary → various (-ous)", "หลากหลาย"),
    ("F", "His ______ jokes made everyone laugh.", "humorous", ["humor", "humorously", "humorist", "humors"], "His + ช่องว่าง + jokes", "อยู่หน้าคำนาม jokes ต้องเป็นคุณศัพท์ humor + -ous", "ตลก, มีอารมณ์ขัน"),
    ("F", "That plan is not ______; it will cost too much and take too long.", "logical", ["logic", "logically", "logician", "logics"], "is not + ช่องว่าง", "หลัง is not ต้องเป็นคุณศัพท์ logic + -al", "มีเหตุผล"),
    ("F", "The ______ crisis made prices go up.", "economic", ["economy", "economist", "economically", "economics"], "The + ช่องว่าง + crisis", "อยู่หน้าคำนาม crisis ต้องเป็นคุณศัพท์ economy → economic (-ic) เกี่ยวกับเศรษฐกิจ", "เกี่ยวกับเศรษฐกิจ"),
    ("F", "After the long lecture, the students felt ______.", "confused", ["confuse", "confusing", "confusion", "confuses"], "felt + ช่องว่าง (คนเป็นผู้รู้สึก)", "feel + คุณศัพท์ และนักเรียน (คน) เป็นผู้รู้สึก → **-ed**", "รู้สึกสับสน"),
    ("F", "The exam instructions were ______, so many students asked questions.", "confusing", ["confuse", "confused", "confuses", "confusingly"], "instructions (สิ่งของ) ทำให้คนรู้สึกอย่างไร", "were + คุณศัพท์ และคำสั่งเป็นสิ่งที่ทำให้สับสน → **-ing**", "น่าสับสน"),
    ("F", "This book is so ______ that I cannot stop reading.", "interesting", ["interest", "interested", "interests", "interestingly"], "หนังสือ (สิ่งของ) ทำให้คนอยากอ่านต่อ", "ประธานเป็นสิ่งของที่ทำให้คนรู้สึก → **-ing**", "น่าสนใจ"),
    ("F", "I'm ______ in learning how robots work.", "interested", ["interest", "interesting", "interests", "interestingly"], "I'm (คนเป็นผู้รู้สึก) + ช่องว่าง + in", "ประธานเป็นคนที่รู้สึก และใช้คู่กับ in → **interested** (-ed)", "สนใจ"),
    ("F", "The new game is very ______ for beginners.", "challenging", ["challenge", "challenged", "challenges", "challengingly"], "game (สิ่งของ) + ช่องว่าง", "หลัง is very ต้องเป็นคุณศัพท์ และเกมเป็นสิ่งที่ทำให้ท้าทาย → **-ing**", "ท้าทาย, ยาก"),
    ("F", "The movie was so ______ that many people fell asleep.", "boring", ["bore", "bored", "boredom", "bores"], "หนังเป็นสิ่งที่ทำให้คนรู้สึกอย่างไร", "was so + คุณศัพท์ และหนังทำให้คนเบื่อ → **-ing**", "น่าเบื่อ"),
    ("F", "He felt ______ because he had nothing to do.", "bored", ["bore", "boring", "boredom", "bores"], "felt + ช่องว่าง (คนเป็นผู้รู้สึก)", "feel + คุณศัพท์ และ he เป็นผู้รู้สึก → **-ed**", "รู้สึกเบื่อ"),
    ("F", "A ______ driver can cause an accident.", "careless", ["care", "careful", "carelessly", "carelessness"], "a + ช่องว่าง + driver และทำให้เกิดอุบัติเหตุ", "อยู่หน้าคำนาม driver และความหมายลบ (ก่อให้เกิดอุบัติเหตุ) → care + -less = ไม่ระวัง", "สะเพร่า, ไม่ระวัง"),
    ("F", "This old phone is ______; it never works.", "useless", ["use", "useful", "uselessly", "used"], "is + ช่องว่าง และ it never works", "หลัง is ต้องเป็นคุณศัพท์ และความหมายลบ (ใช้ไม่ได้เลย) → use + -less", "ไร้ประโยชน์"),
    ("F", "She bought a small car because it is ______ and saves fuel.", "economical", ["economic", "economy", "economics", "economist"], "saves fuel (ประหยัดน้ำมัน)", "ประหยัด = **economical** ส่วน economic = เกี่ยวกับเศรษฐกิจ", "ประหยัด"),
    ("F", "Scientists discovered a ______ method to clean the water.", "scientific", ["science", "scientist", "scientifically", "sciences"], "a + ช่องว่าง + method", "อยู่หน้าคำนาม method ต้องเป็นคุณศัพท์ science + -ific", "ทางวิทยาศาสตร์"),
    ("F", "Everyone can join the club, ______ of age.", "regardless", ["regard", "regarding", "regards", "regardful"], "ความหมาย: ไม่ว่าอายุเท่าไร", "regardless of = โดยไม่คำนึงถึง (regard + -less)", "โดยไม่คำนึงถึง"),
    ("F", "Students need ______ thinking skills to evaluate news.", "critical", ["critic", "criticism", "critically", "criticize"], "ช่องว่างอยู่หน้า thinking skills", "อยู่หน้าคำนาม ต้องเป็นคุณศัพท์ critic + -al (critical thinking = การคิดเชิงวิพากษ์)", "ที่วิจารณ์, สำคัญมาก"),

    ("T", "trap", "คำว่า **priceless** ในประโยค \"The old painting is priceless.\" แปลว่าอะไร", "ล้ำค่าจนประเมินราคาไม่ได้", ["ไม่มีราคา (ของฟรี)", "ราคาถูกมาก", "ราคาแพงเกินไป", "ขายไม่ได้"], "ดูบริบท: ภาพวาดเก่า", "price + -less ไม่ได้แปลว่า \"ไม่มีราคา\" แต่แปลว่า **ล้ำค่าจนประเมินราคาไม่ได้** ต้องตรวจบริบทเสมอ"),
    ("T", "trap", "ข้อใดใช้ **economic** และ **economical** ได้ถูกต้อง", "economic crisis (วิกฤตเศรษฐกิจ) · economical car (รถประหยัด)", ["economical crisis (วิกฤตเศรษฐกิจ) · economic car (รถประหยัด)", "economic crisis (วิกฤตประหยัด) · economic car (รถเศรษฐกิจ)", "economical crisis · economical car (ใช้แทนกันได้)", "economic และ economical ความหมายเหมือนกันทุกประการ"], "economic = เกี่ยวกับเศรษฐกิจ · economical = ประหยัด", "**economic** = เกี่ยวกับเศรษฐกิจ ส่วน **economical** = ประหยัด สองคำนี้ไม่ใช้แทนกัน"),
]
