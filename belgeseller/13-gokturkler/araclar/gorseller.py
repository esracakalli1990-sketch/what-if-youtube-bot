"""Göktürkler: görseller (Commons), stok videolar (Pexels) ve kapaklar.
IMAGES: üç inceleme turundan (commons_adaylar.json) seçildi, 23 Aralık. Hepsi CC0 / kamu malı / CC BY / CC BY-SA.
Gerçek kişi fotoğrafı yalnızca arşiv portresidir (Thomsen, Radloff); yapay zekâ yüzü yok.
Haç, hilal-yıldız ve Budist duvar resmi içeren görseller bilinçli olarak alınmadı.
Not: mum_isigi ve kurak_toprak kullanılmaz (kullanıcı kararı, AJAN_DERSLERI §9)."""

W = {"min_width": 800}

IMAGES = {
    "dunya": {"commons": "File:Whole world - land and oceans 12000.jpg", "original": True},
    # ── Yazıtlar ──
    "yazit_kt": {"commons": "File:Kultigin Monument of Orkhon Inscriptions.jpeg", **W},
    "yazit_kt_muze": {"commons": "File:Kultegin.jpg", **W},
    "yazit_kt_eski": {"commons": "File:Kultegin monument Mongolia.JPG", **W},
    "yazit_kt2": {"commons": "File:Monument to Kultegin 02.jpg", **W},
    "yazit_kopya": {"commons": "File:Turkic Stele of Koltegin, Replica (34902007803).jpg", **W},
    "yazit_runik": {"commons": "File:Астана, нацмузей, стела.jpg", **W},
    "yazit_bilge": {"commons": "File:Stella of Bilge Kagan 01.jpg", **W},
    "yazit_bilge_eski": {"commons": "File:Bilge Khagan monument Mongolia.JPG", **W},
    "yazit_gazi": {"commons": "File:Gok turk Epigraph Copy in Gazi University Ankara.jpg", **W},
    "yazit_cizim": {"commons": "File:AppelgrenKivalo1931Abb331.png", **W},
    "tonyukuk_alan": {"commons": "File:Bilge Tonyukuk - Orkhon Inscriptions.jpeg", **W},
    "tonyukuk_eski": {"commons": "File:TonyukukStele.jpg", **W},
    "tonyukuk_yakin": {"commons": "File:TonyukukInscriptions (9).jpg", **W},
    "tonyukuk_aksam": {"commons": "File:TonyukukInscriptions (3).jpg", **W},
    "tonyukuk_tek": {"commons": "File:TonyukukInscriptions (12).jpg", **W},
    "tonyukuk_satir": {"commons": "File:Tonyukuk Inscription.png", **W},
    "bugut": {"commons": "File:Bugut.jpg", **W},
    "karabalgasun": {"commons": "File:Karabalgasun inscription - Reconstruction of the stele Heikel 1892 plate III.jpg", **W},
    # ── Kül Tigin başı ──
    "bas_kt": {"commons": "File:Kul-tegin head (2023-03-07) 01.jpg", **W},
    "bas_kt2": {"commons": "File:Kul-tegin head (2023-03-07) 02.jpg", **W},
    "bas_kt3": {"commons": "File:Turkic Head of Koltegin Statue (35324303410).jpg", **W},
    "bas_kt4": {"commons": "File:Kultegin Kagan.jpg", **W},
    # ── Bilge Kağan hazinesi (Moğolistan Ulusal Tarih Müzesi) ──
    "tac": {"commons": "File:Crown National History Museum of Mongolia.jpg", **W},
    "geyik": {"commons": "File:Turkic Silver & Gold Deer.jpg", **W},
    "geyik2": {"commons": "File:Turkic Silver & Gold Deer (35672026676).jpg", **W},
    "kemer": {"commons": "File:Turkic Gold Belt Decorations (34869950194).jpg", **W},
    "kemer2": {"commons": "File:Turkic Gold Belt Ornaments (35671983336).jpg", **W},
    "kase": {"commons": "File:Turkic Silver Bowl (34902049243).jpg", **W},
    "testi": {"commons": "File:Turkic Silver Pots (35324353310).jpg", **W},
    # ── Taş heykeller, balballar ──
    "heykel": {"commons": "File:Turkic Stone Statue (34869963064).jpg", **W},
    "heykel2": {"commons": "File:Turkic Stone Statue (34869960614).jpg", **W},
    "heykel_kz": {"commons": "File:Turkic statue, southern Kazakhstan, 6-8th century CE.jpg", **W},
    "balbal": {"commons": "File:Balbal in front of the State History Museum, Bishkek.jpg", **W},
    "burana": {"commons": "File:Burana, Kyrgyzstan (44662000081).jpg", **W},
    "burana2": {"commons": "File:Burana, Kyrgyzstan (29724205397).jpg", **W},
    "tas_adam": {"commons": "File:Turkic stone man.JPG", **W},
    "tas_adam2": {"commons": "File:Uigar man stone - panoramio.jpg", **W},
    # ── Manzara ──
    "orhon": {"commons": "File:202408 Orkhon Valley 05.jpg", **W},
    "orhon_selale": {"commons": "File:The Ulaan Tsutgalan waterfall (39129347235).jpg", **W},
    "yurt": {"commons": "File:Mongolian yurt in steppe.jpg", **W},
    "yaban_at": {"commons": "File:Khomyn Tal.jpg", **W},
    "bozkir_yol": {"commons": "File:Mongolian Steppes (8367791445).jpg", **W},
    "bozkir_yesil": {"commons": "File:Grasslands-menggu.jpg", **W},
    "hangay": {"commons": "File:Tarvagatai Mountains in Khangai range.jpg", **W},
    "ajbogd": {"commons": "File:Aj Bogd mountain from Altai soum.jpg", **W},
    "altay": {"commons": "File:Valley of the river Akkol in the Altai Mountains, Russia.jpg", **W},
    "altay2": {"commons": "File:Altai reserve. The object of UNESCO world heritage site Golden mountains of Altai.jpg", **W},
    "altay3": {"commons": "File:Lake Akkul, Altai Republic, Russia.jpg", **W},
    "altay4": {"commons": "File:Aleksandr Kozlovskii 2014-11-11 (Unsplash ZMOJit6rI6M).jpg", **W},
    # ── Soğd, Afrasiyab ──
    "beyler": {"commons": "File:Göktürk Giysili Beyler, Pancikent (Panjakent)-Tacikistan.jpg", **W},
    "afr_kuzey": {"commons": "File:Afrasiab. North wall of the Hall of the Ambassadors. 7th century CE.jpg", **W},
    "afr_guney": {"commons": "File:Afrasiab. South wall of the Hall of the Ambassadors. 7th century CE.jpg", **W},
    "afr_bati": {"commons": "File:Afrasiab. West wall of the Hall of the Ambassadors. Mid 7th century CE.jpg", **W},
    "afr_alay": {"commons": "File:Afrasiab - details from The Ambassadors' Painting 3 - great procession.JPG", **W},
    "afr_detay": {"commons": "File:Afrasiab - details from The Ambassadors' Painting 2.JPG", **W},
    "afr_muze": {"commons": "File:Afrasiab murals Afrasiab Museum Samarkand Uzbekistan May 2026 Ph Khusen Rustamov- 03.jpg", **W},
    "sogd_ziyafet": {"commons": "File:S4-2-Banqueters-rhyton-1585x1600.jpg", **W},
    # ── Çin ──
    "li_xian": {"commons": "File:Li Xian's tomb, ambassadors.jpg", **W},
    "tang_atli": {"commons": "File:Figure, horse and rider (AM 1941.137-3).jpg", **W},
    "tang_atli2": {"commons": "File:MET 184527.jpg", **W},
    "tang_at": {"commons": "File:Caparisoned horse, Shaanxi or Henan province, China, Tang dynasty, 675-750 AD, earthenware with sancai glaze - Portland Art Museum - Portland, Oregon - DSC08396.jpg", **W},
    "tang_sancai": {"commons": "File:Tang Sancai Horse and Rider 01.jpg", **W},
    # ── İran, Akhunlar ──
    "eftalit": {"commons": "File:Une drachme des Huns Hephtalites (32965270281).jpg", **W},
    "eftalit2": {"commons": "File:HephthaliteCoin.jpg", **W},
    "sasani_tabak": {"commons": "File:Gilded silver plate depicting a royal hunting scene, Sasanian period, LACMA AC1999.130.1.jpg", **W},
    "sasani_tabak2": {"commons": "File:Sasanian Gilt Silver Plate, from Northern Wei 504 CE tomb.jpg", **W},
    # ── Bilim insanları ──
    "thomsen": {"commons": "File:Vilhelm Thomsen, 1912.jpg", **W},
    "thomsen2": {"commons": "File:Vilhelm Thomsen 1912.jpg", **W},
    "radloff": {"commons": "File:Radlof V.V..jpg", **W},
}

STOCK = {
    "bozkir": {"q": "mongolia steppe grassland wind", "id": 4818803},
    "bozkir_at": {"q": "mongolia steppe grassland wind", "id": 9949349},
    "at_suru": {"q": "horses herd running steppe", "id": 27979821},
    "at_suru2": {"q": "horses herd running steppe", "id": 27979826},
    "altay": {"q": "altai mountains snow peaks", "id": 8761176},
    "altay2": {"q": "altai mountains snow peaks", "id": 8761038},
    "demirci": {"q": "blacksmith forge sparks hammer", "id": 38103748},
    "kervan": {"q": "camel caravan desert", "id": 4797157},
    "irmak": {"q": "river valley sunset mongolia", "id": 13694500},
    "firtina": {"q": "storm clouds over grassland", "id": 11312125},
    "firtina2": {"q": "storm clouds over grassland", "id": 31032718},
    "kar": {"q": "snowstorm steppe", "id": 20028183},
    "kartal": {"q": "eagle flying mountains", "id": 26077945},
    "cadir": {"q": "yurt mongolia", "id": 4124902},
    "tas_oyma": {"q": "stone carving chisel hands", "id": 4457895},
    "mesale": {"q": "torch fire night", "id": 30493711},
}

THUMBS = [
    {"sablon": "v2", "arka_plan": "yazit_kt", "arka_plan_kadraj": "50% 40%", "hale": "transparent",
     "line1": "Türk adı", "line2": "ilk kez taşta", "vurgu": "#FFC83D"},
    {"sablon": "v2", "arka_plan": "tac", "arka_plan_kadraj": "50% 45%", "hale": "transparent",
     "line1": "Demirci köleden", "line2": "imparatorluğa", "vurgu": "#FFC83D"},
    {"sablon": "v2", "arka_plan": "tonyukuk_aksam", "arka_plan_kadraj": "50% 50%", "hale": "transparent",
     "line1": "17 kişiyle", "line2": "devlet kurdu", "vurgu": "#FF5A3C"},
]
