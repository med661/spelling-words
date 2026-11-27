"""Grow every 10-word theme to 30 words (20 new each) and government to 30. Refuses duplicates."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = f"{ROOT}/data/words.json"
words = json.load(open(P))

# each line: word|meaning|pron|tip
RAW = {
"animals": """carnivore|an animal that eats meat|KAR-ni-vor|carni + vore, ends in -vore
herbivore|an animal that eats plants|HUR-bi-vor|herbi + vore, ends in -vore
nocturnal|active at night|nok-TUR-nul|noc + turn + al
hibernate|to sleep through the winter|HY-ber-nayt|hi + ber + nate
poultry|birds kept for meat and eggs|POHL-tree|poul + try
pollinate|to carry pollen from flower to flower|POL-i-nayt|poll + i + nate
poaching|illegally hunting animals|POH-ching|poach + ing
sanctuary|a safe place for animals|SANK-choo-er-ee|sanc + tu + ary
offspring|the young of an animal|OF-spring|off + spring
parasite|an animal that lives on another|PAR-a-site|para + site
instinct|natural behaviour an animal is born with|IN-stinkt|in + stinct
captivity|being kept in a cage or zoo|kap-TIV-i-tee|captive + ity
wilderness|a wild area with no people|WIL-der-nes|wilder + ness
adapt|to change to fit new conditions|a-DAPT|ad + apt, one d
survival|continuing to live|sur-VY-vul|survive + al
prey|an animal that is hunted|PRAY|p + rey
herd|a group of animals that live together|HURD|h + erd
swarm|a large group of insects|SWORM|sw + arm
zoology|the study of animals|zoh-OL-o-jee|zoo + logy
veterinary|about the medical care of animals|VET-ri-ner-ee|veter + in + ary""",
"arts": """sketch|a quick, simple drawing|SKECH|sk + etch
portrait|a picture of a person|POR-trit|port + rait
masterpiece|a great work of art|MAS-ter-peess|master + piece, ie
sculptor|an artist who makes sculptures|SKULP-ter|sculpt + or
literature|books, plays and poems|LIT-ra-cher|liter + a + ture
novel|a long story in a book|NOV-ul|nov + el
poetry|writing in verse|POH-i-tree|poet + ry
author|a person who writes a book|AW-ther|au + thor
audition|a try-out for a performer|aw-DISH-un|audit + ion
rehearsal|practice before a show|ri-HUR-sul|re + hears + al
choreography|the art of planning dance moves|kor-ee-OG-ra-fee|chore + ography
instrument|a tool for making music|IN-stroo-ment|instru + ment
melody|a tune|MEL-o-dee|mel + o + dy
rhythm|a regular pattern of beats|RITH-um|rhy + thm, no vowel after y
composer|a person who writes music|kum-POH-zer|compose + r
cinema|a place where films are shown|SIN-e-ma|cin + e + ma
animation|a film made from drawings or models|an-i-MAY-shun|animate + ion
costume|clothes worn by an actor|KOS-tyoom|cost + ume
applause|clapping to show you enjoyed something|a-PLAWZ|ap + plause, double p
heritage|traditions passed down over time|HER-i-tij|herit + age""",
"crime": """robbery|stealing with force or threat|ROB-er-ee|rob + bery, double b
murder|the crime of killing a person|MUR-der|mur + der
fraud|a trick to get money illegally|FRAWD|fr + aud
smuggling|taking goods illegally across a border|SMUG-ling|smug + gling
suspect|a person thought to have done a crime|SUS-pekt|sus + pect
detective|a person who investigates crimes|di-TEK-tiv|detect + ive
court|a place where legal cases are heard|KORT|c + ourt
judge|a person who decides legal cases|JUJ|j + udge
jury|a group of people who decide a trial|JOOR-ee|j + ury
trial|a legal process in a court|TRY-ul|t + rial
guilty|having done something wrong|GIL-tee|gu + ilty
innocent|not having done a crime|IN-o-sunt|inn + o + cent
offence|an illegal act|o-FENS|off + ence, British spelling
vandalism|damaging property on purpose|VAN-da-liz-um|vandal + ism
shoplifting|stealing from a shop|SHOP-lif-ting|shop + lifting
cybercrime|crime done using computers|SY-ber-krime|cyber + crime
security|protection from danger or crime|si-KYOOR-i-tee|secure + ity
penalty|a punishment for breaking a rule|PEN-ul-tee|pen + al + ty
rehabilitation|helping a criminal live a normal life|ree-ha-bil-i-TAY-shun|re + habilit + ation
deter|to stop someone from doing something|di-TUR|de + ter, one r""",
"food": """dessert|a sweet dish at the end of a meal|di-ZURT|des + sert, double s in the middle
nutrient|a substance that helps living things grow|NOO-tree-ent|nutri + ent
organic|grown without chemicals|or-GAN-ik|organ + ic
processed|changed by a factory process|PROS-est|process + ed
spicy|having a hot, strong taste|SPY-see|spice + y, drop the e
sweet|tasting of sugar|SWEET|sw + eet
flavour|the taste of food|FLAY-ver|flav + our
portion|an amount of food for one person|POR-shun|port + ion
snack|a small amount of food between meals|SNAK|sn + ack
menu|a list of dishes in a restaurant|MEN-yoo|men + u
takeaway|food you buy to eat elsewhere|TAYK-a-way|take + away
fasting|not eating for a time|FAS-ting|fast + ing
grocery|food sold in a shop|GROH-ser-ee|gro + cery
harvest|the gathering of a crop|HAR-vist|har + vest
dairy|milk, cheese and butter|DAIR-ee|d + airy
cereal|a grain eaten for breakfast|SEER-ee-ul|cer + e + al
ripe|ready to eat, about fruit|RYPE|r + ipe
chef|a professional cook|SHEF|ch says sh
digest|to break down food in the body|dy-JEST|di + gest
hygiene|keeping clean to stay healthy|HY-jeen|hy + giene""",
"global": """trade|buying and selling goods|TRAYD|tr + ade
commerce|the activity of buying and selling|KOM-urs|com + merce, double m
exchange|to give one thing for another|iks-CHAYNJ|ex + change
supply|an amount of something available|su-PLY|sup + ply, double p
demand|the wish of people to buy something|di-MAND|de + mand
investment|money put into a business|in-VEST-ment|invest + ment
embargo|an official ban on trade|em-BAR-go|em + bar + go
alliance|an agreement between countries|a-LY-uns|all + iance
diplomat|a person who represents their country abroad|DIP-lo-mat|dip + lo + mat
treaty|a formal agreement between countries|TREE-tee|tr + eaty
humanitarian|concerned with helping people|hyoo-man-i-TAIR-ee-un|human + itarian
refugee|a person forced to leave their country|ref-yoo-JEE|ref + ugee
sanctions|penalties on a country|SANK-shunz|sanc + tion + s
outsourcing|giving work to another company|OWT-sor-sing|out + sourcing
inflation|a general rise in prices|in-FLAY-shun|inflate + ion
monopoly|control of an entire market|mo-NOP-o-lee|mono + poly
competitor|a rival in business or sport|kum-PET-i-ter|compet + itor
consumer|a person who buys goods|kun-SOO-mer|consume + r
economic|about money and trade|ek-o-NOM-ik|econom + ic
worldwide|across the whole world|WURLD-wide|world + wide""",
"housing": """residence|a place where someone lives|REZ-i-dens|resid + ence
resident|a person who lives in a place|REZ-i-dent|resid + ent
bungalow|a house with only one floor|BUNG-ga-loh|bung + a + low
cottage|a small house in the countryside|KOT-ij|cott + age
basement|a room below ground level|BAYS-ment|base + ment
balcony|a platform outside an upstairs window|BAL-ko-nee|bal + con + y
kitchen|a room for cooking|KICH-en|kit + chen
bedroom|a room for sleeping|BED-room|bed + room
decoration|things used to make a place look nice|dek-o-RAY-shun|decorate + ion
construction|the building of houses and roads|kon-STRUK-shun|construct + ion
architect|a person who designs buildings|AR-ki-tekt|ar + chi + tect
pavement|the path at the side of a road|PAYV-ment|pave + ment
district|an area of a town or city|DIS-trikt|dis + trict
downtown|the centre of a city|DOWN-town|down + town
urban|of a town or city|UR-bun|ur + ban
rural|of the countryside|ROOR-ul|ru + ral
pedestrian|a person walking in a street|pe-DES-tree-un|pedest + rian
commute|to travel regularly to work|ko-MYOOT|com + mute
infrastructure|roads, bridges and basic services|IN-fra-struk-cher|infra + structure
overcrowded|too full of people|oh-ver-KROW-did|over + crowded""",
"media": """magazine|a printed publication with articles and pictures|MAG-a-zeen|mag + a + zine
television|a device or service that shows programmes|TEL-i-vizh-un|tele + vision
radio|sound sent through the air|RAY-dee-oh|ra + di + o
channel|a TV or radio station|CHAN-ul|chan + nel
programme|a show on TV or radio|PRO-gram|pro + gramme, British spelling
article|a piece of writing in a paper or magazine|AR-ti-kul|art + i + cle
editor|a person who prepares a text for printing|ED-i-ter|edit + or
reporter|a person who reports news|ri-POR-ter|report + er
propaganda|information used to push a view|prop-a-GAN-da|prop + a + ganda
censorship|control of what people can see or read|SEN-ser-ship|censor + ship
viewer|a person who watches TV|VYOO-er|view + er
podcast|an audio programme you download|POD-kast|pod + cast
website|a place on the internet with pages|WEB-site|web + site
platform|a website or app people use to share|PLAT-form|plat + form
viral|spreading fast online|VY-rul|vir + al
influencer|a person with power over what others buy|IN-floo-en-ser|influence + r
sponsor|a company that pays for an event or show|SPON-ser|spons + or
commercial|an advert on TV or radio|ko-MUR-shul|com + mer + cial
coverage|the reporting of an event|KUV-er-ij|cover + age
slogan|a short phrase used in advertising|SLOH-gun|slo + gan""",
"money": """wealth|a large amount of money or property|WELTH|w + ealth
interest|extra money paid for a loan|IN-trist|inter + est
deposit|to put money into a bank|di-POZ-it|de + posit
withdraw|to take money out of a bank|with-DRAW|with + draw
account|an arrangement to keep money in a bank|a-KOWNT|ac + count
cashier|a person who takes payments|ka-SHEER|cash + ier
expense|money spent on something|ik-SPENS|ex + pense
cheap|low in price|CHEEP|ch + eap
luxury|great comfort that costs a lot|LUK-sher-ee|lux + ury
charge|money asked for a service|CHARJ|ch + arge
refund|money paid back|REE-fund|re + fund
fortune|a very large amount of money|FOR-chun|for + tune
bankrupt|unable to pay debts|BANK-rupt|bank + rupt
insurance|protection against loss|in-SHOOR-ens|in + sur + ance
pension|money paid after you retire|PEN-shun|pen + sion
wealthy|having a lot of money|WEL-thee|wealth + y
credit|an arrangement to pay later|KRED-it|cr + edit
shopper|a person who buys things in shops|SHOP-er|shop + per, double p
transaction|an act of buying or selling|tran-ZAK-shun|trans + action
overspend|to spend too much|oh-ver-SPEND|over + spend""",
"sport": """marathon|a long running race of 42 km|MAR-a-thon|mara + thon
gymnasium|a room for exercise|jim-NAY-zee-um|gym + nas + ium
swimming|moving through water|SWIM-ing|swim + ming, double m
cycling|riding a bicycle|SY-kling|cycle, drop the e + ing
athletics|sports such as running and jumping|ath-LET-iks|athlet + ics
opponent|a person you play against|o-POH-nent|op + po + nent, double p
defeat|to beat someone|di-FEET|de + feat
score|the number of points in a game|SKOR|sc + ore
trophy|a prize for winning|TROH-fee|tro + phy
medal|a prize given to a winner|MED-ul|med + al
teammate|a person on the same team|TEEM-mayt|team + mate
league|a group of teams that play each other|LEEG|le + ague
fixture|a planned sports match|FIKS-cher|fix + ture
practise|to do something often to get better|PRAK-tis|verb, British: ise
stamina|the strength to continue for a long time|STAM-i-na|stam + i + na
enthusiasm|strong interest and excitement|en-THYOO-zee-az-um|en + thus + i + asm
recreation|activity done for enjoyment|rek-ree-AY-shun|re + creation
amateur|a person who does something for fun|AM-a-cher|ama + teur
professional|doing something as a paid job|pro-FESH-un-ul|profession + al
outdoor|done outside|OWT-dor|out + door""",
"weather": """lightning|a flash of light in the sky|LYT-ning|light + ning, no e
hurricane|a violent storm with strong winds|HUR-i-kayn|hurri + cane
tornado|a spinning column of wind|tor-NAY-doh|tor + na + do
typhoon|a tropical storm in Asia|ty-FOON|ty + phoon
drizzle|light rain|DRIZ-ul|driz + zle
foggy|full of thick mist|FOG-ee|fog + gy
windy|with a lot of wind|WIN-dee|wind + y
temperate|neither very hot nor very cold|TEM-per-it|tem + per + ate
tropical|from hot, wet regions near the equator|TROP-i-kul|trop + ical
monsoon|a season of heavy rain in Asia|mon-SOON|mon + soon
heatwave|a period of very hot weather|HEET-wayv|heat + wave
shower|a short period of rain|SHOW-er|show + er
overcast|covered with cloud|OH-ver-kast|over + cast
scorching|extremely hot|SKOR-ching|scorch + ing
chilly|rather cold|CHIL-ee|chill + y
snowfall|the amount of snow that falls|SNOH-fawl|snow + fall
sunrise|the time when the sun comes up|SUN-rize|sun + rise
sunset|the time when the sun goes down|SUN-set|sun + set
umbrella|a cover that protects from rain|um-BREL-a|um + brel + la
weather|the conditions of the air outside|WETH-er|wea + ther""",
"language": """phrase|a small group of words|FRAYZ|ph + rase
idiom|an expression with a special meaning|ID-ee-um|id + iom
spelling|the letters that make a word|SPEL-ing|spell + ing
punctuation|marks such as commas and full stops|punk-choo-AY-shun|punctu + ation
syllable|a unit of sound in a word|SIL-a-bul|syl + la + ble
vowel|the letters a, e, i, o and u|VOW-ul|vow + el
consonant|a letter that is not a vowel|KON-so-nunt|conson + ant
literate|able to read and write|LIT-er-it|liter + ate
native|born in a place or language|NAY-tiv|nat + ive
multilingual|able to speak many languages|mul-ti-LING-gwul|multi + lingual
interpreter|a person who translates speech|in-TUR-pri-ter|inter + pret + er
communicate|to share information|ko-MYOO-ni-kayt|commun + icate
misunderstand|to understand wrongly|mis-un-der-STAND|mis + under + stand
explain|to make something clear|ik-SPLAYN|ex + plain
describe|to say what something is like|di-SKRIBE|de + scribe
pause|a short stop in speaking|PAWZ|p + ause
volume|how loud a sound is|VOL-yoom|vol + ume
dictionary|a book of words and meanings|DIK-shun-er-ee|diction + ary
proverb|a short, wise saying|PROV-urb|pro + verb
literal|following the exact words|LIT-er-ul|liter + al
abbreviation|a shortened form of a word|a-bree-vee-AY-shun|ab + brev + iation""".replace("\nabbreviation|a shortened form of a word|a-bree-vee-AY-shun|ab + brev + iation",""),
"places": """historic|important in history|his-TOR-ik|hist + oric
magnificent|very beautiful and impressive|mag-NIF-i-sunt|mag + nif + i + cent
spectacular|very impressive to see|spek-TAK-yoo-ler|spect + acular
charming|very pleasant and attractive|CHAR-ming|charm + ing
cosy|warm and comfortable|KOH-zee|co + sy, British spelling
vibrant|full of life and energy|VY-brunt|vi + brant
scenic|having beautiful views|SEE-nik|scen + ic
tranquil|calm and quiet|TRANG-kwil|tran + quil
lively|full of energy|LYVE-lee|live + ly
popular|liked by many people|POP-yoo-ler|pop + ular
modern|new and up to date|MOD-ern|mod + ern
spacious|having a lot of room|SPAY-shus|spac + ious
stunning|extremely beautiful|STUN-ing|stun + ning, double n
elegant|graceful and stylish|EL-i-gunt|el + e + gant
ordinary|normal, not special|OR-di-ner-ee|ordin + ary
unforgettable|impossible to forget|un-fer-GET-a-bul|un + forget + table, double t
fascinating|very interesting|FAS-i-nay-ting|fas + ci + nating
isolated|far from other places|EYE-so-lay-tid|isolate + d
historical|connected with the past|his-TOR-i-kul|hist + orical
attraction|a place people like to visit|a-TRAK-shun|at + trac + tion, double t""",
"psychology": """mindset|a person's way of thinking|MYND-set|mind + set
depression|a feeling of deep sadness|di-PRESH-un|de + pression, double s
curiosity|a strong wish to know something|kyoor-ee-OS-i-tee|curious + ity
creativity|the ability to make new things|kree-ay-TIV-i-tee|creat + ivity
patience|the ability to wait calmly|PAY-shuns|pati + ence
anger|a strong feeling of being annoyed|ANG-ger|an + ger
jealousy|a feeling of wanting what others have|JEL-us-ee|jeal + ous + y
happiness|the feeling of being happy|HAP-ee-nes|happy, y becomes i + ness
satisfaction|the feeling of being pleased|sat-is-FAK-shun|satisfy + faction
reaction|how you respond to something|ree-AK-shun|re + action
perception|the way you see something|per-SEP-shun|per + cep + tion
subconscious|thoughts you are not aware of|sub-KON-shus|sub + conscious, with sc
conscious|aware of your surroundings|KON-shus|con + sc + ious
imagination|the ability to picture new things|i-maj-i-NAY-shun|imagine + ation
reflect|to think carefully|ri-FLEKT|re + flect
mental|of the mind|MEN-tul|ment + al
cognitive|connected with thinking and learning|KOG-ni-tiv|cog + ni + tive
stubborn|refusing to change your mind|STUB-ern|stub + born
optimistic|expecting good things|op-ti-MIS-tik|opti + mistic
pessimistic|expecting bad things|pes-i-MIS-tik|pessi + mistic, double s""",
"science": """hypothesis|an idea to be tested|hy-POTH-e-sis|hypo + thesis
astronomy|the study of stars and planets|a-STRON-o-mee|astro + nomy
telescope|a tool for seeing distant objects|TEL-e-skope|tele + scope
molecule|a very small unit of a substance|MOL-e-kyool|mol + e + cule
oxygen|the gas we breathe|OK-si-jen|ox + y + gen
particle|a very small piece of matter|PAR-ti-kul|part + i + cle
biology|the study of living things|by-OL-o-jee|bio + logy
physics|the study of matter and energy|FIZ-iks|ph says f, + ysics
chemistry|the study of substances|KEM-i-stree|chem + istry
mathematics|the study of numbers|math-e-MAT-iks|math + e + matics
equation|a statement that two things are equal|i-KWAY-zhun|equate + ion
formula|a rule written with symbols|FOR-myoo-la|form + ula
measurement|the size or amount found by measuring|MEZH-er-ment|measure + ment
orbit|the path of one object around another|OR-bit|or + bit
universe|all of space and everything in it|YOO-ni-vurs|uni + verse
genetic|connected with genes|je-NET-ik|gene + tic
robot|a machine that can do tasks|ROH-bot|ro + bot
nuclear|connected with the energy in atoms|NOO-klee-er|nuc + le + ar
radiation|energy sent out as waves or rays|ray-dee-AY-shun|radiate + ion
analysis|a careful study of something|a-NAL-i-sis|ana + lysis""",
"government": """citizenship|the status of being a legal member of a country|SIT-i-zen-ship|citizen + ship
republic|a country without a king or queen|ri-PUB-lik|re + public
monarchy|a country ruled by a king or queen|MON-ar-kee|mon + arch + y
dictator|a ruler with total power|dik-TAY-ter|dict + ator
opposition|the political party against the government|op-o-ZISH-un|op + po + sition, double p
referendum|a vote on one question by everyone|ref-er-EN-dum|refer + endum
ballot|a secret vote on paper|BAL-ut|bal + lot, double l
coalition|a government of two or more parties|ko-a-LISH-un|co + al + ition
administration|the people who run a government|ad-min-i-STRAY-shun|administer + ation
bureaucracy|a system with many official rules|byoor-OK-ra-see|bureau + cracy
ambassador|a person who represents their country abroad|am-BAS-a-der|am + bas + sa + dor
council|a group that governs a city or area|KOWN-sil|coun + cil
mayor|the leader of a town or city|MAIR|may + or
subsidy|money given by a government to help|SUB-si-dee|sub + si + dy""",
}
have = {w["slug"] for w in words}
added = 0
for theme, block in RAW.items():
    for line in block.strip().split("\n"):
        word, meaning, pron, tip = line.split("|")
        slug = word.lower()
        if slug in have: raise SystemExit(f"duplicate {slug} in {theme}")
        have.add(slug); added += 1
        words.append({"word": word, "slug": slug, "meaning": meaning, "pron": pron, "tip": tip,
                      "voiced": False, "clip": False, "theme": theme})
json.dump(words, open(P, "w"), indent=1, ensure_ascii=False)
from collections import Counter
print("added", added, "total", len(words)); print(sorted(Counter(w["theme"] for w in words).items(), key=lambda x: x[1]))
