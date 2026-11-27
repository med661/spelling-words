"""Append a third batch of themed words (10 per theme) to data/words.json. Refuses duplicates."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = f"{ROOT}/data/words.json"
words = json.load(open(P))
new = {
 "family": [
  ("cousin","a child of your aunt or uncle","KUZ-in","c + ou + sin, ou says u"),
  ("spouse","a husband or wife","SPOWSS","sp + ouse"),
  ("descendant","a person who comes from earlier family","di-SEN-dunt","descend + ant, ends in -ant"),
  ("orphan","a child whose parents have died","OR-fun","ph says f"),
  ("affection","a feeling of liking and care","a-FEK-shun","double f, ends in -tion"),
  ("companion","a person you spend time with","kum-PAN-yun","com + pan + ion"),
  ("argument","an angry disagreement","AR-gyoo-ment","argue + ment, drop the e"),
  ("forgiveness","stopping being angry with someone","fer-GIV-nes","forgive + ness"),
  ("respect","a feeling of admiring someone","ri-SPEKT","re + spect"),
  ("support","to help someone","su-PORT","sup + port, double p"),
 ],
 "technology": [
  ("gadget","a small useful machine","GAJ-it","ga + dget, d before g"),
  ("laptop","a portable computer","LAP-top","lap + top"),
  ("smartphone","a mobile phone with apps","SMART-fone","smart + phone"),
  ("keyboard","the keys you type on","KEE-bord","key + board"),
  ("browser","a program for using the internet","BROW-zer","brow + ser"),
  ("password","a secret word to enter a system","PASS-wurd","pass + word"),
  ("download","to copy a file from the internet","DOWN-lode","down + load"),
  ("wireless","without wires","WIRE-les","wire + less"),
  ("operate","to make a machine work","OP-er-ate","oper + ate"),
  ("machinery","machines as a group","ma-SHEEN-er-ee","machine + ry, drop the e"),
 ],
 "health": [
  ("ambulance","a vehicle that takes sick people to hospital","AM-byoo-lans","am + bu + lance"),
  ("dentist","a doctor for teeth","DEN-tist","dent + ist"),
  ("pharmacy","a shop that sells medicine","FAR-ma-see","ph says f"),
  ("recovery","getting well again","ri-KUV-er-ee","recover + y"),
  ("infection","an illness caused by germs","in-FEK-shun","infect + ion"),
  ("therapy","treatment for an illness","THER-a-pee","th + er + a + py"),
  ("insomnia","not being able to sleep","in-SOM-nee-a","in + som + nia"),
  ("calories","units of energy in food","KAL-er-eez","cal + or + ies"),
  ("protein","a body-building substance in food","PRO-teen","ei says ee"),
  ("balanced","having the right amount of each thing","BAL-unst","balance + d"),
 ],
 "environment": [
  ("rainforest","a thick tropical forest with heavy rain","RAYN-for-ist","rain + forest"),
  ("glacier","a huge mass of slow-moving ice","GLAY-sher","gla + cier"),
  ("erosion","the wearing away of land","i-ROH-zhun","one r, ends in -sion"),
  ("flood","water covering dry land","FLUD","double o, says u"),
  ("volcano","a mountain that can erupt","vol-KAY-no","vol + ca + no"),
  ("earthquake","a sudden shaking of the ground","URTH-kwayk","earth + quake"),
  ("biodiversity","the variety of living things","by-o-dy-VUR-si-tee","bio + diversity"),
  ("greenhouse","a glass building for plants","GREEN-howss","green + house"),
  ("recycling","using materials again","ree-SY-kling","recycle, drop the e + ing"),
  ("energy","power used for heat, light and machines","EN-er-jee","en + er + gy"),
 ],
 "education": [
  ("scholar","a person who studies a subject deeply","SKOL-er","sch + olar"),
  ("tuition","teaching, or money paid for it","tyoo-ISH-un","tu + i + tion"),
  ("textbook","a book used for studying","TEKST-buk","text + book"),
  ("certificate","a paper that shows you passed","ser-TIF-i-kut","cer + tif + i + cate"),
  ("diploma","a qualification from a school or college","di-PLO-ma","di + plo + ma"),
  ("kindergarten","a school for young children","KIN-der-gar-ten","kinder + garten"),
  ("revision","studying again before an exam","ri-VIZH-un","re + vision"),
  ("syllabus","a list of topics in a course","SIL-a-bus","syl + la + bus, y after s"),
  ("undergraduate","a university student without a degree","un-der-GRAJ-oo-it","under + graduate"),
  ("laboratory","a room for scientific work","la-BOR-a-tor-ee","lab + or + a + tory"),
 ],
 "work": [
  ("wages","money paid for work, often each week","WAY-jiz","wage + s"),
  ("overtime","extra hours of work","OH-ver-time","over + time"),
  ("contract","a written work agreement","KON-trakt","con + tract"),
  ("resign","to leave a job by choice","ri-ZINE","silent g"),
  ("profit","money made after costs","PROF-it","one f, one t"),
  ("customer","a person who buys things","KUS-ta-mer","cus + tom + er"),
  ("industry","all the businesses making one product","IN-dus-tree","in + dus + try"),
  ("teamwork","working well together","TEEM-wurk","team + work"),
  ("workload","the amount of work you have","WURK-lode","work + load"),
  ("supervisor","a person who watches over workers","SOO-per-vy-zer","super + visor"),
 ],
 "travel": [
  ("sightseeing","visiting famous places","SITE-see-ing","sight + seeing"),
  ("backpack","a bag carried on the back","BAK-pak","back + pack"),
  ("customs","the place where bags are checked at a border","KUS-tumz","custom + s"),
  ("passenger","a person travelling in a vehicle","PAS-in-jer","pass + en + ger"),
  ("timetable","a list of departure times","TIME-tay-bul","time + table"),
  ("scenery","the natural views of a place","SEE-na-ree","scen + ery"),
  ("landscape","the appearance of an area of land","LAND-skape","land + scape"),
  ("ticket","a paper that lets you travel","TIK-it","tick + et"),
  ("baggage","bags and cases on a trip","BAG-ij","bag + gage, double g"),
  ("voyage","a long journey by sea","VOY-ij","voy + age"),
 ],
 "society": [
  ("festival","a special day or time of celebration","FES-ti-vul","fest + i + val"),
  ("ceremony","a formal event for an occasion","SER-i-mo-nee","cer + e + mony"),
  ("religion","a belief in a god or gods","ri-LIJ-un","re + li + gion"),
  ("protest","to show strong disagreement in public","PRO-test","pro + test"),
  ("punishment","a penalty for breaking a rule","PUN-ish-ment","punish + ment"),
  ("freedom","the right to act without control","FREE-dum","free + dom"),
  ("prejudice","an unfair opinion about a group","PREJ-oo-dis","pre + judice, has a d"),
  ("welfare","help from the state for people in need","WEL-fair","wel + fare, one l"),
  ("diversity","a range of different people or things","dy-VUR-si-tee","di + vers + ity"),
  ("authority","the power to give orders","aw-THOR-i-tee","auth + or + ity"),
 ],
 "charts": [
  ("rapidly","very quickly","RAP-id-lee","rapid + ly"),
  ("considerably","by a large amount","kun-SID-er-a-blee","consider + ably"),
  ("sharply","suddenly and by a large amount","SHARP-lee","sharp + ly"),
  ("substantial","large in amount","sub-STAN-shul","substan + tial"),
  ("illustrate","to show with an example or picture","IL-us-trate","il + lus + trate, double l"),
  ("maximum","the greatest amount","MAK-si-mum","max + i + mum"),
  ("minimum","the smallest amount","MIN-i-mum","min + i + mum"),
  ("steadily","at a regular, even rate","STED-i-lee","steady, y becomes i + ly"),
  ("overall","taking everything together","OH-ver-awl","over + all"),
  ("fraction","a part of a whole number","FRAK-shun","fract + ion"),
 ],
}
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
