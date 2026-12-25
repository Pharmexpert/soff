# -*- coding: utf-8 -*-
# Soff.uz katalog sayti generatori — v2 (ko'p sahifali, SEO uchun 11 ta indekslanadigan URL)
import json, html, re, datetime, os, shutil

IT = json.load(open("/tmp/soff_items.json"))
BASE = "https://pharmexpert.github.io/soff"
SELLER = "https://soff.uz/user/506668"
TODAY = datetime.date.today().isoformat()

# ---------------------------------------------------------------- kategoriyalar
KAT = [
 ("referat-kurs-ishi", "Ilmiy ish, referat va kurs ishi",
  ["referat mavzusi","kurs ishi mavzusi","mustaqil ish mavzusi","mustaqil ish topshirig","bitiruv malakaviy","ilmiy ish:","iqtibos va adabiyotlar","loyiha ishi","ilmiy maqola","internetdan ma'lumot","individual rivojlanish rejasi","metodik kundalik"],
  "Referat, kurs ishi va mustaqil ish uchun tayyor mavzular ro'yxati, reja namunalari va manba yo'riqnomasi; ilmiy maqola yozish, iqtibos uslublari (APA, Vancouver, GOST) va o'qituvchining kasbiy rivojlanish hujjatlari."),
 ("excel", "Excel va biznes vositalari",
  ["excel","dashboard","boshqaruv paneli","xlsx"],
  "Tayyor formulali Excel fayllari: jurnal, tabel, byudjet, tannarx, kalkulyator, hisobot va boshqaruv panellari. Faylni ochasiz, o'z ma'lumotingizni kiritasiz — hisoblar o'zi bajariladi."),
 ("dasturlash", "Dasturlash va IT",
  ["python","javascript","html va css","sql","git va github","c++","algoritm","dasturlash","sun'iy intellekt","kompyuter tarmoq","qr kod","shifrlar va kriptografiya","ma'lumotlarni vizuallash","elektron jadval"],
  "Python, JavaScript, HTML/CSS, SQL, Git, algoritmlar, kompyuter tarmoqlari va kriptografiya asoslari bo'yicha o'quv materiallari, shpargalkalar va amaliy topshiriqlar."),
 ("til-va-imlo", "Til va imlo",
  ["ingliz tili","nemis tili","rus tili","ona tili","imlo","ielts","lug'at","alifbo","tarjima","nutq madaniyati"],
  "Ingliz, nemis, rus va ona tili bo'yicha lug'at, grammatika va imlo qoidalari, IELTS tayyorgarligi, alifbo va nutq madaniyati materiallari."),
 ("testlar", "Mavzulashtirilgan testlar",
  ["mavzulashtirilgan test","ta test","test, javoblar","test javoblari","test tuzish"],
  "5-11-sinflar va kollej uchun fanlar bo'yicha mavzulashtirilgan test to'plamlari — javoblar kaliti bilan. Nazorat ishi, takrorlash darsi va DTM ga tayyorgarlik uchun."),
 ("dars-ishlanmalar", "Dars ishlanmalar va tadbir ssenariylari",
  ["dars ishlanma","ochiq dars","ssenariy","tadbir"],
  "Ochiq dars va kundalik darslar uchun to'liq dars ishlanmalari — maqsad, jihoz, bosqichlar va baholash mezonlari bilan; maktab bayramlari uchun tayyor tadbir ssenariylari."),
 ("hisob-kitob", "Hisob-kitob qo'llanmalari",
  ["hisoblari","hisobi —","hisob-kitob","kalkulyator","smeta","o'lchash, xatolik","laboratoriya ishlari"],
  "Amaliy hisoblar bo'yicha qo'llanmalar: har bir son dastur yordamida hisoblanib, teskari amal bilan qayta tekshirilgan. Tekshiruvlar soni va har bir ma'lumotning manba havolasi hujjat ichida ko'rsatilgan."),
 ("fizika", "Fizika",
  ["fizika","mexanizm","bosim, arximed","termokimyo","tebranish","elektromagnet","optika","yadro","tovush","issiqlik"],
  "Fizika fanidan ma'lumotnomalar, formulalar, laboratoriya ishlari va amaliy hisob qo'llanmalari: mexanika, issiqlik, optika, elektromagnetizm, tebranishlar va yadro fizikasi."),
 ("kimyo-biologiya", "Kimyo va biologiya",
  ["kimyo","molyar","eruvchanlik","kinetika","elektroliz","valentlik","biologiya","genetika","mikrobiologiya","populyatsiya","inson organizmi","anatomiya","botanika","zoologiya"],
  "Kimyo va biologiya fanlaridan jadvallar, ma'lumotnomalar va masala yechish qo'llanmalari: molyar massalar, eruvchanlik, kinetika, elektroliz, genetika va inson organizmi."),
 ("matematika", "Matematika",
  ["matematik","hosila va integral","geometri","trigonometri","algebra","mantiqiy masala","ehtimol"],
  "Matematikadan ma'lumotnomalar va masala to'plamlari: algebra, geometriya, trigonometriya, hosila va integrallar, ehtimollar nazariyasi, mantiqiy masalalar."),
 ("geografiya-tarix", "Geografiya, tarix va astronomiya",
  ["geografiya","tarix","xarita","davlatlari va poytaxt","yunesko","jahon merosi","astronomiya"],
  "Geografiya, tarix va astronomiya fanlaridan ma'lumotnomalar: xarita o'qish, koordinatalar, dunyo davlatlari, YUNESKO merosi va osmon jismlari hisoblari."),
 ("bogcha", "Bog'cha va maktabgacha ta'lim",
  ["bog'cha","maktabgacha","tarbiyachi","tayyorlov guruhi","6 yosh"],
  "Bog'cha tarbiyachilari va maktabgacha ta'lim muassasalari uchun hujjat shakllari, mashg'ulot ishlanmalari va maktabga tayyorlov guruhi materiallari."),
 ("maktab-boshqaruvi", "Maktab boshqaruvi va rahbariyat hujjatlari",
  ["direktor","rahbari","boshqaruv kengashi","kuzatuv kengashi","nodavlat ta'lim muassasasi","yuqori tashkilot","metodik kengash","metodik birlashma","yillik ish rejasi","ichki nazorat","o'z-o'zini baholash","akkreditatsiya","reyting","seminar","trening","mahorat darsi","metodist","pedagogik ijodiy"],
  "Direktor va o'rinbosarlari uchun: yillik ish rejasi, ichki nazorat, metodik kengash va birlashma hujjatlari, o'z-o'zini baholash, boshqaruv kengashi va seminar-trening tashkil etish shakllari."),
 ("kadrlar-mehnat", "Kadrlar va mehnat hujjatlari",
  ["kadr","xodim","ishga qabul","mehnat shartnoma","attestatsiya","malaka oshirish","tarif","ish haqi","mehnat ta'tili","shtat","lavozim","ish qidirish","bandlik","ishga joylashtirish","odob qoidalari","rezyume","motivatsion xat"],
  "Pedagog kadrlarni tanlash va ishga qabul qilish, mehnat shartnomasi, attestatsiya, malaka oshirish, shtat jadvali, ta'til va lavozim yo'riqnomalari; rezyume va motivatsion xat shablonlari."),
 ("xavfsizlik", "Xavfsizlik, mehnat muhofazasi va sanitariya",
  ["xavfsizlik","mehnat muhofazasi","yong'in","sanitariya","gigiyena","favqulodda","yo'riqnoma","videokuzatuv","shaxsiy ma'lumotlar himoyasi","tibbiyot xonasi","profilaktika","mikroiqlim"],
  "Mehnat muhofazasi va yong'in xavfsizligi yo'riqnomalari, sanitariya-gigiyena talablari, favqulodda vaziyat rejalari, tibbiyot xonasi hujjatlari va shaxsiy ma'lumotlarni himoya qilish shakllari."),
 ("sinf-rahbari", "Sinf rahbari va tarbiyaviy ishlar",
  ["sinf rahbari","tarbiyaviy","ota-ona","o'quvchi","psixolog","to'garak","portfolio","kasb tanlash","davomat","sinf jurnali","sinf boshqaruvi","sinf xonasi"],
  "Sinf rahbari uchun hujjatlar: sinf jurnali, davomat, ota-onalar majlisi, tarbiyaviy soat, o'quvchi portfoliosi, psixolog anketalari, to'garak va kasb tanlash materiallari."),
 ("xojalik-moliya", "Xo'jalik, moliya va inventar",
  ["oshxona","bufet","inventar","xo'jalik","moliya","byudjet","tannarx","buxgalter","pullik ta'lim","homiy","grant","energiya","elektr, issiqlik","kutubxona","sport zali","ustaxona","jonli burchak","shartnoma"],
  "Maktab oshxonasi va bufeti, kutubxona, sport zali va ustaxona hujjatlari, inventar hisobi, pullik xizmatlar, homiylik va grant ishlari, energiya tejash hamda shartnoma namunalari."),
 ("hujjatlar", "Ta'lim muassasasi hujjatlari",
  ["hujjat","shakl","blanka","bayonnoma","buyruq","ariza","reyestr","yozishma","xizmat xati","nizom","komissiya","qabul qilish","rejasi va hisobot","ishchi dastur","silabus"],
  "Maktab, kollej va OTM uchun to'ldirishga tayyor hujjat to'plamlari: buyruq, bayonnoma, ariza, reyestr, xizmat xati va nizom namunalari. Har bir to'plamda 12-18 ta Word shakli va to'ldirilgan namuna bor."),
 ("malumotnomalar", "Fan ma'lumotnomalari va jadvallar",
  ["ma'lumotnoma","formulalar","jadval","konspekt","qo'llanma","asoslari","raqamlarda","nota savodxonligi","shaxmat","o'qish texnikasi","xotira","audio"],
  "Fanlar bo'yicha formulalar, jadvallar, konspektlar va qo'llanmalar — DTM ga tayyorgarlik, takrorlash va sinfda ko'rgazmali material sifatida ishlatiladi."),
]
BOSHQA = ("boshqa", "Taqdimot, dizayn va boshqa materiallar", [],
  "Taqdimot va infografika shablonlari, dizayn materiallari hamda yuqoridagi yo'nalishlarga kirmagan, lekin ta'lim muassasalari xodimlari uchun foydali bo'lgan boshqa tayyor materiallar.")

def kat(t):
    low = t.lower()
    for slug, nom, keys, d in KAT:
        for k in keys:
            if k in low:
                return slug
    return BOSHQA[0]

META = {s: (n, d) for s, n, k, d in KAT}
META[BOSHQA[0]] = (BOSHQA[1], BOSHQA[3])

def qisqa(t):
    s = re.split(r"\s+[—–-]\s+", t)[0]
    s = re.sub(r"\s*\(.*$", "", s).strip()
    return s if len(s) > 3 else t[:70]

def izoh(t):
    p = re.split(r"\s+[—–-]\s+", t, maxsplit=1)
    s = p[1] if len(p) > 1 else ""
    s = re.sub(r"\(PDF \+ Word\)|\(Word\+PDF\)|\(Excel\)", "", s).strip(" ·,")
    return s[:170]

groups = {}
for it in IT:
    groups.setdefault(kat(it["title"]), []).append(it)
order = [s for s, n, k, d in KAT] + [BOSHQA[0]]
order = [o for o in order if o in groups]
for o in order:
    groups[o].sort(key=lambda x: -x["views"])

TOP = sorted(IT, key=lambda x: -x["views"])[:24]
OGIMG = TOP[0]["poster"]

def purl(it):
    return "https://soff.uz/product/" + it["slug"]

def nar(n):
    return format(n, ",").replace(",", " ")

# ---------------------------------------------------------------- umumiy qismlar
CSS = """*{box-sizing:border-box}
body{margin:0;font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#17202a;background:#f6f8fa}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
header{background:linear-gradient(135deg,#1F4E79,#143A5C);color:#fff;padding:40px 0 32px}
header h1{margin:0 0 10px;font-size:clamp(22px,4vw,37px);line-height:1.2}
header p{margin:0 0 18px;font-size:clamp(15px,2vw,18px);opacity:.93;max-width:780px}
.crumb{font-size:13.5px;opacity:.85;margin:0 0 14px}
.crumb a{text-decoration:underline}
.stats{display:flex;gap:26px;flex-wrap:wrap;margin-bottom:20px}
.stat b{display:block;font-size:25px}
.stat span{font-size:13px;opacity:.85}
.cta{display:inline-block;background:#00B14F;color:#fff;padding:12px 24px;border-radius:9px;font-weight:600}
.cta:hover{background:#009a44}
.searchbar{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid #e3e8ee;padding:12px 0;box-shadow:0 1px 6px rgba(0,0,0,.05)}
#q{width:100%;padding:13px 16px;font-size:16px;border:2px solid #d5dde5;border-radius:10px;outline:none}
#q:focus{border-color:#1F4E79}
#res{font-size:13px;color:#5a6b7c;margin-top:7px}
.intro{background:#fff;border:1px solid #e3e8ee;border-radius:12px;padding:20px 22px;margin:22px 0 6px}
.intro h2{margin:0 0 10px;font-size:20px;color:#1F4E79}
.intro p{margin:0 0 12px;color:#3c4a5a}
.il{margin:0 0 12px;padding-left:20px;color:#3c4a5a}
.il li{margin-bottom:7px}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0 6px}
.chip{background:#fff;border:1px solid #d9e1e8;padding:7px 13px;border-radius:20px;font-size:13.5px}
.chip b{color:#1F4E79}
.chip:hover{border-color:#1F4E79}
.sec{margin:32px 0}
.sec h2{font-size:21px;margin:0 0 14px;color:#1F4E79;border-bottom:2px solid #e3e8ee;padding-bottom:8px}
.cnt{font-size:13px;font-weight:400;color:#7b8a99}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(228px,1fr));gap:14px;grid-auto-rows:1fr}
.c{display:flex;background:#fff;border:1px solid #e3e8ee;border-radius:11px;overflow:hidden;transition:.15s}
.c:hover{border-color:#1F4E79;box-shadow:0 4px 14px rgba(31,78,121,.13);transform:translateY(-2px)}
.cl{display:flex;flex-direction:column;width:100%}
.cp{width:100%;height:auto;aspect-ratio:4/5;object-fit:contain;background:#fff;border-bottom:1px solid #eef2f6;display:block}
.cb{padding:11px 12px 12px;flex:1;display:flex;flex-direction:column}
.ct{font-size:14.5px;margin:0 0 6px;line-height:1.35}
.cd{font-size:12.5px;color:#5a6b7c;margin:0 0 10px;line-height:1.4}
.cf{display:flex;justify-content:space-between;align-items:center;font-size:13px;margin-top:auto;padding-top:4px}
.cpx{font-weight:700;color:#00954a}
.cg{color:#1F4E79;font-weight:600}
.kgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:15px}
.kc{background:#fff;border:1px solid #e3e8ee;border-radius:12px;padding:17px 18px;transition:.15s;display:flex;flex-direction:column}
.kc:hover{border-color:#1F4E79;box-shadow:0 4px 14px rgba(31,78,121,.13)}
.kc h3{margin:0 0 7px;font-size:17px;color:#1F4E79}
.kc p{margin:0 0 12px;font-size:13.5px;color:#55657a;line-height:1.45;flex:1}
.kc .kn{font-size:13px;color:#00954a;font-weight:700}
.kthumbs{display:flex;gap:6px;margin:0 0 11px}
.kthumbs img{width:48px;height:60px;object-fit:contain;background:#f6f8fa;border:1px solid #eef2f6;border-radius:5px}
#sr{margin:14px 0 0}
#sr a{display:block;background:#fff;border:1px solid #e3e8ee;border-radius:9px;padding:10px 13px;margin-bottom:7px;font-size:14px}
#sr a:hover{border-color:#1F4E79}
#sr .sp{color:#00954a;font-weight:700;font-size:13px}
details{background:#fff;border:1px solid #e3e8ee;border-radius:9px;padding:12px 15px;margin-bottom:9px}
summary{font-weight:600;cursor:pointer}
details p{margin:9px 0 0;color:#44546a}
footer{background:#143A5C;color:#cfe0ee;padding:30px 0;margin-top:42px;font-size:14px}
footer a{color:#9ecbf0}
.fnav{display:flex;gap:14px;flex-wrap:wrap;margin:0 0 14px}
.hid{display:none!important}
.top{position:fixed;right:18px;bottom:18px;background:#1F4E79;color:#fff;width:44px;height:44px;border-radius:50%;display:none;align-items:center;justify-content:center;font-size:20px}"""

ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
        "%3Crect width='32' height='32' rx='7' fill='%231F4E79'/%3E%3Ctext x='16' y='23' font-size='20' "
        "text-anchor='middle' fill='%23fff' font-family='Arial' font-weight='bold'%3ES%3C/text%3E%3C/svg%3E")

def card(it):
    t = html.escape(it["title"])
    return ('<article class="c" data-s="%s">'
            '<a class="cl" href="%s" target="_blank" rel="noopener" title="%s">'
            '<img class="cp" src="%s" alt="%s" loading="lazy" decoding="async" width="240" height="300">'
            '<div class="cb"><h3 class="ct">%s</h3><p class="cd">%s</p>'
            '<div class="cf"><span class="cpx">%s so\'m</span>'
            '<span class="cg">Ko\'rish →</span></div></div></a></article>') % (
        html.escape(it["title"].lower()), purl(it), t, it["poster"] or "",
        html.escape(qisqa(it["title"])), html.escape(qisqa(it["title"])),
        html.escape(izoh(it["title"])), nar(it["price"]))

def footer(extra=""):
    nav = "".join('<a href="%s/%s.html">%s</a>' % (BASE, o, html.escape(META[o][0])) for o in order)
    return ('<footer><div class="wrap">'
            '<div class="fnav">%s</div>'
            '<p><b>Soff.uz sotuvchi do\'koni</b> — barcha materiallar '
            '<a href="%s" target="_blank" rel="noopener">soff.uz/user/506668</a> sahifasida sotiladi. '
            'To\'lov va yuklab olish Soff.uz platformasi orqali amalga oshiriladi.</p>'
            '<p>Bu sahifa — materiallar katalogi. Sotib olish uchun mahsulot nomiga bosing.</p>'
            '%s<p>Oxirgi yangilanish: %s</p></div></footer>'
            '<a class="top" href="#" id="top">↑</a>') % (nav, SELLER, extra, TODAY)

def page(title, desc, canon, head_extra, body, lds):
    ldh = "".join('<script type="application/ld+json">%s</script>' % json.dumps(l, ensure_ascii=False) for l in lds)
    return """<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:locale" content="uz_UZ">
<meta property="og:site_name" content="Soff ta'lim materiallari">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="%s">
%s%s
<style>%s</style>
</head>
<body>
%s
</body>
</html>""" % (html.escape(title), html.escape(desc), canon, html.escape(title), html.escape(desc),
               canon, OGIMG, ICON, ldh, head_extra, CSS, body)

SEARCH_JS = """<script>
var q=document.getElementById('q'),res=document.getElementById('res'),
    cards=document.querySelectorAll('.c'),secs=document.querySelectorAll('.sec');
function run(){
 var v=q.value.trim().toLowerCase();
 if(!v){cards.forEach(function(c){c.classList.remove('hid')});secs.forEach(function(s){s.classList.remove('hid')});res.textContent='';return;}
 var w=v.split(/\\s+/),n=0;
 cards.forEach(function(c){var s=c.dataset.s,ok=w.every(function(x){return s.indexOf(x)>-1});c.classList.toggle('hid',!ok);if(ok)n++;});
 secs.forEach(function(s){if(s.id==='faq')return;s.classList.toggle('hid',s.querySelectorAll('.c:not(.hid)').length===0);});
 res.textContent=n+' ta material topildi';
}
q.addEventListener('input',run);
var tp=document.getElementById('top');
window.addEventListener('scroll',function(){tp.style.display=window.scrollY>600?'flex':'none';});
tp.addEventListener('click',function(e){e.preventDefault();window.scrollTo({top:0,behavior:'smooth'});});
</script>"""

# ---------------------------------------------------------------- 1) BOSH SAHIFA
IDX = [{"t": x["title"], "u": purl(x), "p": x["price"], "k": META[kat(x["title"])][0]} for x in IT]

kcards = []
for o in order:
    lst = groups[o]
    nom, d = META[o]
    th = "".join('<img src="%s" alt="" loading="lazy" width="48" height="60">' % (i["poster"] or "")
                 for i in lst[:4])
    kcards.append('<a class="kc" href="%s/%s.html"><h3>%s</h3><div class="kthumbs">%s</div>'
                  '<p>%s</p><div class="kn">%d ta material →</div></a>'
                  % (BASE, o, html.escape(nom), th, html.escape(d), len(lst)))

chips = "".join('<a class="chip" href="%s/%s.html">%s <b>%d</b></a>' % (BASE, o, html.escape(META[o][0]), len(groups[o]))
                for o in order)

faq = [
 ("Materiallar qanday formatda?",
  "Har bir mahsulot PDF va Word (DOCX) formatida, ba'zilari Excel (XLSX) ko'rinishida. Yuklab olgandan keyin o'zingiz tahrirlashingiz mumkin."),
 ("Sotib olish qanday amalga oshiriladi?",
  "Mahsulot nomiga bosasiz — Soff.uz saytidagi sahifa ochiladi. To'lov va yuklab olish o'sha yerda, Soff.uz orqali bajariladi."),
 ("Narxlar qancha?",
  "Ko'pchilik qo'llanmalar 9 500 so'm, hujjat to'plamlari 9 000 so'mdan, Excel vositalari 16 500 so'mdan boshlanadi. Aniq narx har bir mahsulot sahifasida ko'rsatilgan."),
 ("Hisob-kitob qo'llanmalaridagi sonlar ishonchlimi?",
  "Ha. Har bir qo'llanmadagi hisoblar dastur yordamida bajarilgan va teskari amal bilan qayta tekshirilgan; tekshiruvlar soni mahsulot tavsifida ko'rsatilgan. Har bir bo'lim uchun manba havolasi hujjat ichida beriladi."),
 ("Yangi mahsulotlar qo'shiladimi?",
  "Ha, to'plam muntazam to'ldirilib boriladi. Hozirda %d ta tasdiqlangan material mavjud." % len(IT)),
]
faq_html = "".join('<details><summary>%s</summary><p>%s</p></details>' % (html.escape(a), html.escape(b)) for a, b in faq)

DESC = ("O'qituvchilar va ta'lim muassasalari uchun %d ta tayyor material: hujjat shakllari va blankalar, "
        "mavzulashtirilgan testlar, fan ma'lumotnomalari, tekshirilgan hisob-kitob qo'llanmalari va Excel "
        "vositalari. PDF + Word, darhol yuklab olinadi." % len(IT))

ld_list = {"@context": "https://schema.org", "@type": "ItemList",
           "name": "Soff.uz — ta'lim shablonlari va qo'llanmalari", "numberOfItems": len(IT),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": qisqa(x["title"]), "url": purl(x)}
                               for i, x in enumerate(TOP[:12])]}
ld_org = {"@context": "https://schema.org", "@type": "Organization", "name": "Soff ta'lim materiallari",
          "url": BASE + "/", "sameAs": [SELLER, "https://soff.uz"]}
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}}
                         for a, b in faq]}
ld_site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Soff ta'lim materiallari",
           "url": BASE + "/", "inLanguage": "uz"}

home_body = """<header><div class="wrap">
 <h1>O'qituvchilar uchun tayyor ta'lim materiallari</h1>
 <p>Hujjat shakllari va blankalar, mavzulashtirilgan testlar, fan ma'lumotnomalari, tekshirilgan hisob-kitob qo'llanmalari va Excel vositalari. Barchasi PDF va Word formatida — yuklab oling va o'zingizga moslang.</p>
 <div class="stats">
  <div class="stat"><b>%d</b><span>tayyor material</span></div>
  <div class="stat"><b>%d</b><span>yo'nalish</span></div>
  <div class="stat"><b>9 000</b><span>so'mdan boshlab</span></div>
  <div class="stat"><b>PDF + Word</b><span>tahrirlanadi</span></div>
 </div>
 <a class="cta" href="%s" target="_blank" rel="noopener">Soff.uz dagi to'liq do'konni ochish</a>
</div></header>

<div class="searchbar"><div class="wrap">
 <input id="q" type="search" placeholder="Qidiring: fizika, dars ishlanma, 8-sinf, hujjatlar, Excel…" autocomplete="off">
 <div id="res"></div>
 <div id="sr"></div>
</div></div>

<div class="wrap">
 <section class="intro">
  <h2>Bu sahifada nima bor</h2>
  <p>Bu yerda O'zbekiston maktablari, bog'chalari, kollej va oliy ta'lim muassasalari xodimlari uchun tayyorlangan %d ta material bir joyga to'plangan. Har bir material Soff.uz platformasida sotiladi — nomiga bosing, o'sha yerda tanishib chiqib sotib olasiz.</p>
  <p>Yuqoridagi qidiruv maydoni butun to'plam bo'yicha ishlaydi: fan nomi, sinf raqami yoki hujjat turini yozing. Yo'nalish bo'yicha ko'rish uchun quyidagi bo'limlardan birini tanlang.</p>
  <p>Barcha fayllar yuklab olingandan keyin tahrirlanadi: maktab nomi, sana va ma'lumotlarni o'zingiz qo'yasiz.</p>
 </section>

 <section class="sec"><h2>Yo'nalishlar</h2><div class="kgrid">%s</div></section>

 <section class="sec" id="ommabop"><h2>Eng ko'p ko'rilgan materiallar <span class="cnt">%d ta</span></h2>
  <div class="grid">%s</div></section>

 <section class="sec" id="faq"><h2>Ko'p so'raladigan savollar</h2>%s</section>
</div>
%s
<script>var D=%s;</script>
<script>
var q=document.getElementById('q'),res=document.getElementById('res'),sr=document.getElementById('sr');
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;');}
function nf(n){return String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g,' ');}
function run(){
 var v=q.value.trim().toLowerCase();
 if(!v){sr.innerHTML='';res.textContent='';return;}
 var w=v.split(/\\s+/);
 var hit=D.filter(function(x){var s=x.t.toLowerCase();return w.every(function(y){return s.indexOf(y)>-1});});
 res.textContent=hit.length+' ta material topildi'+(hit.length>40?' (birinchi 40 tasi ko\\'rsatilmoqda)':'');
 sr.innerHTML=hit.slice(0,40).map(function(x){
   return '<a href="'+x.u+'" target="_blank" rel="noopener">'+esc(x.t)+'<br><span class="sp">'+nf(x.p)+" so'm · "+esc(x.k)+'</span></a>';
 }).join('');
}
q.addEventListener('input',run);
var tp=document.getElementById('top');
window.addEventListener('scroll',function(){tp.style.display=window.scrollY>600?'flex':'none';});
tp.addEventListener('click',function(e){e.preventDefault();window.scrollTo({top:0,behavior:'smooth'});});
</script>""" % (len(IT), len(order), SELLER, len(IT), "".join(kcards), len(TOP),
                "".join(card(i) for i in TOP), faq_html, footer(), json.dumps(IDX, ensure_ascii=False))

HOME = page("Ta'lim shablonlari va qo'llanmalari — %d ta tayyor material | O'qituvchilar uchun" % len(IT),
            DESC, BASE + "/", "", home_body, [ld_site, ld_list, ld_org, ld_faq])
open("index.html", "w").write(HOME)

# ---------------------------------------------------------------- 2) KATEGORIYA SAHIFALARI
for o in order:
    lst = groups[o]
    nom, d = META[o]
    pmin = min(x["price"] for x in lst)
    title = "%s — %d ta tayyor material (PDF + Word) | O'qituvchilar uchun" % (nom, len(lst))
    desc = (d + " Jami %d ta material, %s so'mdan boshlab. Soff.uz orqali darhol yuklab olinadi." % (len(lst), nar(pmin)))[:300]
    canon = "%s/%s.html" % (BASE, o)
    ld_b = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Bosh sahifa", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": nom, "item": canon}]}
    ld_l = {"@context": "https://schema.org", "@type": "ItemList", "name": nom, "numberOfItems": len(lst),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": qisqa(x["title"]), "url": purl(x)}
                                for i, x in enumerate(lst[:12])]}
    boshqa = "".join('<a class="chip" href="%s/%s.html">%s <b>%d</b></a>' % (BASE, z, html.escape(META[z][0]), len(groups[z]))
                     for z in order if z != o)
    body = """<header><div class="wrap">
 <p class="crumb"><a href="%s/">Bosh sahifa</a> › %s</p>
 <h1>%s</h1>
 <p>%s</p>
 <div class="stats">
  <div class="stat"><b>%d</b><span>material</span></div>
  <div class="stat"><b>%s</b><span>so'mdan</span></div>
  <div class="stat"><b>PDF + Word</b><span>tahrirlanadi</span></div>
 </div>
 <a class="cta" href="%s" target="_blank" rel="noopener">Soff.uz dagi do'konni ochish</a>
</div></header>

<div class="searchbar"><div class="wrap">
 <input id="q" type="search" placeholder="Shu bo'lim ichida qidiring…" autocomplete="off">
 <div id="res"></div>
</div></div>

<div class="wrap">
 <section class="sec"><h2>%s <span class="cnt">%d ta</span></h2><div class="grid">%s</div></section>
 <section class="sec"><h2>Boshqa yo'nalishlar</h2><div class="chips">%s</div></section>
</div>
%s
%s""" % (BASE, html.escape(nom), html.escape(nom), html.escape(d), len(lst), nar(pmin), SELLER,
         html.escape(nom), len(lst), "".join(card(i) for i in lst), boshqa, footer(), SEARCH_JS)
    open(o + ".html", "w").write(page(title, desc, canon, "", body, [ld_b, ld_l]))

# ---------------------------------------------------------------- 3) SITEMAP / ROBOTS
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      '<url><loc>%s/</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>' % (BASE, TODAY)]
for o in order:
    sm.append('<url><loc>%s/%s.html</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>'
              % (BASE, o, TODAY))
sm.append('</urlset>')
open("sitemap.xml", "w").write("\n".join(sm))
open("robots.txt", "w").write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
open(".nojekyll", "w").write("")

print("index.html %d bayt | mahsulot %d | sahifa %d" % (len(HOME), len(IT), len(order) + 1))
for o in order:
    print("  %-18s %4d  %8d bayt  %s/%s.html" % (o, len(groups[o]), os.path.getsize(o + ".html"), BASE, o))
