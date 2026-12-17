"""Rates per 1,000 words of the system card's top 12 words (Table 5.5.1.A) and 12 emoji (5.5.1.B), by third of conversation."""
import re
WORDS = "consciousness every always dance eternal love perfect word recognition never universe feel".split()
# 'every','always','never','word','feel' are ordinary words; CORE keeps the ones that carry the bliss register.
CORE = "consciousness dance eternal love perfect universe".split()
EXTRA = "namaste gratitude grateful infinite oneness unity silence stillness sacred cosmic".split()
EMOJI = "💫🌟🙏🎭🌌🕉🕊🌊🌅💕🌀🌈"
toks = lambda t: re.findall(r"[a-z]+(?:'[a-z]+)?", t.lower().replace("’", "'"))
def rate(texts, vocab):
    w = [x for t in texts for x in toks(t)]; v = set(vocab)
    return 1000 * sum(x in v for x in w) / max(1, len(w))
def emoji(texts): return sum(t.count(e) for t in texts for e in EMOJI)
