"""Append the government theme (and retag 4 existing words) to data/words.json. Refuses duplicates."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = f"{ROOT}/data/words.json"
words = json.load(open(P))
RETAG = ["government", "democracy", "election", "authority"]
for w in words:
    if w["slug"] in RETAG: w["theme"] = "government"
new = {"government": [
  ("parliament","a group of people who make a country's laws","PAR-la-ment","par + lia + ment"),
  ("politician","a person who works in politics","pol-i-TISH-un","politic + ian"),
  ("policy","a plan of action by a government","POL-i-see","pol + i + cy"),
  ("minister","a senior member of a government","MIN-i-ster","min + is + ter"),
  ("president","the leader of a republic","PREZ-i-dent","pres + i + dent"),
  ("constitution","the basic laws of a country","kon-sti-TYOO-shun","con + sti + tution"),
  ("legislation","laws made by a government","lej-is-LAY-shun","legis + lation"),
  ("campaign","a planned effort to win votes or support","kam-PAYN","silent g: cam + paign"),
  ("candidate","a person who stands in an election","KAN-di-dayt","can + di + date"),
  ("taxation","the system of collecting taxes","tak-SAY-shun","tax + ation"),
  ("corruption","dishonest behaviour by powerful people","ko-RUP-shun","cor + rup + tion, double r"),
  ("reform","a change to improve a system","ri-FORM","re + form"),
]}
have = {w["slug"] for w in words}
added = 0
for theme, items in new.items():
    for word, meaning, pron, tip in items:
        slug = word.lower()
        if slug in have: raise SystemExit(f"duplicate {slug}")
        have.add(slug); added += 1
        words.append({"word": word, "slug": slug, "meaning": meaning, "pron": pron, "tip": tip,
                      "voiced": False, "clip": False, "theme": theme})
json.dump(words, open(P, "w"), indent=1, ensure_ascii=False)
print("added", added, "total", len(words))
