# Soff.uz katalog sayti

**Jonli manzil:** https://pharmexpert.github.io/soff/
**Repozitoriya:** https://github.com/Pharmexpert/soff
**Google Search Console:** https://search.google.com/search-console?resource_id=https%3A%2F%2Fpharmexpert.github.io%2Fsoff%2F

Bu sayt Soff.uz platformasidagi 506668-raqamli sotuvchi do'konining 730 ta tasdiqlangan
mahsulotiga xaridorlarni yo'naltiradi. Har bir karta to'g'ridan-to'g'ri o'sha mahsulotning
Soff.uz sahifasini ochadi — sayt hech narsa sotmaydi, faqat katalog vazifasini bajaradi.

Sayt 2026-yil 25-dekabr kuni ishga tushirildi, 26-dekabrda 730 ta mahsulotga yangilandi. Google Search Console'da egalik tasdiqlandi
(HTML-fayl usuli), sitemap yuborildi, indeksatsiya so'raldi.

## Tuzilishi — 21 ta indekslanadigan sahifa

Har bir sahifaning o'z `<title>`, meta tavsifi, canonical manzili va JSON-LD
(BreadcrumbList + ItemList) belgilari bor. Bosh sahifada butun to'plam bo'yicha
JavaScript qidiruvi, kategoriya sahifalarida esa shu bo'lim ichida qidiruv ishlaydi.

| Sahifa | Materiallar soni |
|---|---|
| [Bosh sahifa](https://pharmexpert.github.io/soff/) | 730 (qidiruv orqali hammasi) |
| [Excel va biznes vositalari](https://pharmexpert.github.io/soff/excel.html) | 144 |
| [Ta'lim muassasasi hujjatlari](https://pharmexpert.github.io/soff/hujjatlar.html) | 119 |
| [Mavzulashtirilgan testlar](https://pharmexpert.github.io/soff/testlar.html) | 100 |
| [Til va imlo](https://pharmexpert.github.io/soff/til-va-imlo.html) | 41 |
| [Sinf rahbari va tarbiyaviy ishlar](https://pharmexpert.github.io/soff/sinf-rahbari.html) | 41 |
| [Hisob-kitob qo'llanmalari](https://pharmexpert.github.io/soff/hisob-kitob.html) | 35 |
| [Dars ishlanmalar va tadbir ssenariylari](https://pharmexpert.github.io/soff/dars-ishlanmalar.html) | 33 |
| [Fan ma'lumotnomalari va jadvallar](https://pharmexpert.github.io/soff/malumotnomalar.html) | 33 |
| [Kadrlar va mehnat hujjatlari](https://pharmexpert.github.io/soff/kadrlar-mehnat.html) | 30 |
| [Maktab boshqaruvi va rahbariyat hujjatlari](https://pharmexpert.github.io/soff/maktab-boshqaruvi.html) | 27 |
| [Xavfsizlik, mehnat muhofazasi va sanitariya](https://pharmexpert.github.io/soff/xavfsizlik.html) | 19 |
| [Xo'jalik, moliya va inventar](https://pharmexpert.github.io/soff/xojalik-moliya.html) | 19 |
| [Dasturlash va IT](https://pharmexpert.github.io/soff/dasturlash.html) | 16 |
| [Kimyo va biologiya](https://pharmexpert.github.io/soff/kimyo-biologiya.html) | 15 |
| [Fizika](https://pharmexpert.github.io/soff/fizika.html) | 14 |
| [Ilmiy ish, referat va kurs ishi](https://pharmexpert.github.io/soff/referat-kurs-ishi.html) | 11 |
| [Matematika](https://pharmexpert.github.io/soff/matematika.html) | 11 |
| [Geografiya, tarix va astronomiya](https://pharmexpert.github.io/soff/geografiya-tarix.html) | 9 |
| [Bog'cha va maktabgacha ta'lim](https://pharmexpert.github.io/soff/bogcha.html) | 8 |
| [Taqdimot, dizayn va boshqa materiallar](https://pharmexpert.github.io/soff/boshqa.html) | 5 |

## Fayllar

| Fayl | Vazifasi |
|---|---|
| `index.html` | Bosh sahifa — 20 ta yo'nalish kartasi, 24 ta eng ko'p ko'rilgan mahsulot, global qidiruv |
| `<bolim>.html` | 20 ta kategoriya sahifasi |
| `sitemap.xml` | 21 ta URL |
| `robots.txt` | Qidiruv robotlariga ruxsat + sitemap manzili |
| `google4ec424239d20d84d.html` | Google Search Console tasdiqlash fayli — **hech qachon o'chirmang** |
| `gen.py` | Barcha sahifalarni qaytadan yaratuvchi skript |

## Yangi mahsulotlar qo'shilganda

1. Soff API'dan yangi ro'yxatni oling:
   `https://api.soff.uz/api/v1/customer/seller-documents/506668/?type=template&page=N`
   (har sahifada 36 ta tasdiqlangan mahsulot; `count` — umumiy soni)
2. Natijani `/tmp/soff_items.json` ga yozing: har bir yozuv `id`, `title`, `slug`,
   `price`, `poster`, `views` maydonlaridan iborat.
3. `python3 gen.py` — `index.html`, barcha kategoriya sahifalari va `sitemap.xml` qayta yaratiladi.
4. O'zgargan fayllarni https://github.com/Pharmexpert/soff ga yuklang (Add file → Upload files).
5. 1-2 daqiqadan keyin sayt yangilanadi. Sitemap'ni qayta yuborish shart emas —
   Google uni davriy ravishda o'zi qayta o'qiydi.

### Yangi bo'lim qo'shish

`gen.py` dagi `KAT` ro'yxatiga `(slug, nom, kalit_so'zlar, tavsif)` to'rtligini qo'shing.
Tartib muhim: mahsulot birinchi mos kelgan bo'limga tushadi. Keyin skriptni qayta
ishga tushiring va **eski, endi keraksiz `.html` faylni repozitoriydan o'chiring** —
aks holda u saytda qolib ketadi.

## SEO bo'yicha haqiqiy muddatlar

| Muddat | Nima kutish mumkin |
|---|---|
| 1–3 kun | Search Console saytni ko'radi, robot kiradi |
| 1–4 hafta | Sahifalar indeksga tushadi, `site:pharmexpert.github.io/soff` orqali topiladi |
| 1–3 oy | Uzun-dumli so'rovlar bo'yicha chiqa boshlaydi ("ochiq dars ishlanma mehnat 5-sinf") |
| 6+ oy | Keng so'rovlar ("dars ishlanma", "tayyor test") — faqat tashqi havolalar bo'lsa |

**Ochiq aytilsin:** birinchi o'rinni hech kim kafolatlay olmaydi. Eng kuchli omil —
boshqa saytlardan keladigan havolalar (Telegram kanal, Instagram bio, forumlar,
o'qituvchilar guruhlari). Texnik SEO (bu saytda bor) — bu faqat poydevor.

## Indeksatsiya so'rovlari haqida

Search Console'da bir kunda cheklangan sondagi "Запросить индексирование" so'rovi
bajariladi. 25-dekabr kuni kvota 3 ta URL'dan keyin tugadi. Qolgan sahifalar
sitemap orqali o'z-o'zidan topiladi; xohlasangiz keyingi kunlarda qo'lda ham
so'rashingiz mumkin.
