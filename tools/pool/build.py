#!/usr/bin/env python3
"""สร้างคลังโจทย์ใหม่ (pool) ใส่ data/decoder_lessons.json และ data/decoder4_lessons.json
ใช้: python3 tools/pool/build.py [--write]   (ไม่ใส่ --write = ตรวจอย่างเดียว)
ต้นฉบับโจทย์: tools/pool/src_m6_*.py (ม.6) และ src_m4_*.py (ม.4)
รูปแบบรายการ:
  ("F", ประโยคมี ______, คำตอบ, [ตัวลวง×4], hint, เหตุผล, ความหมาย)   → ประเภท form/choose/review ตามบท
  ("T", type, q, คำตอบ, [ตัวลวง×4], hint, explain)                      → ข้อทั่วไป (trap, context, part, ...)
  ("D", word, th, [ตัวลวง×4]|None, hint, explain)                       → decode "คำว่า X แปลว่าอะไร"
ข้อประเภท part (และ decode ที่ยังไม่ครบ) เติมอัตโนมัติจากตาราง recap/คำศัพท์ของบท
"""
import json, random, re, sys, glob, importlib.util, os, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
COURSES = {
    "m6": ("data/decoder_lessons.json", "b"),
    "m4": ("data/decoder4_lessons.json", "m"),
}
TH = re.compile(r"[฀-๿]+")


def load_src(course):
    items = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), f"src_{course}_*.py"))):
        spec = importlib.util.spec_from_file_location("src", f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        for k, v in m.LESSONS.items():
            assert k not in items, f"duplicate lesson {k}"
            items[k] = v
    return items


def toks(s):
    return set(TH.findall(s.replace("…", " ")))


def head(s):
    m = TH.search(s.replace("…", " "))
    return m.group(0) if m else s


def conflict(a, b):
    """ความหมายสองข้อความทับกัน (ใช้กันตัวลวงที่ถูกได้เหมือนกัน)"""
    if a == b or (toks(a) & toks(b)):
        return True
    for ta in toks(a):
        for tb in toks(b):
            if len(ta) >= 3 and len(tb) >= 3 and (ta in tb or tb in ta):
                return True
    ha, hb = head(a), head(b)
    if ha.startswith("ผู้") and hb.startswith("ผู้"):
        return True
    return len(ha) >= 3 and len(hb) >= 3 and (ha.startswith(hb) or hb.startswith(ha))


def variants(part):
    p = re.sub(r"\([^)]*\)", " ", part)
    out = []
    for x in re.split(r"[/·,]", p):
        x = x.strip()
        if re.fullmatch(r"-?[A-Za-z]+-?", x):
            out.append(x.strip("-").lower())
    return out


def has_aff(word, kind, vs):
    w = word.lower()
    for v in vs:
        if kind == "suffix" and w.endswith(v):
            return True
        if kind == "prefix" and w.startswith(v):
            return True
        if kind == "root" and v in w:
            return True
    return False


def rng_for(lid):
    return random.Random(sum(ord(c) * (i + 7) for i, c in enumerate(lid)))


def auto_parts(lesson, all_lessons, need, rng):
    parts = [p for p in lesson["recap"]["parts"] if p["kind"] in ("suffix", "prefix", "root") and p["examples"]]
    allp = [p for L in all_lessons for p in L["recap"]["parts"] if p["kind"] in ("suffix", "prefix", "root") and p["examples"]]
    cands = []
    nm = {"suffix": "รหัสท้ายคำ", "prefix": "อุปสรรค", "root": "รากศัพท์"}
    for p in parts:
        vs = variants(p["part"])
        if not vs:
            continue
        ans = p["meaning"]
        for ex in p["examples"]:
            pool = [x["meaning"] for x in parts if x is not p and not conflict(x["meaning"], ans)]
            more = [x["meaning"] for x in allp if x["kind"] == p["kind"] and not conflict(x["meaning"], ans)]
            more2 = [x["meaning"] for x in allp if not conflict(x["meaning"], ans)]
            ds = []
            for src in (pool, more, more2):
                src = list(dict.fromkeys(src))
                rng.shuffle(src)
                for d in src:
                    if d not in ds and len(ds) < 4:
                        ds.append(d)
            if len(ds) < 4:
                continue
            if p["kind"] == "suffix":
                q = f"รหัสท้ายคำ **{p['part'].split(' (')[0]}** ในคำว่า **{ex['word']}** ทำให้คำมีความหมายแบบใด"
            elif p["kind"] == "prefix":
                q = f"อุปสรรค **{p['part'].split(' (')[0]}** ในคำว่า **{ex['word']}** มีความหมายว่าอะไร"
            else:
                q = f"รากศัพท์ **{p['part']}** ในคำว่า **{ex['word']}** แปลว่าอะไร"
            weak = len(list(dict.fromkeys(pool))) < 4
            cands.append((p["part"], "m" + ("w" if weak else ""), ("T", "part", q, ans, ds, f"นึกถึงคำว่า {ex['word']} ({ex['th']})",
                                              f"**{p['part'].split(' (')[0]}** = {ans} → {ex['word']} = {ex['th']}")))
        # ถามกลับ: คำใดมีรหัสนี้
        right = [e["word"] for e in p["examples"]]
        others = [e["word"] for x in allp if x["part"] != p["part"] and x["kind"] == p["kind"] for e in x["examples"]
                  if not has_aff(e["word"], p["kind"], vs)]
        others = list(dict.fromkeys(others))
        rng.shuffle(others)
        if len(others) >= 4:
            tmpl = ["คำใดมี{k} **{a}** ({m})", "ข้อใดต่อไปนี้ประกอบด้วย{k} **{a}** ({m})", "ในตัวเลือกต่อไปนี้ คำใดใช้{k} **{a}** ({m})", "ข้อใดเป็นคำที่มี{k} **{a}** อยู่ ({m})"]
            for ri, r in enumerate(right):
                rs = [x for x in others if x != r][:4]
                q = tmpl[ri % len(tmpl)].format(k=nm[p['kind']], a=p['part'].split(' (')[0], m=ans)
                cands.append((p["part"], "w", ("T", "part", q, r, rs, f"มองหา {p['part'].split(' (')[0]} ในตัวเลือก",
                                                  f"**{r}** มี {p['part'].split(' (')[0]} ({ans}) ส่วนตัวเลือกอื่นเป็นคำจากรหัสอื่น")))
    # เลือกวนตามรหัส สลับแบบ m / w
    good = [c for c in cands if not c[1].endswith("w") or c[1] == "w"]
    if len(good) >= need:
        cands = good
    by = collections.OrderedDict()
    for part, t, it in cands:
        by.setdefault(part, []).append((t, it))
    for v in by.values():
        rng.shuffle(v)
    out = []
    used_q = set()
    while len(out) < need and any(by.values()):
        for part in list(by):
            if by[part] and len(out) < need:
                t, it = by[part].pop(0)
                if it[2] not in used_q:
                    used_q.add(it[2])
                    out.append(it)
    return out


def gloss_bank(lesson, all_lessons):
    bank = []
    for w in lesson.get("words", []) or []:
        bank.append((w["w"], w["th"]))
    for p in lesson["recap"]["parts"]:
        for e in p["examples"]:
            bank.append((e["word"], e["th"]))
    for L in all_lessons:
        for w in L.get("words", []) or []:
            bank.append((w["w"], w["th"]))
        for p in L["recap"]["parts"]:
            for e in p["examples"]:
                bank.append((e["word"], e["th"]))
    return bank


def auto_distract(th, word, bank, rng, n=4):
    mine = toks(th)
    seen = {th}
    out = []
    # คำตอบสั้นกว่า 2 ตัวอักษรไทยไม่ตัดด้วย token (กันตัวเลือกซ้ำความหมาย)
    pool = [(w, t) for (w, t) in bank if w != word]
    local = pool[:40]
    rng.shuffle(local)
    rest = pool[40:]
    rng.shuffle(rest)
    for w, t in local + rest:
        if t in seen or conflict(t, th):
            continue
        seen.add(t)
        out.append(t)
        if len(out) == n:
            break
    return out


def balance_options(ans, ds, rng, want_pos):
    opts = list(ds)
    rng.shuffle(opts)
    opts.insert(want_pos, ans)
    return opts


def build(course):
    path, pre = COURSES[course]
    full = os.path.join(ROOT, path)
    data = json.load(open(full))
    lessons = data["lessons"]
    src = load_src(course)
    report = []
    errors = []
    positions = collections.Counter()
    for L in lessons:
        lid = L["id"]
        if lid not in src:
            errors.append(f"{lid}: ไม่มีต้นฉบับ")
            continue
        rng = rng_for(lid)
        idx = lessons.index(L)
        taught = lessons[: idx + 1]
        mix = collections.Counter(q["type"] for q in L["questions"])
        target = {t: n * 2 for t, n in mix.items()}
        deftype = "review" if mix.get("review") else ("form" if mix.get("form", 0) >= mix.get("choose", 0) else "choose")
        raw = list(src[lid])
        built = []  # (type, q, ans, ds, hint, explain)
        for it in raw:
            k = it[0]
            if k == "F":
                _, sent, ans, ds, hint, why, gloss = it[:7]
                ftype = it[7] if len(it) > 7 else deftype
                built.append((ftype, sent, ans, ds, hint, f"{why} → **{ans}** ({gloss})"))
            elif k == "T":
                _, ty, q, ans, ds, hint, ex = it
                built.append((ty, q, ans, ds, hint, ex))
            elif k == "D":
                _, word, th, ds, hint, ex = it
                if ds is None:
                    ds = auto_distract(th, word, gloss_bank(L, taught), rng)
                built.append(("decode", f"คำว่า **{word}** แปลว่าอะไร", th, ds, hint, ex))
            else:
                errors.append(f"{lid}: kind {k}")
        have = collections.Counter(b[0] for b in built)
        # เติมข้อ part อัตโนมัติ
        need_part = target.get("part", 0) - have.get("part", 0)
        if need_part > 0:
            for it in auto_parts(L, taught, need_part, rng):
                built.append(it[1:] if it[0] == "T" else it)
        have = collections.Counter(b[0] for b in built)
        # เติม decode อัตโนมัติจากคำศัพท์ของบท ถ้ายังไม่ครบ
        need_dec = target.get("decode", 0) - have.get("decode", 0)
        if need_dec > 0:
            bank = gloss_bank(L, taught)
            used = {re.search(r"\*\*(.+?)\*\*", b[1]).group(1).lower() for b in built if b[0] == "decode" and re.search(r"\*\*(.+?)\*\*", b[1])}
            cand = [(w["w"], w["th"], w["parts"], w["pos"]) for w in L.get("words", []) or []]
            for p in L["recap"]["parts"]:
                for e in p["examples"]:
                    cand.append((e["word"], e["th"], None, None))
            for word, th, parts, pos in cand:
                if need_dec <= 0:
                    break
                if word.lower() in used:
                    continue
                ds = auto_distract(th, word, bank, rng)
                if len(ds) < 4:
                    continue
                used.add(word.lower())
                q = f"ความหมายของคำว่า **{word}**" + (f" ({parts})" if parts else "") + " คือข้อใด"
                built.append(("decode", q, th, ds, f"แยกชิ้น: {parts}" if parts else "ดูรหัสในคำ", f"**{word}** = {th}" + (f" ({parts})" if parts else "")))
                need_dec -= 1
        # ตรวจจำนวนแต่ละประเภท
        have = collections.Counter(b[0] for b in built)
        for t, n in target.items():
            if have.get(t, 0) != n:
                errors.append(f"{lid}: ประเภท {t} มี {have.get(t,0)} ต้อง {n}")
        for t in have:
            if t not in target:
                errors.append(f"{lid}: ประเภท {t} ไม่อยู่ในชุดเดิม ({have[t]})")
        if len(built) != 30:
            errors.append(f"{lid}: รวม {len(built)} ข้อ (ต้อง 30)")
        # ประกอบข้อ
        order = list(range(len(built)))
        poolq = []
        for i, (ty, q, ans, ds, hint, ex) in enumerate(built):
            if len(ds) != 4:
                errors.append(f"{lid}#{i} {ty}: ตัวลวง {len(ds)}: {q[:40]}")
            want = (i * 3 + rng.randrange(5)) % 5
            opts = balance_options(ans, ds, rng, want)
            if len(set(o.strip().lower() for o in opts)) != len(opts):
                errors.append(f"{lid}#{i}: ตัวเลือกซ้ำ: {q[:50]} {opts}")
            if ty in ("form", "choose", "review") and "______" not in q and "**" not in q:
                errors.append(f"{lid}#{i}: ไม่มี ______ : {q[:50]}")
            positions[opts.index(ans)] += 1
            poolq.append({"id": f"{lid}-p{len(poolq)+1:02d}", "type": ty, "q": q, "options": opts,
                          "answer": opts.index(ans), "hint": hint, "explain": ex})
        qs_orig = {q["q"] for q in L["questions"]}
        for pq in poolq:
            if pq["q"] in qs_orig:
                errors.append(f"{lid}: ซ้ำกับชุดเดิม {pq['q'][:50]}")
        seenq = collections.Counter(pq["q"] for pq in poolq)
        for q, c in seenq.items():
            if c > 1:
                errors.append(f"{lid}: ข้อซ้ำในคลัง {q[:50]}")
        L["pool"] = poolq
        report.append(f"{lid}: {len(poolq)} ข้อ {dict(collections.Counter(p['type'] for p in poolq))}")
    return data, full, report, errors, positions


if __name__ == "__main__":
    write = "--write" in sys.argv
    only = [a for a in sys.argv[1:] if a in COURSES]
    bad = 0
    for course in (only or list(COURSES)):
        try:
            data, full, report, errors, pos = build(course)
        except FileNotFoundError as e:
            print(course, "skip", e)
            continue
        print(f"== {course}")
        print("\n".join(report))
        print("ตำแหน่งคำตอบ:", dict(sorted(pos.items())))
        if errors:
            bad += len(errors)
            print("!! ข้อผิดพลาด:")
            print("\n".join(errors))
        elif write:
            json.dump(data, open(full, "w"), ensure_ascii=False, indent=2)
            print("เขียนแล้ว →", full)
    sys.exit(1 if bad else 0)
