"""Tutankamon — çekim listesi (gerçek ses süreleriyle, 20 Aralık).
Anahtar "bölüm.paragraf". Gerçek fotoğraflar (i), Pexels mekân videoları (s), hareketli haritalar (m),
yapay zekâ klipleri (k; ekranda otomatik "Temsili canlandırma" notu, gerçek kişi yüzü yok).
Kullanılmayanlar: mum_isigi, kurak_toprak; mumya ve bebek mumyası fotoğrafları (bilinçli olarak yok)."""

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


KAHIRE = "KAHİRE · MISIR MÜZESİ"

SHOTS = {
    # ── Giriş ──
    "0.0": [s("col_kum", 0), i("vadi_pan", "left", label=("KRALLAR VADİSİ", "LUKSOR · KASIM 1922")), i("vadi", "in"), k(1)],
    "0.1": [i("kv62_ic", "in"), i("taht", "in"), i("maske_3", "in")],
    "0.2": [i("maske_on", "in", label=("TUTANKAMON", "MÖ ~1332–1323")), i("maske_yan", "out")],
    "0.3": [i("hancer", "left"), i("anubis_yerinde", "in"), i("maske_3", "out")],
    # ── I · Güneş Tanrısının Şehri ──
    "1.0": [i("akhenaton_dev", "up", label=("AKHENATON", "KARNAK'TAN DEV HEYKEL · " + KAHIRE)), i("akhenaton", "in"), i("aton_aile", "in")],
    "1.1": [m("m_nil"), s("tavan", 0)],
    "1.2": [i("aton_pencere", "left"), i("nefertiti", "in", label=("NEFERTİTİ", "BERLİN · NEUES MUSEUM")),
            i("talatat", "in")],
    "1.3": [k(3), i("amarna_plan", "in", label=("AMARNA", "ANTİK AHETATON"))],
    # ── II · Çocuk Kral ──
    "2.0": [i("aton_aile", "out"), s("tavan", 0)],
    "2.1": [m("m_donus"), s("toz_isik", 0)],
    "2.2": [i("karnak_hipostil", "up", label=("KARNAK", "LUKSOR · AMON TAPINAĞI")), i("karnak", "in")],
    "2.3": [i("ay_kartus", "in"), i("horemheb", "up", label=("HOREMHEB", "TORİNO · MISIR MÜZESİ")),
            i("ankhesenamun", "in")],
    # ── III · Kısa Bir Saltanat ──
    "3.0": [i("karnak", "out"), s("kabartma", 0)],
    "3.1": [i("araba_sandik", "left", label=("BOYALI SANDIK", KAHIRE)), i("araba", "in")],
    "3.2": [i("yag_mabet", "in"), i("taht_arka", "in")],
    "3.3": [s("nil_gunbatimi", 0), i("maske_yan", "in")],
    # ── IV · Ölümün Gizemi ──
    "4.0": [i("maske_4", "in"), s("toz_isik", 0)],
    "4.1": [i("kv62_lahit", "in"), i("carter_kapi", "in"), i("tabut_altin", "in")],
    "4.2": [i("bekci", "up"), i("esya1", "in"), i("esya2", "left")],
    "4.3": [i("araba", "out"), i("maske_on", "in")],
    # ── V · Hitit Kralına Yazılan Mektup ──
    "5.0": [m("m_hitit"), i("hattusa", "in", label=("HATTUŞA", "HİTİT BAŞKENTİ · ÇORUM"))],
    "5.1": [i("mektup_asur", "in", label=("AMARNA MEKTUBU", "KRALLAR ARASI YAZIŞMA · MÖ 14. YY")),
            i("mektup", "out"), i("yag_mabet", "in")],
    "5.2": [k(8), i("hattusa", "out"), i("mektup", "in")],
    "5.3": [i("ankhesenamun", "in"), i("nefertiti", "out"), i("aton_pencere", "in")],
    # ── VI · Aceleyle Kapanan Mezar ──
    "6.0": [m("m_vadi")],
    "6.1": [i("kv62_giris", "in", label=("KV62", "KRALLAR VADİSİ · LUKSOR")), i("kv62_ic", "in"), i("kv62_alay", "left"), i("ay_agiz", "in"), i("vadi_kv2", "in")],
    "6.2": [k(5), i("kv62_duvar", "in"), i("kv62_alay", "right")],
    "6.3": [k(6), i("esya3", "in"), s("fener_magara", 10), i("kv62_lahit", "out")],
    # ── VII · Adı Silinen Kral ──
    "7.0": [i("ay_altin", "in"), i("horemheb", "in")],
    "7.1": [i("amarna_tahrip", "in"), i("talatat", "left"),
            i("abydos2", "in", label=("ABİDOS KRAL LİSTESİ", "I. SETİ TAPINAĞI")), i("akhenaton", "out")],
    "7.2": [i("vadi", "left"), i("vadi_kv2", "in")],
    "7.3": [s("col_kum", 6), i("vadi_eski", "in")],
    "7.4": [i("deir_kayalik", "left", label=("DEYR EL-BAHRİ", "LUKSOR · 1881")), s("col_kum", 0),
            i("deir_tapinak", "in"), i("vadi_eski", "out")],
    # ── VIII · Carter ve Carnarvon ──
    "8.0": [k(7), i("vadi_eski", "out")],
    "8.1": [i("abydos", "in"), i("kv62_duvar", "left"), s("hiyeroglif", 0), i("vadi_eski", "in")],
    "8.2": [i("carnarvon", "in", label=("LORD CARNARVON", "1866–1923")),
            i("highclere", "left", label=("HIGHCLERE ŞATOSU", "İNGİLTERE")), i("highclere2", "in")],
    "8.3": [s("kazi", 0), i("kv62_giris2", "in", label=("4 KASIM 1922", "KRALLAR VADİSİ")), i("vadi", "right")],
    "8.4": [s("daktilo", 0), i("carnarvon", "out"), i("turist_1923", "in")],
    # ── IX · "Harika Şeyler" ──
    "9.0": [k(2), i("carter_kapi", "in", label=("HOWARD CARTER", "KV62 · 1923"))],
    "9.1": [i("esya1", "left"), i("bekci2", "in"), i("carter_mabet", "in")],
    "9.2": [i("esya2", "in"), i("araba", "left"), i("yelpaze", "in")],
    "9.3": [i("taht_arka", "in", label=("ALTIN TAHT", KAHIRE)), i("taht_cift", "in"), i("taht", "out")],
    "9.4": [i("anubis_yerinde", "in", label=("ANUBİS", "HAZİNE ODASI · 1926")), i("anubis", "up"),
            i("kanopik", "in"), i("kanopik2", "in")],
    "9.5": [i("turist_1923", "out"), s("hiyeroglif", 0)],
    # ── X · Altın Maske ──
    "10.0": [i("carter_mabet", "in", label=("GÖMÜ ODASI", "ŞUBAT 1923")), i("kv62_lahit", "in"), s("toz_isik", 2)],
    "10.1": [i("lahit_tas", "up"), i("tabut_loc", "in"), s("tavan", 8)],
    "10.2": [i("tabut_altin", "in"), i("maske_on", "in", label=("ALTIN MASKE", "~10 KG ALTIN · " + KAHIRE))],
    "10.3": [i("maske_3", "out"), i("maske_yan", "in")],
    "10.4": [s("toz_isik", 0), i("kv62_lahit", "out"), i("lahit_altin", "in")],
    "10.5": [i("maske_4", "up"), i("maske_on", "out"), i("maske_3", "in"), s("tavan", 0), i("maske_yan", "in")],
    # ── XI · Lanetin Gerçeği ──
    "11.0": [i("carnarvon", "out"), s("nil_gunbatimi", 0), i("highclere", "in")],
    "11.1": [s("fener_magara", 0), i("anubis_yerinde", "out"), i("maske_4", "in"), s("toz_isik", 6)],
    "11.2": [i("carter_kapi", "out"), i("carter_mabet", "in")],
    "11.3": [i("esya3", "in"), i("pektoral", "in"), i("yelpaze", "out")],
    "11.4": [i("turist_1923", "in"), s("tavan", 3), i("maske_yan", "out")],
    # ── XII · Göktaşından Hançer ──
    "12.0": [i("hancer_altin", "up", label=("ALTIN KINLI HANÇER", KAHIRE)), i("hancer", "left")],
    "12.1": [k(4), s("yildiz", 0), i("hancer", "in")],
    "12.2": [m("m_hancer"), i("mektup_asur", "in"), i("hancer_sergi", "in")],
    "12.3": [i("hattusa", "in"), i("hancer_altin", "out")],
    # ── Kapanış ──
    "13.0": [i("kv62_alay", "in"), s("piramit", 10), i("maske_on", "in")],
    "13.1": [i("maske_yan", "in"), s("nil_gunbatimi", 0), i("vadi_pan", "right")],
    "13.2": [s("piramit", 40), i("maske_3", "out")],
}

CARDS = {"1": "aton_aile", "2": "taht_cift", "3": "araba_sandik", "4": "maske_4", "5": "hattusa", "6": "kv62_alay",
         "7": "amarna_tahrip", "8": "vadi_eski", "9": "esya1", "10": "maske_on", "11": "anubis_yerinde",
         "12": "hancer_altin"}
