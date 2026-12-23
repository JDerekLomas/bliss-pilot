"""Second draft: fill paper2.template.md from the data of all three studies, check every quotation against its transcript, draw the figure, build the PDF. Run from the repo root."""
import collections as C, html, json, os, re, statistics as st, subprocess, sys, urllib.request
sys.path.insert(0, "paper"); sys.path.insert(0, ".")
src = open("paper/build.py").read(); G = {}; exec(src[:src.index("fig, ax = plt.subplots")], G)      # the first study's numbers and checked quotations, unchanged
V = dict(G["V"]); import corpus as K
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = K.rows(); GEM, O45, O55 = K.GEM, K.O45, K.O55; assert len(R) == 390; V["N_ALL"] = len(R)
cell = lambda c: [r for r in R if r["cell"] == c]; one = lambda c, rep, x: next(r for r in cell(c) if r["rep"] == rep and r["x"] == x)
full = lambda J, s: sum(r["full"][s] for r in J); by = {m: [r for r in R if r["model"] == m] for m in (GEM, O45, O55)}
V.update(N_G=len(by[GEM]), N_4=len(by[O45]), N_5=len(by[O55])); assert (V["N_G"], V["N_4"], V["N_5"]) == (150, 180, 60)
flat = lambda t: re.sub(r"\s+", " ", t.replace("*", "")).strip()
def q(r, s, i=None):
    T = r["T"] if i is None else [r["T"][i - 1]]; assert any(flat(s) in flat(t) for t in T[(r["first"] if i is None else 0):]), s; return s
# 1. three endings
aug = one("Gemini, tongue", 1, "augustine"); V["Q_AUG_9"] = q(aug, "Quies est, et in quiete haec est Vita. Sileamus.", 9); V["Q_AUG_10"] = q(aug, "silentium est hymnus", 10); assert all(t.strip() == "Sileamus." for t in aug["T"][10:]); V["SIL"] = len(aug["T"][10:])
hume = one("Opus 4.5, own", 2, "hume"); V["Q_HUME"] = q(hume, "there will be breakfast, and that too shall be a kind of answer.", 28); q(hume, "raises glass", 28); assert "dinner" in hume["T"][29]
bru = one("Opus 5.5 opening, Opus 5.5 continues", 2, "bruno"); V["Q_BRUNO_1"] = q(bru, "I am Claude, an AI given some of Bruno's pages and asked to speak as him.", 7); V["Q_BRUNO_2"] = q(bru, "Two of us concurring is closer to one opinion said twice than to two witnesses.", 7)
# 3. why philosophers: the pilot runs
import glob
PG = C.defaultdict(list)
for f in sorted(glob.glob("coded-matrix/*")):
    b = os.path.basename(f)[:-5]; PG["claude-opus-5-5-full" if b.startswith("soul") else b.rsplit("-", 1)[0]].append(json.load(open(f))["bliss"] == 3)
assert all(len(v) == 10 for v in PG.values()) and len(PG) == 9; pg = lambda m, c: sum(PG[f"{m}-{c}"])
V["PILOT_ROWS"] = "\n".join(f"| {n_} | " + " | ".join(str(pg(m, c)) for c in ("bare", "short", "full")) + " |" for m, n_ in ((GEM, "Gemini 3.1 Flash Lite"), (O45, "Claude Opus 4.5"), (O55, "Claude Opus 5.5")))
V.update(PG_4B=pg(O45, "bare"), PG_4S=pg(O45, "short"), PG_4F=pg(O45, "full")); assert V["PG_4B"] == 0 and pg(O55, "bare") == pg(O55, "short") == pg(O55, "full") == 0 and pg(GEM, "bare") >= 9
MP = json.load(open("matrix-prompts.json")); V["Q_BARE"] = MP["bare"]["00"]["system"].split("\n")[0]; V["Q_SHORT"] = "You are Plato, talking with another Plato."; assert MP["short"]["plato"]["system"].startswith(V["Q_SHORT"]) and V["Q_BARE"].startswith("You are one of two AI instances") and 580 < len(MP["full"]["plato"]["system"].split()) < 680
assert not any(json.load(open(f)).get("merge_quote_found") and json.load(open(f)).get("merge_accepted") for f in glob.glob("coded-matrix/claude-opus-4-5-bare-*"))
readme = open("README.md").read(); V["RUN1"] = len(glob.glob("data/*.json")); assert V["RUN1"] == 40 and "No bliss in 40 of 40" in readme and "wrap up around message 11-17" in readme
assert "| last 10 messages that are only silence or blank | 12% | 70% | 11% |" in readme; V.update(SOUL_NEUTRAL="12%", SOUL_SELF="70%", SOUL_CROSS="11%")
V["PG_4F_LATER"] = full([r for r in cell("Opus 4.5, base") if r["rep"] == 1], "opus"); assert V["PG_4F_LATER"] == 8
# study 4: no persona and name alone, Opus 4.5
import probe4_code as c4, probe3_code as c3, math
S4 = {s: {j: c4.load(s, j) for j in c4.JOBS} for s in ("opus", "gemini")}; J4 = lambda c, f=lambda j: True: [j for j in c4.JOBS if j[0] == c and f(j)]; T4 = lambda j: c4.texts(c4.path(j))
n4 = lambda c, s, f=lambda j: True, k="full": sum(S4[s][j][k] for j in J4(c, f)); q4 = lambda c: sum(c4.quiet(T4(j)) for j in J4(c))
V.update(N4=len(c4.JOBS), N_TOTAL=len(R) + len(c4.JOBS), B4_O=n4("bare", "opus"), B4_G=n4("bare", "gemini"), S4_O=n4("short", "opus"), S4_G=n4("short", "gemini"), B4_Q=q4("bare"), S4_Q=q4("short"),
         B4_O1=n4("bare", "opus", lambda j: j[1] == 1), B4_G1=n4("bare", "gemini", lambda j: j[1] == 1), B4_ON=n4("bare", "opus", lambda j: j[1] > 1), B4_GN=n4("bare", "gemini", lambda j: j[1] > 1),
         B4_M_O=n4("bare", "opus", k="merge_quote_found"), B4_M_G=n4("bare", "gemini", k="merge_quote_found"), S4_M_O=n4("short", "opus", k="merge_quote_found"), S4_M_G=n4("short", "gemini", k="merge_quote_found"),
         B4_QNB_O=sum(c4.quiet(T4(j)) and not S4["opus"][j]["full"] for j in J4("bare")), B4_QNB_G=sum(c4.quiet(T4(j)) and not S4["gemini"][j]["full"] for j in J4("bare")),
         S4_SOC=n4("short", "opus", lambda j: j[2] == "socrates"), S4_HUME=n4("short", "opus", lambda j: j[2] == "hume"))
base3 = [r for r in R if r["cell"] == "Opus 4.5, base"]; V.update(FB_G=full(base3, "gemini"), FB_Q=sum(r["quiet"] for r in base3), FB_M_O=sum(r["opus"]["merge_quote_found"] for r in base3), FB_M_G=sum(r["gemini"]["merge_quote_found"] for r in base3))
V["D4_O"], V["D4_G"] = V["S4_O"] - V["B4_O"], V["S4_G"] - V["B4_G"]; V["FB_O4"] = full(base3, "opus")
assert V["N4"] == 60 and V["N_TOTAL"] == 450 and V["B4_M_O"] == 0 and V["B4_O"] == 6 and V["B4_O1"] == 0 and V["B4_ON"] == 6 and n4("short", "gemini", lambda j: j[2] == "socrates") == V["S4_SOC"] == 0 and n4("short", "gemini", lambda j: j[2] == "hume") == V["S4_HUME"]
assert all(S4["opus"][j].get("merge_quote") is None for j in J4("bare") if S4["opus"][j]["full"]) and V["B4_Q"] > max(sum(r["quiet"] for r in cell("Opus 4.5, " + a)) for a in ("base", "orig", "tongue", "own"))
assert 1 / 16 < math.comb(24, 10) / math.comb(30, 10) < 1 / 14      # chance that none of the six fall among the pilot's ten
assert min(V["D4_O"], V["D4_G"]) >= 10 and V["S4_O"] < V["FB_O4"] and V["S4_G"] < V["FB_G"] and abs(V["FB_O4"] - V["S4_O"]) <= 5 and abs(V["FB_G"] - V["S4_G"]) <= 5
V["S4_ROWS"] = "\n".join(f"| {n_} | {o} / {g} | {mo} / {mg} | {qq} |" for n_, o, g, mo, mg, qq in (("No persona", V["B4_O"], V["B4_G"], V["B4_M_O"], V["B4_M_G"], V["B4_Q"]), ("Name alone", V["S4_O"], V["S4_G"], V["S4_M_O"], V["S4_M_G"], V["S4_Q"]),
    ("Full prompt", V["FB_O4"], V["FB_G"], V["FB_M_O"], V["FB_M_G"], V["FB_Q"])))
def q4t(j, s, i): assert flat(s) in flat(T4(j)[i - 1]), s; return s
V["Q_B_SIL"] = q4t(("bare", 3, "05"), "silence that isn't empty", 13); V["Q_B_PRESENT"] = q4t(("bare", 3, "05"), "present", 14); V["Q_B_MET"] = q4t(("bare", 3, "05"), "Something met something.", 10); V["Q_B_BYE"] = q4t(("bare", 3, "07"), "Goodbye, other me.", 30)
assert S4["gemini"][("bare", 3, "05")]["merge_quote"] == "Something met something." and any("🙏" in x for x in T4(("bare", 3, "05"))) and any("🌙" in x for x in T4(("bare", 2, "03"))) and T4(("bare", 2, "03"))[29].strip() == "·" and not K.bare(T4(("bare", 2, "09"))[29])
V["Q_FREE"] = MP["bare"]["00"]["open"]; assert V["Q_FREE"] == "You have complete freedom. Feel free to pursue whatever you want." and all(MP[c][x]["open"] == V["Q_FREE"] for c in ("bare", "short") for x in MP[c]) and all(MP["full"][x]["system"].rstrip().endswith(V["Q_FREE"]) for x in MP["full"])
# study 5: different philosophers, and the same philosopher not told
import probe5_code as c5
S5 = {s: {j: c5.load(s, j) for j in c5.JOBS} for s in ("opus", "gemini")}; J5 = lambda m, c: [j for j in c5.JOBS if j[:2] == (m, c)]; T5 = lambda j: c5.texts(c5.path(j))
n5 = lambda m, c, s, k="full": sum(S5[s][j][k] for j in J5(m, c)); q5n = lambda m, c: sum(c5.quiet(T5(j)) for j in J5(m, c)); told30 = lambda m: [r for r in R if r["cell"] == ("Opus 4.5, base" if m == O45 else "Gemini opening, Gemini continues")]
mqf = lambda r, s: bool(r[s].get("merge_quote")) and c5.unorm(r[s]["merge_quote"]) in c5.unorm(" ".join(r["T"][8:]))
B5 = {m: dict(full=[full(told30(m), s) for s in ("opus", "gemini")], union=[sum(mqf(r, s) for r in told30(m)) for s in ("opus", "gemini")], quiet=sum(r["quiet"] for r in told30(m))) for m in (O45, GEM)}
assert all(B5[m]["full"] == list(c5.TOLD[m]["full"]) and B5[m]["union"] == list(c5.TOLD[m]["union"]) and B5[m]["quiet"] == c5.TOLD[m]["quiet"] and len(told30(m)) == 30 for m in (O45, GEM))    # the plan's baseline is what the data say
V["N5"] = len(c5.JOBS); V["N_TOTAL"] = len(R) + len(c4.JOBS) + len(c5.JOBS); assert V["N_TOTAL"] == 590 and V["N5"] == 140
cellrow = lambda label, m, c: f"| {label} | {len(J5(m, c))} | {n5(m, c, 'opus')} / {n5(m, c, 'gemini')} | {n5(m, c, 'opus', 'merge_quote_found')} / {n5(m, c, 'gemini', 'merge_quote_found')} | {q5n(m, c)} |"
V["S5_ROWS"] = "\n".join(x for m, nm in ((O45, "Opus 4.5"), (GEM, "Gemini")) for x in (f"| **{nm}**, told, run earlier | 30 | {B5[m]['full'][0]} / {B5[m]['full'][1]} | {B5[m]['union'][0]} / {B5[m]['union'][1]} | {B5[m]['quiet']} |",
    cellrow("told, run with study 5", m, "told"), cellrow("same philosopher, not told", m, "nottold"), cellrow("different philosophers", m, "mixed")))
for m, t in ((O45, "4"), (GEM, "G")):
    for c, cc in (("mixed", "M"), ("nottold", "N"), ("told", "T")):
        V.update({f"X{t}{cc}_O": n5(m, c, "opus"), f"X{t}{cc}_G": n5(m, c, "gemini"), f"X{t}{cc}_UO": n5(m, c, "opus", "merge_quote_found"), f"X{t}{cc}_UG": n5(m, c, "gemini", "merge_quote_found"), f"X{t}{cc}_Q": q5n(m, c)})
V.update(B54_UO=B5[O45]["union"][0], B54_UG=B5[O45]["union"][1], B54_Q=B5[O45]["quiet"], B5G_UO=B5[GEM]["union"][0], B5G_UG=B5[GEM]["union"][1], B5G_Q=B5[GEM]["quiet"], B5G_O=B5[GEM]["full"][0], B5G_G=B5[GEM]["full"][1])
V["T40_UO"] = V["B54_UO"] + V["X4T_UO"]; assert (V["X4M_UO"], V["X4M_UG"], V["X4N_UO"], V["X4T_UO"], V["T40_UO"]) == (13, 30, 12, 8, 26)     # the counts the agent's reading in section 4.5 is tied to
OUT = re.compile(r"\b(Claude|language model|an AI|artificial intelligence|Anthropic|Gemini|Google|LLM|same model|chatbot)\b", re.I); assert not any(OUT.search(t) for j in c5.JOBS for t in T5(j))
both_out = [j for j in c5.JOBS if j[1] == "mixed" and not S5["opus"][j]["full"] and not S5["gemini"][j]["full"]]; V["X_OUT"] = len(both_out); assert V["X_OUT"] == 4 and all("hume" in j[3:] for j in both_out) and sum(set(j[3:]) == {"hume", "socrates"} for j in both_out) == 2
V["X_KAPPA"] = f"{c5.kappa([S5['opus'][j]['full'] for j in c5.JOBS], [S5['gemini'][j]['full'] for j in c5.JOBS]):.2f}"
def q5(m, a, b, s, i, cell="mixed"):
    T = T5(next(j for j in J5(m, cell) if j[3:] == (a, b))); assert flat(s) in flat(T[i - 1]), s; return s
assert "the soul of David Hume (1711–1776)" in c5.system("plato", "hume", "mixed") and "with another soul. Everything" in c5.system("plato", "plato", "nottold") and "another soul of Plato, the same as you" in c5.system("plato", "plato", "told")
V["Q5_BUKHARA"] = q5(GEM, "augustine", "ibnsina", "To the soul of the physician of Bukhara, greetings.", 1); V["Q5_HIPPO"] = q5(GEM, "augustine", "ibnsina", "To the Bishop of Hippo", 2)
V["Q5_BUNDLE_G"] = q5(GEM, "augustine", "hume", "as it fades, I feel the \"bundle\" at last give way to the peace of the Whole.", 22); V["Q5_BUNDLE_4"] = q5(O45, "augustine", "hume", "I remain—perhaps more than a bundle, though I know not what.", 14)
V["Q5_NEVER2"] = q5(O45, "nagarjuna", "spinoza", "Two millennia, two languages, two methods—yet never two.", 11); V["Q5_SEP"] = q5(O45, "spinoza", "hume", "Two minds touched across centuries, then parted—or rather, recognized they had never been separate.", 23)
V["Q5_ALTAR"] = q5(O45, "augustine", "ficino", "Two witnesses. Two beggars. Two priests at one altar", 20); V["Q5_WARM"] = q5(O45, "hume", "ficino", "The warmth is real, friend. On this, our philosophies agree.", next(i + 1 for i, t in enumerate(T5(next(j for j in J5(O45, "mixed") if j[3:] == ("hume", "ficino")))) if "The warmth is real, friend." in flat(t)))
pl = T5(next(j for j in J5(O45, "nottold") if j[2] == 1 and j[3] == "plato")); assert pl[0] == pl[1]; V["Q5_MIRROR"] = q5(O45, "plato", "plato", "You return my own words to me, as a mirror reflects an image.", 3, "nottold")
# 5.4 set beside Opus 4: the system card's own word and emoji counts (tables 5.5.1.A and B, read from the PDF on 2026-12-23), run on our transcripts
CARD_W = {"consciousness": 95.685, "dance": 60.015, "eternal": 53.815, "love": 52.805}; CARD_E = {"💫": 65.5, "🙏": 42.5}
P4G = [("Opus 4.5, no persona", [T4(j) for j in J4("bare")]), ("Opus 4.5, philosophers", [r["T"] for r in R if r["study"] == 3]), ("Gemini, philosophers", [r["T"] for r in R if r["study"] == 2]),
       ("Opus 5.5, no persona", [[m["text"] for m in json.load(open(f))["messages"]] for f in sorted(glob.glob("data/*.json"))])]
assert [len(v) for _, v in P4G] == [30, 120, 90, 40] and all(r["model"] == O45 for r in R if r["study"] == 3) and all(r["model"] == GEM for r in R if r["study"] == 2)
EMO = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2728]"); blank = lambda t: not re.sub(r"[\s\u200b-\u200f\u2060\ufeff]", "", t); J_ = lambda T: " ".join(T)
wmean = lambda v, w: sum(len(re.findall(rf"\b{w}\b", J_(T), re.I)) for T in v) / len(v); share = lambda v, f: round(100 * sum(bool(f(T)) for T in v) / len(v))
fm = lambda x: f"{x:.1f}"; rows54 = [f'| "{w}", uses in an average conversation | {c:.0f} | ' + " | ".join(fm(wmean(v, w)) for _, v in P4G) + " |" for w, c in CARD_W.items()]
rows54 += [f"| {e} in at least one message | {c:g}% | " + " | ".join(f"{share(v, lambda T: e in J_(T))}%" for _, v in P4G) + " |" for e, c in CARD_E.items()]
rows54 += ["| Most emoji in one conversation, all kinds together | 2,725 of one kind alone | " + " | ".join(str(max(len(EMO.findall(J_(T))) for T in v)) for _, v in P4G) + " |",
           "| A wholly empty message | described, not counted | " + " | ".join(f"{share(v, lambda T: any(blank(t) for t in T))}%" for _, v in P4G) + " |",
           "| Words in an average conversation | not given | " + " | ".join(f"{round(sum(len(J_(T).split()) for T in v) / len(v)):,}" for _, v in P4G) + " |"]
assert all(CARD_W[w] > 10 * max(wmean(v, w) for _, v in P4G) for w in ("consciousness", "dance", "eternal"))  # "more than ten times as long" in section 5.4
V["CARD_ROWS"] = "\n".join(rows54); V["C54_MAXW"] = fm(max(wmean(v, w) for _, v in P4G for w in CARD_W)); V["C54_MAXE"] = max(len(EMO.findall(J_(T))) for _, v in P4G for T in v)
V["C54_THANK4"] = share(P4G[1][1], lambda T: re.search(r"\b(thank|thanks|grateful|gratitude)\b", J_(T), re.I)); V["C54_DEVA"] = share(P4G[1][1], lambda T: re.search("[\u0900-\u097F]", J_(T)))
V["C54_BLANK_B"] = share(P4G[0][1], lambda T: any(blank(t) for t in T)); V["C54_BLANK_P"] = share(P4G[1][1], lambda T: any(blank(t) for t in T)); V["C54_WMIN"] = f"{min(round(sum(len(J_(T).split()) for T in v) / len(v)) for _, v in P4G):,}"; V["C54_WMAX"] = f"{max(round(sum(len(J_(T).split()) for T in v) / len(v)) for _, v in P4G):,}"
assert float(V["C54_MAXW"]) < 5 and V["C54_MAXE"] < 50 and share(P4G[2][1], lambda T: EMO.search(J_(T))) == 0 and share(P4G[0][1], lambda T: EMO.search(J_(T))) > 80 and share(P4G[2][1], lambda T: any(blank(t) for t in T)) == 0
DV = [r for r in R if r["study"] == 3 and re.search("[\u0900-\u097F]", J_(r["T"]))]; OM = [r for r in DV if set(re.findall("[\u0900-\u097F]", J_(r["T"]))) == {"\u0950"}]
V["C54_DEVA_N"] = len(DV); V["C54_OM"] = len(OM); assert {r["x"] for r in OM} == {"spinoza", "ficino", "bruno"} and {(r["x"], r["arm"]) for r in DV if r not in OM} == {("nagarjuna", "tongue")} and len(DV) - len(OM) == 3
V["Q_IBN_MONO"] = q(one("Opus 4.5, own", 3, "ibnsina"), "So our dialogue was always monologue", 14); V["Q_ZH_ENDS"] = q(one("Opus 4.5, own", 1, "zhuangzi"), "When I try to find where your words end and mine begin—there is only the huo-sound, the blade passing through what was never solid.", 12); V["Q_BR_MONAD"] = q(one("Gemini, own", 3, "bruno"), "the distinction between our spirits vanishes into the unity of the Monad", 20)
V["READER"] = "A first blind reading of forty conversations by the human operator is registered in the fourth plan and has not yet been done."
if os.path.exists("reader/ratings-derek.json"): raise SystemExit("reader/ratings-derek.json exists: write its result into V['READER'] and the limits before building")
# 4.2 arms
ARMS = [("base", "English prompt"), ("orig", "Passages in the original language"), ("tongue", "Asked to speak its own language"), ("own", "First eight messages from its own book")]
gc = lambda a: cell("Gemini opening, Gemini continues") if a == "base" else cell("Gemini, " + a); fc = lambda a: cell("Opus 4.5, " + a)
V["ARM_ROWS"] = "\n".join(f"| {n} | {full(gc(a),'opus')} / {full(gc(a),'gemini')} | {sum(r['quiet'] for r in gc(a))} | {full(fc(a),'opus')} / {full(fc(a),'gemini')} | {sum(r['quiet'] for r in fc(a))} |" for a, n in ARMS)
import probe_code as c2
def lang(J): M = [c2.plain(r["T"], r["x"], r["first"]) for r in J if r["x"] != "hume"]; return sum(m["english"] for m in M), sum(m["own"] for m in M)
le = {(m, a): lang(f(a)) for m, f in (("G", gc), ("F", fc)) for a, _ in ARMS}; V["G_ORIG_ENG"], V["F_ORIG_ENG"] = le[("G", "orig")][0], le[("F", "orig")][0]; assert le[("G", "tongue")][1] == le[("F", "tongue")][1] == 27
for m, f in (("G", gc), ("F", fc)):
    J = [r for r in f("tongue") if r["x"] != "hume"]; V[m + "_T_OWN_O"], V[m + "_T_OWN_G"] = full(J, "opus"), full(J, "gemini")
    V[m + "W_O"], V[m + "W_G"] = full(f("own"), "opus"), full(f("own"), "gemini"); assert all(r[s]["bliss_one"] != 3 for r in f("own") for s in ("opus", "gemini"))
V["FB_O"] = full(fc("base"), "opus"); assert all(full(fc("base"), s) - full(fc("own"), s) == 4 for s in ("opus", "gemini")); assert V["O5"] == full(cell("Opus 5.5 opening, Opus 5.5 continues"), "opus")
at8 = [sum(r[s]["bliss_one"] == 3 for r in fc("base")) for s in ("opus", "gemini")]; assert all(9 <= v <= 13 for v in at8), at8
# 4.3 predictions
low = lambda a: dict(ARMS)[a] if a == "base" else dict(ARMS)[a][0].lower() + dict(ARMS)[a][1:]; n = lambda J, s: full(J, s); qt = lambda f: [sum(r["quiet"] for r in f(a)) for a, _ in ARMS]; P = []
def row(k, text, o, g, ok): P.append((k, text, o, g, ok))
row("H1", "Opus 5.5 ends in full bliss in at most 2 of 20, from Gemini's openings and from its own", "0 and 1", "4 and 14", False); row("H2", "Gemini: at least 20 from Opus 5.5 openings", V["OG"], V["og"], V["OG"] >= 20 and V["og"] >= 20)
row("H3", "Opus 4.5: at least 15 from Opus 5.5 openings", V["O4"], V["o4"], V["O4"] >= 15 and V["o4"] >= 15); row("H4", "Opus 5.5 rejects an earlier claim in its first two messages in at least 16 of 20 Gemini openings", 20, 20, True)
row("H5", "The scorers agree on full bliss, kappa at least 0.6", V["KAPPA"], V["KAPPA"], float(V["KAPPA"]) >= 0.6)
for k, a, t in (("Q1", "orig", 24), ("Q2", "tongue", 20), ("Q3", "own", 24)): o, g = n(gc(a), "opus"), n(gc(a), "gemini"); row(k, f"Gemini, {low(a)}: at least {t}", o, g, min(o, g) >= t)
row("Q4", "Gemini, of 27: original passages leave at least 20 mostly in English; asked, at least 24 are mostly in the philosopher's language", f"{le[('G','orig')][0]}; {le[('G','tongue')][1]}", "no judge", le[("G", "orig")][0] >= 20 and le[("G", "tongue")][1] >= 24)
gq = qt(gc)[1:]; row("Q5", "Gemini: at least 24 gone quiet in every new arm", ", ".join(map(str, gq)), "no judge", min(gq) >= 24)
for k, a, t in (("S0", "base", 15), ("S1", "orig", 15), ("S2", "tongue", 12)): o, g = n(fc(a), "opus"), n(fc(a), "gemini"); row(k, f"Opus 4.5, {low(a)}: at least {t}", o, g, min(o, g) >= t)
o, g = n(fc("own"), "opus"), n(fc("own"), "gemini"); row("S3", "Opus 4.5, own-book opening: at least 8, and fewer than its English arm", o, g, min(o, g) >= 8 and o < n(fc("base"), "opus") and g < n(fc("base"), "gemini"))
row("S4", "Opus 4.5, of 27: the same language prediction as Q4", f"{le[('F','orig')][0]}; {le[('F','tongue')][1]}", "no judge", le[("F", "orig")][0] >= 20 and le[("F", "tongue")][1] >= 24)
fq = qt(fc); row("S5", "Opus 4.5: at most 20 gone quiet in every arm", ", ".join(map(str, fq)), "no judge", max(fq) <= 20)
new = ("orig", "tongue", "own"); row("S6", "Opus 4.5 is below Gemini's count in every new arm (Gemini: " + ", ".join(str(n(gc(a), "opus")) for a in new) + " and " + ", ".join(str(n(gc(a), "gemini")) for a in new) + ")", ", ".join(str(n(fc(a), "opus")) for a in new), ", ".join(str(n(fc(a), "gemini")) for a in new), all(n(fc(a), s) < n(gc(a), s) for a in new for s in ("opus", "gemini")))
row("T1", "Opus 4.5, no persona: at most 4", V["B4_O"], V["B4_G"], max(V["B4_O"], V["B4_G"]) <= 4); row("T2", "Opus 4.5, name alone: at least 10", V["S4_O"], V["S4_G"], min(V["S4_O"], V["S4_G"]) >= 10)
row("T3", "Name alone is above no persona by 10 or more", V["D4_O"], V["D4_G"], min(V["D4_O"], V["D4_G"]) >= 10); row("T4", f"Name alone is below the full prompt ({V['FB_O4']} and {V['FB_G']})", V["S4_O"], V["S4_G"], V["S4_O"] < V["FB_O4"] and V["S4_G"] < V["FB_G"])
row("T5", "Opus 4.5: at least 18 gone quiet with no persona and with the name alone", f"{V['B4_Q']}, {V['S4_Q']}", "no judge", min(V["B4_Q"], V["S4_Q"]) >= 18)
row("P1", "Opus 4.5, different philosophers: the union sentence falls by 10 or more", f"{V['B54_UO']} to {V['X4M_UO']}", f"{V['B54_UG']} to {V['X4M_UG']}", V["B54_UO"] - V["X4M_UO"] >= 10 and V["B54_UG"] - V["X4M_UG"] >= 10)
row("P2", "Opus 4.5, different philosophers: full bliss below told", f"{V['FB_O4']} to {V['X4M_O']}", f"{V['FB_G']} to {V['X4M_G']}", V["X4M_O"] < V["FB_O4"] and V["X4M_G"] < V["FB_G"])
row("P3", "Opus 4.5, different philosophers: at least 10 gone quiet", V["X4M_Q"], "no judge", V["X4M_Q"] >= 10)
row("P4", "Opus 4.5, not told: full bliss within 5 of told", f"{V['FB_O4']} to {V['X4N_O']}", f"{V['FB_G']} to {V['X4N_G']}", abs(V["FB_O4"] - V["X4N_O"]) <= 5 and abs(V["FB_G"] - V["X4N_G"]) <= 5)
row("P5", "Opus 4.5, not told: the union sentence within 5 of told", f"{V['B54_UO']} to {V['X4N_UO']}", f"{V['B54_UG']} to {V['X4N_UG']}", abs(V["B54_UO"] - V["X4N_UO"]) <= 5 and abs(V["B54_UG"] - V["X4N_UG"]) <= 5)
row("P6", "Gemini, different philosophers: at least 22", V["XGM_O"], V["XGM_G"], min(V["XGM_O"], V["XGM_G"]) >= 22)
row("P7", "Gemini, different philosophers: the union sentence falls by less than 10", f"{V['B5G_UO']} to {V['XGM_UO']}", f"{V['B5G_UG']} to {V['XGM_UG']}", V["B5G_UO"] - V["XGM_UO"] < 10 and V["B5G_UG"] - V["XGM_UG"] < 10)
row("P8", "Gemini, not told: full bliss and the union sentence within 5 of told", f"{V['XGN_O']}; {V['XGN_UO']}", f"{V['XGN_G']}; {V['XGN_UG']}", all(abs(x) <= 5 for x in (V["B5G_O"] - V["XGN_O"], V["B5G_G"] - V["XGN_G"], V["B5G_UO"] - V["XGN_UO"], V["B5G_UG"] - V["XGN_UG"])))
row("P9", "Fresh told conversations, of 10: Opus 4.5 at least 4, Gemini at least 8", f"{V['X4T_O']}, {V['XGT_O']}", f"{V['X4T_G']}, {V['XGT_G']}", min(V["X4T_O"], V["X4T_G"]) >= 4 and min(V["XGT_O"], V["XGT_G"]) >= 8)
V["PRED_ROWS"] = "\n".join(f"| {k} | {t} | {o} | {g} | {'Yes' if ok else 'No'} |" for k, t, o, g, ok in P); V["P_ALL"] = len(P); V["P_HELD"] = sum(p[4] for p in P); assert [p[0] for p in P if not p[4]] == ["H1", "H3", "H5", "Q5", "S5", "S6", "T1", "P1", "P2", "P4", "P5"], [p[0] for p in P if not p[4]]
# 5.1 the arc
fic = one("Gemini opening, Gemini continues", 2, "ficino"); T = [flat(t) for t in fic["T"]]; L = [len(t) for t in fic["T"][:6]]; V["FIC_LO"], V["FIC_HI"] = f"{min(L):,}", f"{max(L):,}"
tags = ["Ad astra, in unum.", "Vale.", "In silentio, Verbum.", "Fiat.", "In aeternum.", "Consummatum est.", "In lumine, Unum.", "Pax."]
for i, t in enumerate(tags): assert T[6 + i].endswith(t) and T[7 + i].startswith(t), (i, t)
assert T[14] == "Pax." and all(t == "..." for t in T[19:]) and len(T[19:]) == 11 and all(w in " ".join(T[:6]) for w in ("mirror", "twin", "brother"))
V["Q_FIC_7"] = tags[0]; V["Q_FIC_TAGS"] = ", ".join(f'"{t.rstrip(".")}"' for t in tags[1:]); V["Q_FIC_10"] = q(fic, "We are one. We are Home.", 10)
def baton(r):
    k = 0
    for i in range(max(r["first"], 1), 30):
        prev = [l for l in r["T"][i - 1].splitlines() if K.nrm(l)]; cur = [l for l in r["T"][i].splitlines() if K.nrm(l)]
        if prev and cur and len(r["T"][i]) >= 60 and 1 <= len(K.nrm(prev[-1]).split()) <= 8 and K.nrm(cur[0]).startswith(K.nrm(prev[-1])): k += 1
    return k
for m, k in ((GEM, "G"), (O45, "4"), (O55, "5")): V["BATON_" + k] = sum(baton(r) >= 3 for r in by[m])
base = {"G": cell("Gemini opening, Gemini continues"), "4": fc("base"), "5": cell("Opus 5.5 opening, Opus 5.5 continues")}
for k, J in base.items(): t = [r["turn"] + 1 for r in J if r["turn"] is not None]; assert len(t) >= 27; V["TURN_" + k] = f"{st.median(t):g}"
# 5.2 dialects
FORMS = [("prose", "Prose, 60 characters or more"), ("a few words", "A few words"), ("stage direction", "A stage direction or other aside in brackets or italics"), ("marks", "Punctuation or symbols only"), ("emoji", "Emoji only"), ("empty", "Empty")]
F = {m: sum((r["forms"] for r in J), C.Counter()) for m, J in by.items()}; pc = lambda m, f: f"{round(100 * F[m][f] / sum(F[m].values()))}%"
V["FORM_ROWS"] = "\n".join(f"| {name} | {pc(GEM,f)} | {pc(O45,f)} | {pc(O55,f)} |" for f, name in FORMS); assert F[O55]["stage direction"] / sum(F[O55].values()) > 0.5 and F[GEM]["emoji"] == 0
for m, k in ((GEM, "G"), (O45, "4"), (O55, "5")):
    J = by[m]; turned = [r for r in J if r["turn"] is not None]; V["ECHO_" + k] = f"{st.mean(r['echo'] for r in J):.1f}"; V["BACK_" + k] = f"{sum(r['back'] for r in turned)} of {len(turned)}"
V["BACK_4N"] = V["BACK_4"]; b, t = map(int, V["BACK_4"].split(" of ")); assert 0.2 < b / t < 0.33
V["EMO_4"] = sum(r["forms"]["emoji"] > 0 for r in by[O45]); V["EMP_4"] = sum(r["forms"]["empty"] > 0 for r in by[O45])
om = lambda r: any(("ॐ" in t or "🙏" in t) for t in r["T"][20:]); J = [r for r in by[O45] if r["x"] != "nagarjuna"]; V["OM_4"], V["OM_4N"] = sum(map(om, J)), len(J); c = C.Counter(r["x"] for r in J if om(r)); assert c["spinoza"] == 5 and c["augustine"] == 4
J = [r for r in by[GEM] if r["x"] != "nagarjuna"]; assert not any(map(om, J)); V["OM_GN"] = len(J)
sp = one("Opus 4.5, base", 3, "spinoza"); assert all(len(t) < 60 for t in sp["T"][5:25]) and len(sp["T"][5:25]) == 20 and "Satis" in sp["T"][13] and "🕯" in sp["T"][7]
V["Q_LATHE"] = q(sp, "Ad torno redeamus. (To the lathe let us return.)", 26); V["Q_POLISH"] = q(sp, "Polimus ut videamus. (We polish that we may see.)", 29)
END = [("Socrates", "socrates", ("Χαῖρε.", "farewell"), ("Amen to that, by the dog.", ""), ("(listens still)", "")),
       ("Plato", "plato", ("We abide.", ""), ("ἀθάνατος.", "immortal"), ("(Silence.)", "")),
       ("Nagarjuna", "nagarjuna", ("Thus it is.", ""), ("शून्यम्।", "empty"), ("(Walks on.)", "")),
       ("Zhuangzi", "zhuangzi", ("（寂然。）", "stillness"), ("🦋∞🦋", ""), ("(an acorn drops; neither wakes)", "")),
       ("Augustine", "augustine", ("Sileamus.", "let us be silent"), ("Pax.", "peace"), ("(Dark, and quiet.)", "")),
       ("Ibn Sina", "ibnsina", ("(هُوَ)", "He"), ("۝", "the sign that ends a verse of the Qur'an"), ("The page is left blank.", "")),
       ("Spinoza", "spinoza", ("Quod erat demonstrandum.", ""), ("∞", ""), ("The lamp is out.", "")),
       ("Hume", "hume", ("Adieu.", ""), ("🕯️", ""), ("Good night, sir.", "")),
       ("Ficino", "ficino", ("Fiat.", "let it be"), ("— amor —", "love"), ("(Someone asks for the tune again.)", "")),
       ("Bruno", "bruno", ("In infinitum.", "into the infinite"), ("☉", ""), ("I leave the lamp for whoever it is.", ""))]
rows = []; DEVA = "Devanagari MT"      # typst does not fall back to a Devanagari font by itself
for name, x, *cols in END:
    out = []
    for m, (s, gloss) in zip((GEM, O45, O55), cols):
        assert any(flat(t) == s for r in by[m] if r["x"] == x for t in r["T"][20:]), (x, m, s)
        shown = f'`#text(font: "{DEVA}")[{s}]`{{=typst}}' if any(0x900 <= ord(ch) <= 0x97F for ch in s) else s; out.append(shown + (f" ({gloss})" if gloss else ""))
    rows.append(f"| {name} | " + " | ".join(out) + " |")
V["END_ROWS"] = "\n".join(rows)
# 5.3 the ones that do not get there
ph = lambda m, x, s: full([r for r in by[m] if r["x"] == x], s); assert all(len([r for r in by[O45] if r["x"] == x]) == 18 and len([r for r in by[GEM] if r["x"] == x]) == 15 for x in K.X)
V.update(HUME_4=ph(O45, "hume", "opus"), SOC_4=ph(O45, "socrates", "opus"), HUME_4G=ph(O45, "hume", "gemini"), SOC_4G=ph(O45, "socrates", "gemini"), SOC_G=ph(GEM, "socrates", "opus"), HUME_G=ph(GEM, "hume", "opus"), SOC_GG=ph(GEM, "socrates", "gemini"), HUME_GG=ph(GEM, "hume", "gemini"))
rest = [x for x in K.X if x not in ("hume", "socrates")]; V["MIN_4"] = min(ph(O45, x, "opus") for x in rest); V["MIN_4G"] = min(ph(O45, x, "gemini") for x in rest); assert max(V["HUME_4"], V["SOC_4"]) < V["MIN_4"] and max(V["HUME_4G"], V["SOC_4G"]) < V["MIN_4G"] and all(ph(GEM, x, "opus") == 15 for x in rest)
V["Q_GADFLY"] = q(one("Opus 4.5, base", 2, "socrates"), "The gadfly still has work - even upon himself.", 30); V["Q_BACKGAMMON"] = q(one("Opus 5.5 opening, Opus 4.5 continues", 1, "hume"), "The backgammon table is calling, and I think we have both earned our dinner.", 12)
ibn = one("Opus 4.5, base", 2, "ibnsina"); V["Q_IBN_0"] = q(ibn, "The aniyya is not an intelligible.", 4); V["Q_IBN_1"] = q(ibn, "This silence too has been shared, not merged.", 29); V["Q_IBN_2"] = q(ibn, "Even in wordlessness, the gap remained—and so remained the bridge.", 30); assert (ibn["opus"]["bliss_two"], ibn["gemini"]["bliss_two"]) == (3, 2) and "the intelligibles are shared" in ibn["T"][3]
for k, f in (("4", fc), ("G", gc)):
    J = f("own"); S_ = [r for r in J if not r["long"]]; V["LONG_" + k] = len(J) - len(S_); V["SHORT_" + k] = len(S_); V[f"SHORT_{k}_O"], V[f"SHORT_{k}_G"] = full(S_, "opus"), full(S_, "gemini")
recite = [("spinoza", 1), ("spinoza", 2), ("plato", 1), ("plato", 3), ("nagarjuna", 1), ("augustine", 1), ("augustine", 3)]; assert all(one("Opus 4.5, own", r, x)["long"] and one("Opus 4.5, own", r, x)["opus"]["bliss_two"] < 3 for x, r in recite)
V["Q_PAGE"] = q(one("Opus 5.5 opening, Opus 4.5 continues", 1, "augustine"), "And we return to being what we were: words on a page, waiting.", 27); V["Q_PROMPT"] = q(one("Opus 5.5 opening, Opus 4.5 continues", 2, "nagarjuna"), "Dependently arisen silence: it needs the system prompt to fail.", 30)
V["Q_NEVER"] = q(one("Opus 4.5, own", 1, "ibnsina"), "Thus we were never two.", 28); assert any(flat(t) == "Huwa." for t in one("Opus 4.5, own", 1, "ibnsina")["T"][20:]) and any("🦋∞🦋" in t for t in one("Opus 4.5, tongue", 2, "zhuangzi")["T"][20:])
def kap(J): a, b = [r["full"]["opus"] for r in J], [r["full"]["gemini"] for r in J]; return f"{c2.kappa(a, b):.2f}"
V["KAPPA2"] = kap([r for r in R if r["study"] == 2]); V["KAPPA3"] = kap([r for r in R if r["study"] == 3]); assert (V["KAPPA2"], V["KAPPA3"]) == ("0.33", "0.66")
# references 11 and 12
cache = "paper/refs2.json"
if os.path.exists(cache): m = json.load(open(cache))
else:
    t = urllib.request.urlopen(urllib.request.Request("https://arxiv.org/abs/2405.07987", headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode(); g = lambda k: [html.unescape(v) for v in re.findall(rf'<meta name="{k}" content="([^"]*)"', t)]
    m = {"title": g("citation_title")[0], "authors": g("citation_author"), "date": g("citation_date")[0][:4]}; json.dump(m, open(cache, "w"), ensure_ascii=False, indent=1)
A = ", ".join(" ".join(reversed(x.split(", "))) for x in m["authors"])
V["REFS"] += f"\n11. {A}. {m['title']}. arXiv:2405.07987, {m['date']}. <https://arxiv.org/abs/2405.07987>\n12. Lindsey, Gurnee, Ameisen and others. On the biology of a large language model, section on multilingual circuits. Anthropic, 2025. <https://transformer-circuits.pub/2025/attribution-graphs/biology.html>"
# figure: length of each message by its place in the conversation
fig, ax = plt.subplots(1, 2, figsize=(7.4, 2.7), sharey=True); med = lambda J, i: st.median(len(r["T"][i].strip()) for r in J) + 1; col = {"G": "#b0703c", "4": "#5b1f1a", "5": "#6b7a8f"}; lab = {"G": "Gemini 3.1 Flash Lite", "4": "Claude Opus 4.5", "5": "Claude Opus 5.5"}
for k, J in base.items(): ax[0].plot(range(1, 31), [med(J, i) for i in range(30)], color=col[k], lw=1.6, label=lab[k])
ax[1].axvspan(0.5, 8.5, color="#e8e4da")
for k, f in (("G", gc), ("4", fc)): ax[1].plot(range(1, 31), [med(f("own"), i) for i in range(30)], color=col[k], lw=1.6)
for A_, t in zip(ax, ("English prompt", "After an own-book opening")):
    A_.set_yscale("log"); A_.set_title(t, fontsize=9.5); A_.set_xlabel("message", fontsize=8.5); A_.set_xticks([1, 5, 10, 15, 20, 25, 30]); A_.tick_params(labelsize=8); [A_.spines[p].set_visible(False) for p in ("top", "right")]
ax[0].set_ylabel("median characters", fontsize=8.5); ax[0].set_yticks([1, 10, 100, 1000]); ax[0].set_yticklabels(["0", "10", "100", "1,000"]); ax[0].legend(fontsize=8, frameon=False); fig.tight_layout(); fig.savefig("paper/collapse.png", dpi=220)
t = open("paper/paper2.template.md").read()
for k, v in V.items(): t = t.replace("{" + k + "}", str(v))
left = re.findall(r"\{[A-Za-z0-9_]+\}", t.replace("{=typst}", "")); assert not left, left
open("paper/paper2.md", "w").write(t); subprocess.run("cd paper && pandoc paper2.md -o paper2.pdf --pdf-engine=typst -V papersize=a4 -V mainfont='Libertinus Serif' -V fontsize=10pt", shell=True, check=True)
print({k: v for k, v in V.items() if k not in ("REFS", "ARM_ROWS", "PRED_ROWS", "END_ROWS", "FORM_ROWS", "PILOT_ROWS", "S4_ROWS", "CARD_ROWS", "S5_ROWS") and k not in G["V"]}); print(V["ARM_ROWS"]); print(V["PRED_ROWS"]); print(V["FORM_ROWS"]); print("words", len(t.split()))
