"""Append 72 more themed words (8 per theme) to data/words.json. Refuses duplicates."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = f"{ROOT}/data/words.json"
words = json.load(open(P))
new = {
 "family": [
  ("elderly","old, usually used about people","EL-der-lee","elder + ly"),
  ("adolescent","a young person between child and adult","ad-o-LES-ent","ado + lescent, it has sc"),
  ("guardian","a person who legally looks after a child","GAR-dee-an","gu + ard + ian"),
  ("acquaintance","a person you know a little","a-KWAYN-tans","ac + quaint + ance"),
  ("toddler","a very young child who is learning to walk","TOD-ler","tod + dler, double d"),
  ("inherit","to receive money or things from family","in-HER-it","in + herit"),
  ("reunion","a meeting of people after a long time","ree-YOON-yun","re + union"),
  ("loneliness","the feeling of being alone and sad","LONE-lee-nes","lonely, y becomes i, + ness"),
 ],
 "technology": [
  ("engineer","a person who designs machines or buildings","en-ji-NEER","eng + i + neer, ends in -eer"),
  ("electronic","using small electrical parts","i-lek-TRON-ik","electr + onic"),
  ("network","a group of connected computers","NET-wurk","net + work"),
  ("database","a large store of organised information","DAY-ta-base","data + base"),
  ("satellite","an object that travels around the Earth","SAT-uh-lite","sat + el + lite, ends in -ite"),
  ("virtual","existing on a computer, not in real life","VUR-choo-ul","virt + u + al"),
  ("electricity","power that runs machines and lights","i-lek-TRISS-i-tee","electric + ity"),
  ("breakthrough","an important new discovery","BRAYK-throo","break + through"),
 ],
 "health": [
  ("fitness","being strong and in good condition","FIT-ness","fit + ness, double n"),
  ("vitamin","a natural substance the body needs","VIT-a-min","vit + a + min"),
  ("surgery","an operation on the body","SUR-jer-ee","sur + gery, ends in -ery"),
  ("vaccine","a medicine that protects against disease","VAK-seen","two c, ends in -ine"),
  ("injury","damage to the body","IN-jer-ee","in + jury"),
  ("allergy","a bad reaction to something","AL-er-jee","al + ler + gy, double l"),
  ("addiction","not being able to stop a habit","a-DIK-shun","double d, ends in -tion"),
  ("hospital","a place where sick people are treated","HOS-pi-tul","hos + pit + al"),
 ],
 "environment": [
  ("wildlife","wild animals and plants","WILD-life","wild + life"),
  ("ecosystem","a community of living things and nature","EE-ko-sis-tum","eco + system"),
  ("deforestation","cutting down large areas of forest","dee-for-i-STAY-shun","de + forest + ation"),
  ("drought","a long period with no rain","DROWT","dr + ought"),
  ("habitat","the natural home of an animal or plant","HAB-i-tat","hab + i + tat"),
  ("fossil","remains of an ancient plant or animal","FOS-ul","double s in the middle"),
  ("landfill","a place where rubbish is buried","LAND-fil","land + fill"),
  ("atmosphere","the air around the Earth","AT-mus-feer","atmo + sphere"),
 ],
 "education": [
  ("assignment","a piece of work given to a student","a-SINE-ment","double s, assign + ment"),
  ("dissertation","a long piece of writing for a degree","dis-er-TAY-shun","double s, ends in -tion"),
  ("academic","connected with study at school or university","ak-a-DEM-ik","ac + a + dem + ic"),
  ("vocabulary","all the words you know","vo-KAB-yoo-lair-ee","vo + cab + u + lary"),
  ("grammar","the rules of a language","GRAM-er","ends in -ar, not -er"),
  ("semester","half of a school or university year","se-MES-ter","se + mes + ter"),
  ("compulsory","something you must do","kom-PUL-sor-ee","compuls + ory"),
  ("bachelor","a first university degree","BATCH-e-ler","bach + e + lor"),
 ],
 "work": [
  ("employee","a person who works for a company","em-PLOY-ee","employ + ee"),
  ("employer","a person or company that gives jobs","em-PLOY-er","employ + er"),
  ("interview","a formal meeting to decide on a job","IN-ter-vyoo","inter + view"),
  ("vacancy","a job that is free to apply for","VAY-kan-see","vac + an + cy"),
  ("income","money you receive from work","IN-kum","in + come"),
  ("retirement","the time after you stop working","ri-TIRE-ment","retire + ment, keep the e"),
  ("entrepreneur","a person who starts a business","on-tre-pre-NUR","entre + pren + eur"),
  ("occupation","a person's job","ok-yoo-PAY-shun","double c, one p"),
 ],
 "travel": [
  ("tourist","a person who visits places for pleasure","TOOR-ist","tour + ist"),
  ("airport","a place where planes take off and land","AIR-port","air + port"),
  ("departure","the act of leaving","di-PAR-cher","depart + ure"),
  ("reservation","a booking for a room or seat","rez-er-VAY-shun","reserve + ation"),
  ("currency","the money used in a country","KUR-en-see","cur + ren + cy, double r"),
  ("adventure","an exciting or dangerous experience","ad-VEN-cher","ad + ven + ture"),
  ("excursion","a short trip for pleasure","ik-SKUR-zhun","ex + cursion"),
  ("vehicle","a car, bus or truck","VEE-i-kul","silent h after e"),
 ],
 "society": [
  ("justice","fair treatment under the law","JUS-tis","just + ice"),
  ("democracy","a system where people vote for leaders","di-MOK-ra-see","demo + cracy"),
  ("election","a vote to choose a leader","i-LEK-shun","elect + ion"),
  ("violence","behaviour that hurts people","VY-o-lens","viol + ence"),
  ("charity","an organisation that helps people in need","CHAIR-i-tee","char + ity"),
  ("volunteer","a person who works without pay","vol-un-TEER","vol + un + teer, ends in -eer"),
  ("discrimination","unfair treatment of a group","dis-krim-i-NAY-shun","dis + crim + ination"),
  ("privacy","the right to keep things secret","PRY-va-see","priv + acy"),
 ],
 "charts": [
  ("decline","to become less","di-KLINE","ends in silent e"),
  ("steady","not changing much","STED-ee","st + ea + dy, ea says e"),
  ("gradually","slowly, step by step","GRAJ-oo-a-lee","gradual + ly, keep both l"),
  ("remain","to stay the same","ri-MAYN","re + main"),
  ("slightly","by a small amount","SLITE-lee","slight + ly"),
  ("trend","a general direction of change","TREND","t + rend"),
  ("figure","a number shown in a chart","FIG-yer","fig + ure"),
  ("plateau","a flat period after a rise","pla-TOE","ends in -eau"),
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
