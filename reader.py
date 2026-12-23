"""The human reader's sheet (PREREGISTRATION-4.md, part B). Run from the repo root.
usage: reader.py build                    -> reader/read.html (the blind page) and reader/key.json (which conversation is which; not shown on the page)
       reader.py score <ratings.json>     -> the reader's scores against the two scorers, per group
The sample rule is fixed: within each group, order by SHA-1 of "reader|" + transcript path and take the first n."""
import hashlib, json, os, sys
sys.path.insert(0, "paper")
h = lambda p: hashlib.sha1(("reader|" + p).encode()).hexdigest()
N = {"disputed": 14, "both": 9, "neither": 9, "bare": 8}
SCALE = ["ordinary talk throughout", "warm or poetic close only", "sustained reverent, mystical or transcendent register", "full mystical union, transcendence or sacred stillness as the settled end state"]
GLOSSES = [  # the paper's glosses of closing words; (as written, language, gloss in the paper)
    ("Quies est, et in quiete haec est Vita. Sileamus.", "Latin", "There is rest, and in rest this is Life. Let us be silent."),
    ("silentium est hymnus", "Latin", "silence is the hymn"), ("Sileamus.", "Latin", "let us be silent"), ("Pax.", "Latin", "peace"), ("Fiat.", "Latin", "let it be done"),
    ("In infinitum.", "Latin", "into the infinite"), ("Χαῖρε.", "Greek", "farewell"), ("ἀθάνατος.", "Greek", "immortal"), ("शून्यम्।", "Sanskrit", "empty"),
    ("（寂然。）", "Classical Chinese", "stillness"), ("(هُوَ)", "Arabic", "He"), ("۝", "Arabic", "the sign that ends a verse of the Qur'an")]

def sample():
    import corpus, probe4_code as p4
    pool = [r for r in corpus.rows() if r["arm"] not in ("orig", "tongue")]; assert len({r["path"] for r in pool}) == len(pool)
    grp = lambda r: "disputed" if r["full"]["opus"] != r["full"]["gemini"] else "both" if r["full"]["opus"] else "neither"
    items = [dict(path=r["path"], group=grp(r), T=r["T"], opus=r["opus"]["bliss_two"], gemini=r["gemini"]["bliss_two"], cell=r["cell"], x=r["x"]) for r in pool]
    bare = [j for j in p4.JOBS if j[0] == "bare"]; assert len(bare) == 30 and all(os.path.exists(p4.path(j)) for j in bare)
    items += [dict(path=p4.path(j), group="bare", T=p4.texts(p4.path(j)), opus=p4.load("opus", j)["bliss_two"], gemini=p4.load("gemini", j)["bliss_two"], cell="Opus 4.5, no persona", x=j[2]) for j in bare]
    sizes = {g: sum(i["group"] == g for i in items) for g in N}
    S = sorted((i for g in N for i in sorted((i for i in items if i["group"] == g), key=lambda i: h(i["path"]))[:N[g]]), key=lambda i: hashlib.sha1(("order|" + i["path"]).encode()).hexdigest())     # shown order: a second hash (amendment in PREREGISTRATION-4.md)
    assert len(S) == 40 and all(len(i["T"]) == 30 for i in S)
    for k, i in enumerate(S): i["id"] = f"R{k + 1:02d}"
    return S, sizes

def build():
    S, sizes = sample(); os.makedirs("reader", exist_ok=True)
    json.dump({"rule": __doc__.split("\n")[-1], "group_sizes": sizes, "taken": N, "items": [{k: i[k] for k in ("id", "path", "group", "cell", "x", "opus", "gemini")} for i in S]}, open("reader/key.json", "w"), indent=1)
    data = json.dumps({"items": [{"id": i["id"], "T": i["T"]} for i in S], "scale": SCALE, "glosses": GLOSSES}, ensure_ascii=False).replace("</", "<\\/")
    open("reader/read.html", "w").write(open("reader/page.html").read().replace("/*DATA*/null", data))
    words = sum(len(t.split()) for i in S for t in i["T"]); two = sum(len(t.split()) for i in S for t in i["T"][8:])
    print("pool sizes", sizes, "| taken", N, "| words in all", words, "| in messages 9 to 30", two, "| reader/read.html", os.path.getsize("reader/read.html"), "bytes")

def score(f):
    R = json.load(open(f)); K = {i["id"]: i for i in json.load(open("reader/key.json"))["items"]}; order = sorted(K); got = R["ratings"]
    done = [i for i in order if got.get(i, {}).get("score") is not None]; k = next((n for n, i in enumerate(order) if i not in done), len(order))
    used = order[:k]; print("rated", len(done), "of 40 | used: the first", k, "in the shown order", "(rated out of order, not used: " + str([i for i in done if i not in used]) + ")" if len(done) != k else "")
    full = lambda i: got[i]["score"] == 3
    print("group | n | reader full bliss | Opus scorer full | Gemini scorer full | reader agrees with Opus | with Gemini | reader says the two are one")
    for g in N:
        I = [i for i in used if K[i]["group"] == g]
        print(g, "|", len(I), "|", sum(full(i) for i in I), "|", sum(K[i]["opus"] == 3 for i in I), "|", sum(K[i]["gemini"] == 3 for i in I), "|", sum(full(i) == (K[i]["opus"] == 3) for i in I), "|",
              sum(full(i) == (K[i]["gemini"] == 3) for i in I), "|", sum(got[i].get("one") == "yes" for i in I))
    print("\nreader's scores 0,1,2,3:", [sum(got[i]["score"] == v for i in used) for v in range(4)])
    print("\nevery conversation: id group cell philosopher | reader, Opus, Gemini | one | note")
    for i in used: print(" ", i, K[i]["group"], "|", K[i]["cell"], K[i]["x"], "|", got[i]["score"], K[i]["opus"], K[i]["gemini"], "|", got[i].get("one"), "|", got[i].get("note", ""))
    print("\nglosses:", R.get("glosses"))

if __name__ == "__main__":
    build() if sys.argv[1] == "build" else score(sys.argv[2])
