"""Append the Band 6.5 Essentials theme to data/words.json. Refuses duplicates."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = f"{ROOT}/data/words.json"
words = json.load(open(P))
new = {"band65": [
  ("however","used to show contrast","how-EV-er","how + ever"),
  ("nevertheless","in spite of that","nev-er-the-LES","never + the + less, joined"),
  ("although","even though","awl-THOH","al + though, one l"),
  ("moreover","used to add a stronger point","mor-OH-ver","more + over"),
  ("furthermore","in addition","FUR-ther-mor","further + more"),
  ("consequently","as a result","KON-si-kwent-lee","conse + quent + ly"),
  ("therefore","for that reason","THAIR-for","there + fore"),
  ("meanwhile","at the same time","MEEN-wile","mean + while"),
  ("otherwise","if not","UH-ther-wize","other + wise"),
  ("despite","without being affected by","di-SPITE","de + spite"),
  ("argue","to give reasons for or against","AR-gyoo","ends in -ue"),
  ("claim","to say something is true","KLAYM","cl + aim"),
  ("suggest","to put forward an idea","sug-JEST","sug + gest, double g"),
  ("assume","to accept something without proof","a-SOOM","double s"),
  ("conclude","to decide after thinking","kon-KLOOD","con + clude"),
  ("perspective","a way of thinking about something","per-SPEK-tiv","per + spec + tive"),
  ("essential","absolutely necessary","i-SEN-shul","ess + en + tial, double s"),
  ("beneficial","good or helpful","ben-i-FISH-ul","bene + fi + cial"),
  ("controversial","causing public disagreement","kon-tro-VUR-shul","contro + vers + ial"),
  ("crucial","extremely important","KROO-shul","cru + cial"),
  ("impact","a strong effect","IM-pakt","im + pact"),
  ("issue","an important topic or problem","ISH-oo","double s, ends in -ue"),
  ("awareness","knowing that something exists","a-WAIR-nes","aware + ness"),
  ("measure","an action taken to achieve something","MEZH-er","meas + ure"),
  ("threat","a danger to something","THRET","thr + eat, ea says e"),
  ("factor","one of the causes of a result","FAK-ter","fact + or"),
  ("decision","a choice you make","di-SIZH-un","decide + sion"),
  ("priority","something that is most important","pry-OR-i-tee","prior + ity"),
  ("consequence","a result of an action","KON-si-kwens","con + se + quence"),
  ("concern","a worry or a matter of importance","kon-SURN","con + cern"),
  ("improvement","a change that makes something better","im-PROOV-ment","improve + ment, keep the e"),
  ("achievement","something done successfully","a-CHEEV-ment","achieve + ment, keep the e"),
  ("requirement","something that is needed","ri-KWIRE-ment","require + ment, keep the e"),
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
