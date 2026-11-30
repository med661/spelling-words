"""Create the "vowels" (A / E / I words) theme: retag the voiced A/E/I trouble words
and add more words whose spelling hinges on a, e or i. Skips existing slugs."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = f"{ROOT}/data/words.json"
words = json.load(open(P))
for w in words:
    if w["voiced"] and w["slug"] != "eighty":
        w["theme"] = "vowels"

new = [
 # ie / ei
 ("relieve","to make pain or worry less","ri-LEEV","i before e: rel + ieve","This medicine will relieve the pain."),
 ("retrieve","to get something back","ri-TREEV","i before e: ret + rieve","The software can retrieve deleted files."),
 ("niece","your brother's or sister's daughter","NEESS","i before e: n + iece","My niece starts school in September."),
 ("thief","a person who steals","THEEF","i before e: th + ief; plural is thieves","The thief ran out of the shop."),
 ("chief","the most important","CHEEF","i before e: ch + ief","Pollution is the chief cause of the problem."),
 ("brief","short","BREEF","i before e: br + ief","Give a brief answer in Part 1 of the speaking test."),
 ("grief","deep sadness","GREEF","i before e: gr + ief","She felt great grief after the loss."),
 ("yield","to produce, or to give way","YEELD","i before e: y + ield","New methods increase the yield of each crop."),
 ("siege","a long attack on a place","SEEJ","i before e: s + iege","The town survived a siege of three months."),
 ("weird","strange","WEERD","an exception: e before i","The weird noise woke everyone up."),
 ("protein","a body-building nutrient in food","PRO-teen","e before i: prot + ein","Fish is a good source of protein."),
 ("caffeine","a stimulant found in coffee","KAF-een","e before i: caff + eine","Too much caffeine can affect your sleep."),
 ("sovereign","having complete power in a country","SOV-rin","e before i: sover + eign, silent g","A sovereign state makes its own laws."),
 ("reign","the time a king or queen rules","RAYN","e before i: r + eign, silent g","The reign of the queen lasted seventy years."),
 ("vein","a tube that carries blood to the heart","VAYN","e before i: v + ein","Blood returns to the heart through a vein."),
 ("beige","a pale brown colour","BAYZH","e before i: b + eige","She wore a beige coat."),
 ("neither","not one and not the other","NEE-ther","e before i: n + either","Neither answer was correct."),
 ("conscience","your sense of right and wrong","KON-shens","con + science: ends in -ence","His conscience told him to tell the truth."),
 # -ance / -ence
 ("importance","the quality of being important","im-POR-tans","important + ance: ends in -ance","Teachers stress the importance of reading."),
 ("difference","the way two things are not the same","DIF-rens","diff + er + ence: ends in -ence","There is a big difference between the two charts."),
 ("independence","freedom from control by others","in-di-PEN-dens","in + depend + ence: ends in -ence","Young people value their independence."),
 ("experience","knowledge gained by doing something","ik-SPEER-ee-ens","ex + per + i + ence: ends in -ence","She has five years of teaching experience."),
 ("existence","the state of being real","ig-ZIS-tens","exist + ence: ends in -ence","Few people knew of its existence."),
 ("absence","a time when someone is not there","AB-sens","ab + sence: ends in -ence","His absence from class was noticed."),
 ("evidence","facts that show something is true","EV-i-dens","evid + ence: ends in -ence","The evidence supports this view."),
 ("audience","people who watch or listen","AW-dee-ens","aud + i + ence: ends in -ence","The audience clapped for a full minute."),
 ("confidence","a belief in your own ability","KON-fi-dens","confid + ence: ends in -ence","Practice builds confidence before the exam."),
 ("sentence","a group of words with a full meaning","SEN-tens","sent + ence: ends in -ence","Write one clear sentence for each point."),
 ("intelligence","the ability to learn and understand","in-TEL-i-jens","intelli + gence: ends in -ence","Intelligence is not only about test results."),
 ("appearance","the way someone or something looks","a-PEER-ans","appear + ance: ends in -ance","His appearance changed over the years."),
 ("performance","how well someone does a task","per-FOR-mans","perform + ance: ends in -ance","Her performance in the test was excellent."),
 ("assistance","help","a-SIS-tans","assist + ance: ends in -ance","The staff offered assistance to visitors."),
 ("tolerance","willingness to accept different views","TOL-er-ans","toler + ance: ends in -ance","Schools should teach tolerance."),
 ("resistance","refusing to accept a change","ri-ZIS-tans","resist + ance: ends in -ance","There was strong resistance to the new law."),
 ("maintenance","the work of keeping something in good order","MAYN-ten-ans","main + ten + ance: ends in -ance","Road maintenance costs the council millions."),
 ("attendance","being present at a place","a-TEN-dans","attend + ance: ends in -ance","Attendance at lectures is checked."),
 ("distance","the space between two places","DIS-tans","dist + ance: ends in -ance","The distance from home to work is ten miles."),
 ("guidance","advice and help","GY-dans","guid + ance: ends in -ance","Students need guidance when choosing a course."),
 ("entrance","a door or way in","EN-trans","entr + ance: ends in -ance","The entrance is on the left."),
 ("insurance","an agreement to pay for loss or damage","in-SHOOR-ans","insur + ance: ends in -ance","Travel insurance covers lost luggage."),
 ("acceptance","agreeing to take something","ak-SEP-tans","accept + ance: ends in -ance","Acceptance of new ideas takes time."),
 ("significance","importance or meaning","sig-NIF-i-kans","signific + ance: ends in -ance","The date has great historical significance."),
 # -ant / -ent
 ("pleasant","enjoyable","PLEZ-ant","pleas + ant: ends in -ant","We had a pleasant walk along the river."),
 ("important","having great value or effect","im-POR-tant","import + ant: ends in -ant","It is important to check your spelling."),
 ("assistant","a person who helps","a-SIS-tant","assist + ant: ends in -ant","The teaching assistant marked the papers."),
 ("consultant","an expert who gives advice","kon-SUL-tant","consult + ant: ends in -ant","A consultant advised the company."),
 ("resident","a person who lives in a place","REZ-i-dent","resid + ent: ends in -ent","Local residents objected to the plan."),
 ("dependent","relying on someone or something","di-PEN-dent","depend + ent: ends in -ent","Children are dependent on their parents."),
 ("independent","not controlled by others","in-di-PEN-dent","in + depend + ent: ends in -ent","Independent study is part of the course."),
 ("accident","an unplanned event that causes harm","AK-si-dent","acc + i + dent: ends in -ent","The accident happened on a wet road."),
 ("incident","an event, often unpleasant","IN-si-dent","inc + i + dent: ends in -ent","Police reported the incident at once."),
 ("apparent","clear, or seeming to be true","a-PAIR-ent","ap + par + ent: ends in -ent","The need for change was apparent."),
 ("different","not the same","DIF-rent","diff + er + ent: ends in -ent","Everyone has a different learning style."),
 ("innocent","not guilty","IN-o-sent","inn + o + cent: ends in -ent","The jury found him innocent."),
 ("ignorant","not knowing or informed","IG-nor-ant","ign + or + ant: ends in -ant","He was ignorant of the new rules."),
 ("relevant","connected to what is being discussed","REL-e-vant","rel + e + vant: ends in -ant","Give examples that are relevant to the topic."),
 ("frequent","happening often","FREE-kwent","fre + quent: ends in -ent","Frequent breaks help you concentrate."),
 ("confident","sure of yourself","KON-fi-dent","confid + ent: ends in -ent","She felt confident before the speaking test."),
 ("intelligent","able to learn and think well","in-TEL-i-jent","intelli + gent: ends in -ent","An intelligent student asks good questions."),
 ("excellent","extremely good","EK-sel-ent","ex + cell + ent: ends in -ent","Her essay received an excellent mark."),
 ("recent","happening a short time ago","REE-sent","re + cent: ends in -ent","Recent studies show a clear trend."),
 ("absent","not present","AB-sent","ab + sent: ends in -ent","Three students were absent today."),
 ("convenient","easy to use or reach","kon-VEEN-yent","con + ven + i + ent: ends in -ent","The flat is convenient for the station."),
 # -able / -ible
 ("possible","able to happen","POS-i-bul","poss + ible: ends in -ible","It is possible to finish the test early."),
 ("responsible","in charge of something","ri-SPON-si-bul","respons + ible: ends in -ible","Parents are responsible for their children."),
 ("flexible","able to change easily","FLEK-si-bul","flex + ible: ends in -ible","Flexible hours suit working parents."),
 ("sensible","showing good judgement","SEN-si-bul","sens + ible: ends in -ible","It is sensible to plan your essay."),
 ("available","able to be used or reached","a-VAY-la-bul","avail + able: ends in -able","The course is available online."),
 ("comfortable","giving ease and rest","KUMF-ter-bul","comf + or + t + able: ends in -able","The seats were very comfortable."),
 ("reasonable","fair and sensible","REE-zun-a-bul","reason + able: ends in -able","The price is quite reasonable."),
 ("suitable","right for a purpose","SOO-ta-bul","suit + able: drop the e of suite","Choose a suitable title for the essay."),
 ("valuable","worth a lot","VAL-yoo-bul","valu + able: drop the e of value","Work experience is valuable for a graduate."),
 ("reliable","able to be trusted","ri-LY-a-bul","rely + able: y becomes i","Use reliable sources for your research."),
 ("incredible","too good or great to believe","in-KRED-i-bul","in + cred + ible: ends in -ible","The view from the top was incredible."),
 ("visible","able to be seen","VIZ-i-bul","vis + ible: ends in -ible","The mountains are visible from the hotel."),
 ("terrible","very bad","TER-i-bul","ter + rible: double r, ends in -ible","The weather was terrible all week."),
 ("noticeable","easy to see or detect","NOH-tis-a-bul","notice + able: keep the e after c","There was a noticeable rise in prices."),
 ("accessible","easy to reach or use","ak-SES-i-bul","ac + cess + ible: double c, double s","The museum is accessible to wheelchair users."),
 ("capable","having the ability to do something","KAY-pa-bul","cap + able: ends in -able","She is capable of working alone."),
 # confusing a / e / i
 ("separate","to divide, or apart","SEP-a-rayt","sep + a + rate: there is a rat in separate","Please use a separate sheet of paper."),
 ("definite","clear and certain","DEF-i-nit","def + i + nite: ends in -ite","We need a definite answer by Friday."),
 ("necessary","needed","NES-e-ser-ee","one c, two s: ne + ces + sary","It is necessary to bring your passport."),
 ("privilege","a special right or advantage","PRIV-i-lij","priv + i + lege: no d","Education is a privilege for many people."),
 ("grammar","the rules of a language","GRAM-er","gramm + ar: ends in -ar","Good grammar improves your writing score."),
 ("parallel","side by side and the same distance apart","PAR-a-lel","par + a + llel: double l in the middle","The two roads run parallel to the river."),
 ("vegetable","a plant eaten as food","VEJ-ta-bul","veg + e + table","Eat a vegetable with every meal."),
 ("medicine","a drug used to treat illness","MED-i-sin","med + i + cine","Take the medicine twice a day."),
 ("similar","nearly the same","SIM-i-ler","sim + i + lar: ends in -ar","The two designs are quite similar."),
 ("familiar","well known","fa-MIL-yer","fa + mil + iar: ends in -iar","The song sounded familiar."),
 ("library","a place where books are kept","LY-brer-ee","li + brar + y: there is a r after b","I study in the library after class."),
 ("secretary","a person who does office work","SEK-ri-ter-ee","secret + ary","The secretary booked the meeting room."),
 ("temperature","how hot or cold something is","TEM-pra-cher","tem + per + a + ture","The temperature fell below zero."),
 ("restaurant","a place where you buy a meal","RES-tron","rest + aur + ant","We ate at a small Italian restaurant."),
 ("comparison","looking at how things are alike or different","kom-PAR-i-son","compar + ison: ends in -ison","Make a comparison between the two graphs."),
 ("especially","particularly","i-SPESH-a-lee","e + special + ly","Reading is especially useful for vocabulary."),
 ("interesting","holding your attention","IN-trest-ing","inter + est + ing","The lecture was really interesting."),
 ("literature","written works such as novels and poems","LIT-ra-cher","lit + er + a + ture","She studies English literature."),
 ("mathematics","the study of numbers","math-eh-MAT-iks","math + e + mat + ics","Mathematics was my favourite subject."),
 ("laboratory","a room for scientific work","la-BOR-a-tor-ee","lab + or + a + tory","The laboratory is open until six."),
 ("criticism","a comment that shows faults","KRIT-i-siz-um","crit + i + cism","He accepted the criticism calmly."),
 ("marriage","the legal union of two people","MAR-ij","mar + riage: double r","Their marriage lasted fifty years."),
 ("ceremony","a formal public event","SER-i-moh-nee","cer + e + mony","The graduation ceremony was held in June."),
 ("dictionary","a book that explains words","DIK-shun-er-ee","diction + ary","Check the word in a dictionary."),
 ("ordinary","normal, not special","OR-di-ner-ee","ordin + ary","It was an ordinary day at work."),
 ("certain","completely sure","SER-tn","cert + ain: ends in -ain","I am certain that the answer is correct."),
]
have = {w["slug"] for w in words}
added, skipped = 0, []
for word, meaning, pron, tip, example in new:
    slug = word.lower()
    if slug in have: skipped.append(slug); continue
    have.add(slug); added += 1
    words.append({"word": word, "slug": slug, "meaning": meaning, "pron": pron, "tip": tip,
                  "voiced": False, "clip": False, "theme": "vowels", "example": example})
json.dump(words, open(P, "w"), indent=1, ensure_ascii=False)
print("added", added, "skipped", skipped, "total", len(words), "vowels theme:", sum(w["theme"] == "vowels" for w in words))
