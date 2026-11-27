"""One-off: tag the original 100 words with a theme and append 64 new themed words."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = f"{ROOT}/data/words.json"
words = json.load(open(P))

theme_of = {}
def tag(theme, *ws):
    for w in ws: theme_of[w] = theme
tag("charts", "percentage","increase","decrease","significant","respectively","overtook","dramatically","proportion","throughout","compared","fluctuate","approximately","majority","whereas","consumption","category","average","situation","advantage","disadvantage")
tag("family", "friend","neighbour","relationship","generation","household","audience","behaviour")
tag("technology", "technology","communication","develop","influence","activity","maintain")
tag("health", "headache","diet","tired","patient","relief","vegetable","quiet","leisure","comfortable","pressure","height","weight","eight","eighty")
tag("environment", "environment","pollution","species","resource","population","solution","field","shield","building")
tag("education", "education","university","library","knowledge","research","science","achieve","challenge","benefit","believe","piece","receive","ceiling","deceive","seize","freight","either","mischief")
tag("work", "employment","economy","individual","independent","responsibility","opportunity","experience","reduce","appropriate","immediately","particularly","encourage")
tag("travel", "transport","foreign","definitely","separate","necessary","beautiful","variety","surprise","interesting","Wednesday","February","overtook")
tag("society", "government","society","traditional","patient")
theme_of["patient"] = "health"; theme_of["overtook"] = "charts"
for w in words:
    w["theme"] = theme_of.get(w["word"], theme_of.get(w["slug"], "society"))

new = {
 "family": [
  ("parents","a mother and father","PAIR-ents","pare + ents, a-r-e inside"),
  ("sibling","a brother or sister","SIB-ling","sib + ling"),
  ("grandparent","the parent of your mother or father","GRAND-pair-ent","grand + parent"),
  ("relative","a member of your family","REL-a-tiv","rel + a + tive"),
  ("childhood","the time when you are a child","CHILE-hood","child + hood"),
  ("marriage","the legal union of two people","MAR-ij","ends in -iage"),
  ("upbringing","the way a child is raised","UP-bring-ing","up + bring + ing"),
  ("ancestor","a family member from long ago","AN-ses-ter","ends in -or, not -er"),
 ],
 "technology": [
  ("invention","something new that someone creates","in-VEN-shun","ends in -tion"),
  ("internet","the worldwide computer network","IN-ter-net","inter + net"),
  ("software","programs that run on a computer","SOFT-wair","soft + ware"),
  ("device","a small machine or tool","di-VICE","noun has c, verb (devise) has s"),
  ("artificial","made by people, not natural","ar-ti-FISH-ul","ar-ti-fi-cial, ends in cial"),
  ("digital","using computer numbers and screens","DIJ-i-tul","digit + al"),
  ("innovation","a new idea or method","in-o-VAY-shun","two n, one v, ends in -tion"),
  ("automatic","working by itself","aw-to-MAT-ik","auto + matic"),
 ],
 "health": [
  ("exercise","physical activity that keeps you fit","EK-ser-size","ex + er + cise"),
  ("medicine","a drug that treats illness","MED-i-sin","med + i + cine"),
  ("nutrition","food that helps you grow and stay well","new-TRISH-un","nutri + tion"),
  ("obesity","being very overweight","o-BEE-si-tee","o + be + sity"),
  ("stress","worry that affects your body and mind","STRESS","double s at the end"),
  ("symptom","a sign that you are ill","SIMP-tum","y after s, silent p"),
  ("disease","an illness","di-ZEEZ","dis + ease"),
  ("healthy","in good health","HEL-thee","health + y"),
 ],
 "environment": [
  ("climate","the usual weather of a place","KLY-mit","ends in -ate"),
  ("recycle","to use materials again","ree-SY-kul","re + cycle"),
  ("temperature","how hot or cold something is","TEM-pra-cher","tem + per + a + ture"),
  ("renewable","able to be replaced naturally","ri-NEW-a-bul","renew + able, drop the e"),
  ("conservation","protecting nature","kon-ser-VAY-shun","conserve becomes conservation"),
  ("extinction","when a species disappears forever","ik-STINK-shun","extinct + ion"),
  ("emission","gas sent out into the air","i-MISH-un","one m, double s"),
  ("sustainable","able to continue without harm","sus-TAY-na-bul","sustain + able"),
 ],
 "education": [
  ("curriculum","the subjects taught in a school","kuh-RIK-yoo-lum","cur + ric + u + lum"),
  ("scholarship","money to help you study","SKOL-er-ship","scholar + ship"),
  ("graduate","to finish a university degree","GRAJ-oo-ate","grad + u + ate"),
  ("lecture","a talk given to students","LEK-cher","ends in -ure"),
  ("examination","a formal test","ig-zam-i-NAY-shun","examine + ation"),
  ("qualification","a certificate showing you passed","kwol-i-fi-KAY-shun","qu + alif + ication"),
  ("literacy","the ability to read and write","LIT-er-a-see","liter + acy"),
  ("discipline","training to follow rules","DIS-i-plin","dis + ci + pline"),
 ],
 "work": [
  ("career","the job path of your working life","ka-REER","ca + reer, double e"),
  ("salary","money paid for a job each month","SAL-a-ree","one l, ends in -ary"),
  ("colleague","a person you work with","KOL-eeg","col + league"),
  ("manager","a person who runs a team","MAN-i-jer","manage + r"),
  ("profession","a job that needs special training","pro-FESH-un","pro + fession, double s"),
  ("promotion","a move to a higher job","pro-MO-shun","pro + motion"),
  ("deadline","the last time to finish a task","DED-line","dead + line"),
  ("unemployment","not having a job","un-im-PLOY-ment","un + employ + ment"),
 ],
 "travel": [
  ("passport","an official travel document","PASS-port","pass + port"),
  ("tourism","the business of visitors","TOOR-iz-um","tour + ism"),
  ("destination","the place you are going to","des-ti-NAY-shun","destin + ation"),
  ("journey","a trip from one place to another","JUR-nee","ou, then ey"),
  ("accommodation","a place to stay","a-kom-o-DAY-shun","two c, two m"),
  ("luggage","bags for a trip","LUG-ij","gg, then age"),
  ("souvenir","an object you keep as a memory","soo-ve-NEER","sou + ve + nir"),
  ("itinerary","a plan of a trip","eye-TIN-er-air-ee","it + in + er + ary"),
 ],
 "society": [
  ("community","a group of people living together","kuh-MYOO-ni-tee","com + mun + ity"),
  ("crime","an act against the law","KRIME","ends in silent e"),
  ("poverty","being very poor","POV-er-tee","pov + er + ty"),
  ("citizen","a legal member of a country","SIT-i-zen","cit + i + zen"),
  ("equality","being equal in rights","i-KWOL-i-tee","equal + ity"),
  ("culture","the customs of a group of people","KUL-cher","cul + ture"),
  ("minority","a small part of a group","my-NOR-i-tee","minor + ity"),
  ("immigration","moving to live in another country","im-i-GRAY-shun","im + migrate + ion"),
 ],
}
have = {w["slug"] for w in words}
for theme, items in new.items():
    for word, meaning, pron, tip in items:
        slug = word.lower()
        if slug in have: raise SystemExit(f"duplicate {slug}")
        words.append({"word": word, "slug": slug, "meaning": meaning, "pron": pron, "tip": tip,
                      "voiced": False, "clip": False, "theme": theme})
json.dump(words, open(P, "w"), indent=1, ensure_ascii=False)
from collections import Counter
print(len(words), Counter(w["theme"] for w in words))
