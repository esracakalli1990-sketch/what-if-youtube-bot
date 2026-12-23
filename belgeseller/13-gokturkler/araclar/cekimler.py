"""Göktürkler — çekim listesi (gerçek ses süreleriyle, 23 Aralık).
Anahtar "bölüm.paragraf". Gerçek fotoğraflar (i), Pexels mekân videoları (s), hareketli haritalar (m),
yapay zekâ klipleri (k; Flow ile kullanıcı üretir, ekranda otomatik "Temsili canlandırma" notu, gerçek kişi yüzü yok).
Klipler: 1 kurt (1.1), 2 demirci (1.2), 3 kar fırtınası (2.3), 8 balballar (3.3), 4 yanan ipek (4.1),
5 kağanın otağı (4.4), 7 on yedi atlı (6.0), 6 taşa yazı (8.1)."""

T = {"kes": "cut", "erit": "dissolve", "karart": "black"}


def i(name, move="in", focus=None, tr=None, label=None):
    s = {"image": name, "move": move}
    if focus:
        s["focus"] = list(focus)
    if tr:
        s["transition"] = T[tr]
    if label:
        s["label"] = {"title": label[0], "subtitle": label[1]}
    return s


def s(name, start=0.0, tr=None, label=None):
    x = {"stock": name, "start": float(start)}
    if tr:
        x["transition"] = T[tr]
    if label:
        x["label"] = {"title": label[0], "subtitle": label[1]}
    return x


def m(name, tr="erit"):
    return {"map": name, "transition": T[tr]}


def k(n):
    return {"clip": f"klipler/klip{n}.mp4", "move": "still"}


MUZE = "MOĞOLİSTAN ULUSAL TARİH MÜZESİ"

SHOTS = {
    # ── Giriş ──
    "0.0": [s("bozkir", 0, label=("ORHUN VADİSİ", "MOĞOLİSTAN · 1889")), i("yazit_kt_eski", "up"), i("yazit_kt", "up")],
    "0.1": [i("yazit_runik", "up"), i("tonyukuk_yakin", "left"), i("yazit_kt2", "in")],
    "0.2": [i("bas_kt", "in", label=("KÜL TİGİN", MUZE)), i("tac", "in"), i("afr_alay", "left")],
    "0.3": [i("kemer", "in"), i("tonyukuk_aksam", "in"), i("yazit_bilge", "up")],
    # ── I · Altay'ın Demircileri ──
    "1.0": [s("altay", 0, label=("ALTAY DAĞLARI", "6. YÜZYIL BAŞI")), i("altay2", "in"), i("altay", "left")],
    "1.1": [k(1), i("altay3", "in"), s("altay2", 0), i("geyik", "in")],
    "1.2": [k(2), s("demirci", 0), i("altay4", "in")],
    "1.3": [m("m_bozkir"), i("bozkir_yesil", "in")],
    # ── II · Demirci Kölem ──
    "2.0": [s("at_suru", 0), i("yaban_at", "left"), i("yurt", "in")],
    "2.1": [i("beyler", "in", label=("TÜRK BEYLERİ", "PENCİKENT DUVAR RESMİ")), i("sogd_ziyafet", "in")],
    "2.2": [i("sasani_tabak2", "in", label=("KUZEY WEI DÖNEMİ", "504 TARİHLİ MEZARDAN GÜMÜŞ TABAK")), i("li_xian", "left"), i("heykel", "up")],
    "2.3": [k(3), s("kar", 0), i("burana", "in")],
    "2.4": [i("bugut", "up", label=("BUGUT YAZITI", "MOĞOLİSTAN · 6. YÜZYIL")), i("yazit_kt", "up"), i("heykel2", "in"),
            i("bozkir_yol", "in")],
    # ── III · Doğudan Batıya ──
    "3.0": [s("irmak", 0, label=("ÖTÜKEN", "ORHUN VE HANGAY")), i("orhon", "left"), i("hangay", "in")],
    "3.1": [i("bozkir_yol", "in"), m("m_genisleme"), i("eftalit", "in", label=("AKHUN SİKKESİ", "5.–6. YÜZYIL"))],
    "3.2": [i("eftalit2", "in"), i("sasani_tabak", "in"), s("kartal", 0)],
    "3.3": [k(8), i("balbal", "up", label=("BALBAL", "TÜRK DÖNEMİ TAŞ HEYKEL")), i("burana2", "in")],
    # ── IV · İpek İçin Bizans'a ──
    "4.0": [i("afr_kuzey", "left", label=("AFRASİYAB", "SEMERKANT · 7. YÜZYIL")), i("afr_muze", "in"), s("kervan", 0)],
    "4.1": [i("afr_detay", "in"), k(4), i("sasani_tabak2", "out")],
    "4.2": [i("sasani_tabak", "out", label=("SASANİ GÜMÜŞ TABAĞI", "İRAN")), s("kervan", 10), i("afr_guney", "left")],
    "4.3": [m("m_bizans"), i("afr_alay", "right"), i("afr_bati", "left")],
    "4.4": [k(5), s("cadir", 0), i("kemer2", "in")],
    # ── V · Bölünme ve Esaret ──
    "5.0": [s("firtina", 0), i("heykel_kz", "up"), i("tas_adam", "in")],
    "5.1": [m("m_bolunme"), i("tang_sancai", "in")],
    "5.2": [i("tang_atli", "in", label=("TANG HANEDANI", "ATLI HEYKELCİK · 7. YÜZYIL")), i("tang_atli2", "in"), i("li_xian", "left")],
    "5.3": [i("yazit_runik", "up"), i("yazit_kt_muze", "in"), i("yazit_cizim", "in")],
    "5.4": [s("mesale", 0), i("tang_at", "in"), i("tas_adam2", "in"), s("firtina2", 0)],
    # ── VI · On Yedi Kişiyle ──
    "6.0": [k(7), i("ajbogd", "in")],
    "6.1": [i("yazit_kt2", "up"), i("tonyukuk_satir", "left"), s("at_suru2", 0)],
    "6.2": [i("tonyukuk_alan", "in", label=("TONYUKUK YAZITI", "BAYN TSOKTO · MOĞOLİSTAN")), i("tonyukuk_tek", "up"),
            i("tonyukuk_yakin", "in")],
    "6.3": [m("m_otuken"), i("orhon_selale", "in"), i("orhon", "in")],
    "6.4": [s("bozkir_at", 0), i("yaban_at", "right"), i("hangay", "out")],
    # ── VII · İki Kardeş ──
    "7.0": [i("bas_kt2", "in", label=("KÜL TİGİN", "684–731")), i("yazit_bilge", "up")],
    "7.1": [i("yazit_bilge_eski", "up", label=("BİLGE KAĞAN YAZITI", "ORHUN VADİSİ · 735")), s("at_suru", 5),
            i("yazit_kopya", "up"), i("geyik2", "in")],
    "7.2": [i("tang_at", "out"), i("li_xian", "in"), i("kase", "in")],
    "7.3": [i("tonyukuk_eski", "up"), s("bozkir", 10)],
    # ── VIII · Taşa Yazılan Sözler ──
    "8.0": [i("yazit_kt", "up", label=("KÜL TİGİN YAZITI", "732")), i("yazit_cizim", "in"), i("yazit_kt_muze", "in")],
    "8.1": [k(6), i("yazit_kopya", "in"), s("tas_oyma", 0)],
    "8.2": [i("tonyukuk_satir", "left"), i("yazit_runik", "in"), i("tonyukuk_yakin", "up")],
    "8.3": [i("yazit_kt2", "up"), s("kartal", 0)],
    "8.4": [i("tang_sancai", "in"), i("li_xian", "right"), i("yazit_kt_eski", "up")],
    "8.5": [i("yazit_bilge", "in"), i("tac", "in"), i("yazit_gazi", "up")],
    # ── IX · Yıkılış ──
    "9.0": [s("firtina2", 0), i("yazit_bilge_eski", "in"), i("bas_kt3", "in")],
    "9.1": [m("m_yikilis"), i("tas_adam2", "in")],
    "9.2": [i("karabalgasun", "up", label=("KARABALGASUN", "UYGUR BAŞKENTİ")), s("bozkir", 20), i("orhon", "in")],
    "9.3": [s("irmak", 20), i("balbal", "in"), i("burana", "out")],
    # ── X · Taşların Sırrı ──
    "10.0": [i("yazit_kt_eski", "up"), i("yazit_cizim", "up"), i("radloff", "in", label=("VASİLİY RADLOFF", "1837–1918"))],
    "10.1": [i("yazit_kt2", "in"), i("tonyukuk_satir", "left")],
    "10.2": [i("thomsen", "in", label=("VILHELM THOMSEN", "DANİMARKALI DİLBİLİMCİ")), i("yazit_runik", "up"), i("tonyukuk_satir", "left"), i("thomsen2", "in")],
    "10.3": [i("yazit_kt_muze", "in"), i("yazit_gazi", "up")],
    # ── XI · Toprağın Altındaki Hazine ──
    "11.0": [i("bas_kt", "in", label=("KÜL TİGİN BAŞI", "1958 · ORHUN VADİSİ")), i("bas_kt4", "in")],
    "11.1": [i("bas_kt2", "in"), i("bas_kt3", "in")],
    "11.2": [i("tac", "in", label=("BİLGE KAĞAN HAZİNESİ", "2001 · " + MUZE)), i("geyik", "in"), i("kemer", "left")],
    "11.3": [i("testi", "in"), s("bozkir_at", 5), i("tonyukuk_tek", "in")],
    # ── Kapanış ──
    "12.0": [s("irmak", 40), i("orhon", "in")],
    "12.1": [i("yazit_kt", "up"), i("tonyukuk_aksam", "in"), i("bozkir_yesil", "in")],
    "12.2": [i("yazit_bilge", "in"), s("bozkir", 0)],
}

CARDS = {"1": "altay2", "2": "yaban_at", "3": "orhon", "4": "afr_muze", "5": "tang_atli", "6": "tonyukuk_aksam",
         "7": "bas_kt2", "8": "yazit_kt", "9": "tas_adam2", "10": "yazit_kt_eski", "11": "tac"}
