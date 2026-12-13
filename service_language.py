"""Shared service query normalization. Keep the original input visible to the user."""
import re
import unicodedata
from functools import lru_cache
from difflib import SequenceMatcher

# Literal aliases only. Avoid expanding ordinary words such as 'it', 'am', 'fan' or 'gas'.
TERMS = {
    "ac": "a/c|a.c.|a.c|a c|aircon|air con|air conditioning|air conditioner|airconditioner|एसी|ए सी|aire acondicionado|ar condicionado|climatiseur|مكيف|空调|エアコン",
    "washing machine": "wm|w/m|w.m.|washingmachine|wash machine|washer|laundry machine|वाशिंग मशीन|वॉशिंग मशीन|kapde dhone ki machine|lavadora|lave linge|waschmaschine|غسالة|洗衣机|洗濯機",
    "fridge": "refrigerator|refrig|frige|frij|friz|फ्रिज|फ्रिज़|फ्रीज|nevera|réfrigérateur|kühlschrank|ثلاجة|冰箱",
    "water purifier": "ro|r.o.|r/o|reverse osmosis|waterpurifier|आरओ|आर ओ",
    "tv": "t.v.|t.v|television|ledtv|smarttv|टीवी|टेलीविजन|televisor|电视",
    "microwave": "micro wave|microwave oven|mw oven|माइक्रोवेव",
    "geyser": "waterheater|water heater|geiser|gizer|गीजर|गर्म पानी की मशीन",
    "laptop": "notebook computer|lappy|लैपटॉप",
    "gas stove": "gasstove|gas chulha|गैस चूल्हा|gas cooktop",
    "air purifier": "airpurifier|air cleaner",
    "chimney": "kitchen hood|range hood|cooker hood|चिमनी",
    "repair": "rpr|repairs|repairing|fix|fixing|mend|kharab|khrab|theek karo|ठीक करना|मरम्मत|खराब|reparación|réparation|reparatur|reparo|تصليح|维修",
    "not working": "nt wrking|not wrking|not workin|isn't working|isnt working|is not working|kaam nahi kar raha|kaam nahi kar rahi|kaam nhi kr rha|chal nahi raha|nahi chal raha|नहीं चल रहा|काम नहीं कर रहा",
    "not cooling": "no cooling|cooling nahi ho rahi|thanda nahi kar raha|thanda nhi kar raha|thanda nahi ho raha|cooling nhi ho rhi|ठंडा नहीं कर रहा",
    "service": "svc|srvc|serv|servicing|serviceing|servise|servcing|sarvis|सर्विस",
    "installation": "instal|install|fitting service|लगवाना|इंस्टॉलेशन",
    "uninstallation": "uninstall|un install|deinstallation|dismantling",
    "cleaning": "clng|cln|cleanng|safai|safaai|safayi|saaf karwana hai|saaf karwana|saaf karna hai|saaf karna|saaf karwani hai|safai karwani hai|साफ करवाना है|साफ करना है|safai karni hai|सफाई|सफ़ाई|limpieza|nettoyage|reinigung|limpeza|تنظيف|清洁|சுத்தம்|సఫాయి|સફાઈ|পরিষ্কার",
    "living room": "baithak|bethak|drawing room|बैठक|ड्राइंग रूम",
    "not draining": "pani nahi nikal raha|paani nahi nikal raha|pani nhi nikal raha|पानी नहीं निकल रहा",
    "home": "ghar|ghr|घर|casa|maison|வீடு|ఇల్లు|ઘર|বাড়ি",
    "home cleaning": "housekeeping cleaning|homecleaning|housecleaning|ghar ki safai karwani hai|ghar ki safai karni hai|ghar ki safai|ghr ki safai|घर की सफाई|घर की सफ़ाई|house cleaning|clean my house|clean my flat|clean my home",
    "full apartment cleaning": "fullhousecleaning|fullhomecleaning|poore ghar ki safai|pure ghar ki safai|पूरे घर की सफाई",
    "bathroom": "bath rm|bathrm|wash room|washroom|restroom|बाथरूम|स्नानघर|baño|salle de bain",
    "kitchen": "rasoi|रसोई|किचन|cocina|cuisine|küche|مطبخ",
    "sofa": "couch|settee|सोफा",
    "instahelp": "insta help|house help|househelp|maid service|bartan|jhadu pocha|jhaadu pocha|झाड़ू पोछा|बर्तन",
    "carpenter": "carpentry|badhai|बढ़ई|कारपेंटर",
    "plumber": "plumbing|plumbr|प्लंबर|plomero|plombier|سباك",
    "electrician": "electric work|bijli wala|बिजली वाला|इलेक्ट्रीशियन|electricista|électricien",
    "tap": "faucet|nal|नल",
    "fan": "pankha|पंखा",
    "leaking": "leakage|tapak raha hai|लीक",
    "blocked": "clogged|jammed drain",
    "pest control": "pestcontrol|कीट नियंत्रण",
    "cockroach": "cockroaches|roaches|roach|कॉकरोच",
    "termite": "deemak|dimak|दीमक",
    "painting": "paint job|house paint|पेंटिंग",
    "haircut": "hair cut|hair cutting|haircutting|baal katwana|baal katwane hai|बाल कटवाना|हेयरकट|corte de pelo|coupe de cheveux|haarschnitt|حلاقة الشعر|理发",
    "eyebrows": "eye brows|eye brow|brows|eyebrow|आइब्रो",
    "manicure": "mani service|मैनीक्योर",
    "pedicure": "pedi|पेडीक्योर",
    "manicure and pedicure": "mani pedi|mani & pedi|manipedi|mani/pedi",
    "nail extensions": "nailextension|nailextensions|nail ext|nail exts|nail xtension|नेल एक्सटेंशन",
    "massage": "massaj|massge|msg therapy|malish|maalish|मालिश|मसाज|masaje|massagem|massaggio|تدليك|按摩|மசாஜ்",
    "upper body": "upperbody|upr body|upar ki body|ऊपरी शरीर",
    "upper body massage": "ubm|ub massage|upperbodymassage|upperbodymassge|upperbodymasage|upper body msg|upperbody msg|upper body massg",
    "full body massage": "fbm|fullbodymassage|full body msg",
    "deep tissue massage": "dtm|deep tissue msg|deeptissuemassage",
    "shoulder massage": "shoulder msg|shouldermassage|kandhe ki malish|kandhe ki maalish|कंधे की मालिश",
    "back massage": "back msg|backmassage|पीठ की मालिश",
    "neck": "gardan|गर्दन", "shoulder": "kandha|kandhe|कंधा|कंधे",
    "men": "gents|male|पुरुष", "women": "ladies|female|महिला",
}
AMBIGUOUS = {"hc": ["Haircut","Home cleaning"], "pc":["Laptop repair","Pest control"],
             "bc":["Bathroom cleaning","Beard styling"],
             "msg":["Upper body massage","Full body massage","Head massage"],
             "wc":["Toilet cleaning","Toilet repair"], "br":["Bathroom cleaning","Bedroom cleaning"],
             "mw":["Microwave repair","Microwave cleaning"], "mani":["Manicure","Manicure and pedicure"]}
def clean(s):
    return " ".join(re.sub(r"[-_‐‑–—]+"," ",unicodedata.normalize("NFKC",s).casefold().replace("’","'")).split())

LOOKUP = {clean(alias):key for key,line in TERMS.items() for alias in line.split("|")}
for item in list(TERMS)+["bathroom cleaning","kitchen cleaning","sofa cleaning","deep cleaning","full body","water purifier","pest control","bed bugs","hair spa","head massage","foot massage","full apartment"]:
    LOOKUP.setdefault(item.replace(" ",""),item)
for item in ("ac","fridge","washing machine","wm","ro","tv","fan","geyser","laptop","microwave","tap","chimney","sofa","kitchen","bathroom","home","house","carpet","mattress","washer","water purifier"):
    for task in ("repair","service","cleaning","installation"):
        LOOKUP.setdefault(item.replace(" ","")+task,LOOKUP.get(item,item)+" "+task)
RX = re.compile(r"(?<!\w)(?:"+"|".join(map(re.escape,sorted(LOOKUP,key=len,reverse=True)))+r")(?!\w)")
VOCAB = set((" ".join(TERMS)+" carpet mattress sofa appliance ceiling switch socket massage cleaning bathroom kitchen refrigerator washing machine installation threading cupboard bedroom shampoo facial waxing stitching plumbing shower basin furniture electrical carpenter laptop painting repair extension eyebrows shoulder hair haircut fridge chimney geyser cooling service conditioner leaking massage manicure pedicure upperbody microwave purifier cockroach termite massage").split())
VOCAB -= {"men","women","massagee","not","working","tap","servicee"}
@lru_cache(maxsize=1024)
def spelling(w):
    if w in {"message","messages","booking","printing","kitchens","bathrooms","bedrooms","shoulders","massages","coating","heating","cooler","cooking","paintings","dressing","checking","working","heaters","cleaner","washing","carpets","extensions","mascara","wedding","dining","breathing","stitching","cleaned","services","cutting","fitting","clean","charge","email","contact"}:
        return w
    if len(w)<5 or len(w)>22 or w in VOCAB or not w.isascii():
        return w
    candidates = sorted(((SequenceMatcher(None,w,v).ratio(),v) for v in VOCAB if abs(len(v)-len(w))<=2 and len(v)>=5),reverse=True)
    if candidates and candidates[0][0]>=.83 and (len(candidates)==1 or candidates[0][0]-candidates[1][0]>.055):
        return candidates[0][1]
    return w

def normalize(raw):
    s=clean(raw)
    s=re.sub(r"\b([a-z])\s*\.\s*([a-z])\.?(?=\s|$)", lambda m: m[1]+m[2] if m[1]+m[2] in {"wm","ac","ro","tv","hc","pc","wc","mw"} else m[0], s)
    s=re.sub(r"\b(\d+)\s*b\s*h\s*k\b",r"\1 bhk apartment",s)
    s=re.sub(r"\b(?:pls|plz|kindly)\b","please",s)
    s=re.sub(r"\b(?:wm|w/m)\b","washing machine",s)
    s=re.sub(r"\b(?:ac|a/c)(?=svc\b|srvc\b|rpr\b)","ac ",s)
    s=RX.sub(lambda m:LOOKUP[m[0]],s)
    s=re.sub(r"\b([a-z]{3,16})(cleaning|repair|massage|installation|service)\b",lambda m: m[1]+" "+m[2] if m[1] in VOCAB else m[0],s)
    # Protect already recognized multiword terms and known intent words from fuzzy mutation.
    s=re.sub(r"\b[a-z]{5,22}\b",lambda m:m[0] if m[0] in {"living","draining","vehicle","something","broken","routine","service","cleaning"} else spelling(m[0]),s)
    s=RX.sub(lambda m:LOOKUP[m[0]],s)
    s=s.replace(" की cleaning"," cleaning")
    s=re.sub(r"\b(?:mujhe|chahiye|karwana hai|karwani hai|karna hai|karni hai)\b", " ", s)
    s=re.sub(r"\b(?:se|ki|ka) (?=not draining\b|cleaning\b)", "", s)
    s=re.sub(r"\b(?:bathroom|kitchen|home) ki cleaning\b",lambda m:m[0].replace(" ki "," "),s)
    if "bhk apartment" in s and "cleaning" in s and not re.search(r"\b(?:kitchen|bathroom|sofa|carpet|bedroom)\b",s):
        s=s.replace("bhk apartment","bhk full apartment")
    return " ".join(s.split())

def clarify(st,raw,key):
    options=AMBIGUOUS.get(clean(raw).replace(".","").strip(" !?"))
    if options:
        return st.radio("Which service did you mean?",options,index=None,key=key+"_"+clean(raw))
    value = normalize(raw)
    if value in {"ac service","ac"}:
        return st.radio("What does your AC need?",["AC maintenance","AC repair","AC installation","AC uninstallation"],index=None,key=key+"_ac")
    if value != clean(raw) and value:
        st.text("Searching for “" + value + "”")
    return value
