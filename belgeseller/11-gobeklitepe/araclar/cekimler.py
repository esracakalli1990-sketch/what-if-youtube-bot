"""Göbeklitepe — çekim listesi (gerçek ses süreleriyle, 9 Aralık).
Anahtar "bölüm.paragraf". Gerçek fotoğraflar (i), Pexels mekân videoları (s), hareketli haritalar (m).
Kullanılmayanlar: mum_isigi, kurak_toprak; kafatası fotoğrafı (bilinçli olarak yok)."""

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


MUZE = "ŞANLIURFA ARKEOLOJİ MÜZESİ"

SHOTS = {
    # ── Giriş ──
    "0.0": [s("ova_sabah", 0, label=("ŞANLIURFA", "GÜNEYDOĞU ANADOLU")),
            i("cati_dis", "in", label=("GÖBEKLİTEPE", "ŞANLIURFA")), i("panorama", "right")],
    "0.1": [i("yapi_genel", "in"), i("c_genel", "out"), i("d_genel", "in", (0.5, 0.45))],
    "0.2": [i("d_kemer", "in", (0.5, 0.5)), i("urfa_adami", "in", (0.5, 0.35))],
    "0.3": [i("akbaba", "in", (0.5, 0.4)), i("karahan_genel", "right"), i("karahan_oda", "in")],
    # ── I · Unutulan Tepe ──
    "1.0": [i("tepe_dis", "in"), s("kirsal_tepe", 0), s("kuru_ot", 2)],
    "1.1": [i("kabartma_blok", "in"), i("tepe_yamac", "right"), i("kabartma_2011", "out")],
    "1.2": [m("m_bolge"), s("baraj_golu", 0), i("ataturk_uydu", "in")],
    "1.3": [i("nevali_maket", "in", label=("NEVALI ÇORİ", MUZE)), i("nevali_baslar", "in"), s("baraj_golu", 30)],
    "1.4": [i("schmidt", "in", (0.5, 0.4)), i("tepe_dis", "out"), i("d_cati", "in")],
    # ── II · Buzul Çağından Sonra ──
    "2.0": [s("step_ruzgar", 0), i("bugday_yesil", "in"), s("kuru_ot", 10)],
    "2.1": [i("ceylan", "in"), i("ceylan_surusu", "right"), i("yaban_esek", "left")],
    "2.2": [i("diorama_alet", "in"), i("diorama_tas", "right"), i("muze_salon", "out")],
    "2.3": [m("m_hilal"), s("nehir_ova", 0), i("karacadag_ova", "in")],
    # ── III · Taş Çemberler ──
    "3.0": [i("kazi_alani", "in"), i("cati_panorama", "right"), i("yapi_genel2", "out")],
    "3.1": [i("d_genel", "in", label=("D YAPISI", "GÖBEKLİTEPE")), i("yapi_yakin", "in", (0.5, 0.4)), i("d_cati2", "left")],
    "3.2": [i("c_genel", "in", label=("C YAPISI", "GÖBEKLİTEPE")), i("c_seki", "right"), i("c_genel2", "out")],
    "3.3": [i("plan_hava", "in"), i("kazi_maketi", "right"), i("c_genel3", "out")],
    # ── IV · Taştaki İnsanlar ──
    "4.0": [i("d_yan", "in"), i("d_kabartma", "in", (0.5, 0.5)), i("d_genel", "right")],
    "4.1": [i("d_kemer", "in", (0.5, 0.6)), i("d_tilki", "in"), i("d_tilki2", "right")],
    "4.2": [i("yapi_yakin", "out"), i("d_cati", "in", (0.5, 0.35)), i("yapi_genel2", "left")],
    "4.3": [i("urfa_adami", "in", (0.5, 0.3), label=("URFA ADAMI", MUZE)), i("urfa_yuz", "in"),
            i("urfa_eller", "right"), i("urfa_yakin", "out")],
    # ── V · Taşa Kazınan Hayvanlar ──
    "5.0": [i("b_tilki", "in", label=("B YAPISI", "GÖBEKLİTEPE")), i("c_domuz", "in"), i("domuz_heykel", "right")],
    "5.1": [i("a_genel", "in", label=("A YAPISI", "GÖBEKLİTEPE")), i("a_yilan", "in", (0.5, 0.5)), i("a_okuz", "right")],
    "5.2": [i("akbaba2", "in", label=("AKBABA TAŞI", "43 NUMARALI DİKİLİTAŞ")), i("d_akbaba_ust", "out"),
            i("akbaba", "in", (0.5, 0.35))],
    "5.3": [i("akbaba", "in", (0.4, 0.3)), i("d_akbaba_alt", "right"), i("c_kabartma", "in")],
    # ── VI · Taşları Kim Taşıdı? ──
    "6.0": [i("hayvan_giris", "in"), i("tepe_yamac", "right"), i("f_yapi", "out")],
    "6.1": [i("diorama_alet", "in"), i("diorama_tas", "right"), i("c_kabartma2", "in")],
    "6.2": [i("tas_kap", "in"), i("nevali_kap", "right"), i("karahan_kap", "in")],
    "6.3": [i("karahan_kap", "out"), s("ates_gece", 0), i("muze_salon", "in")],
    # ── VII · Önce Tapınak mı? ──
    "7.0": [i("schmidt2", "in", (0.5, 0.4)), i("panorama", "right"), i("c_genel3", "in")],
    "7.1": [i("cati_panorama", "in"), i("d_genel", "out"), s("gun_batimi_tepe", 0)],
    "7.2": [i("f_yapi2", "in"), i("f_yapi0", "right"), i("c_seki", "out")],
    "7.3": [i("kazi_alani", "out"), i("yapi_genel", "in"), s("gun_batimi_tepe", 0), i("tepe_manzara", "in")],
    # ── VIII · Kafataslarının Sırrı ──
    "8.0": [i("tepe_yamac", "in"), i("c_genel2", "out"), s("kuru_ot", 15)],
    "8.1": [i("nevali_baslar", "in"), i("bas_heykel", "in"), i("karahan_bas", "right")],
    "8.2": [i("bas_heykel", "out"), i("kus_insan", "in"), i("nevali_heykelcik", "right")],
    "8.3": [i("totem", "in", label=("GÖBEKLİTEPE TOTEMİ", MUZE)), i("totem2", "in"), i("nevali_totem", "right")],
    # ── IX · Buğdayın Doğduğu Yer ──
    "9.0": [s("bugday_tarla", 0), i("siyez", "in")],
    "9.1": [m("m_karacadag"), i("karacadag", "in", label=("KARACADAĞ", "ŞANLIURFA – DİYARBAKIR")), s("bugday_tarla", 12)],
    "9.2": [i("diorama_tas", "in"), i("ova_manzara", "right")],
    "9.3": [i("bugday_cicek", "in"), s("nehir_ova", 0), i("harran_ova", "right")],
    # ── X · Toprağın Altında Kalan Tapınak ──
    "10.0": [i("f_yapi", "in"), i("f_yapi2", "right"), i("kabartma_blok", "out")],
    "10.1": [i("d_cati2", "out"), i("c_genel3", "in"), i("yapi_yakin", "out")],
    "10.2": [i("yamac", "in"), i("tepe_yamac", "right"), i("kazi_alani", "in")],
    "10.3": [s("kirsal_tepe", 20), i("tepe_manzara", "in"), s("step_ruzgar", 15)],
    # ── XI · Taş Tepeler ──
    "11.0": [m("m_tastepeler"), i("tastepeler_harita", "in"), i("karahan_genel2", "right")],
    "11.1": [i("karahan_oda", "in", label=("KARAHANTEPE", "ŞANLIURFA")), i("karahan_oda2", "right"), i("karahan_leopar", "in")],
    "11.2": [i("sayburc", "in", label=("SAYBURÇ", "ŞANLIURFA")), i("sayburc_replika", "right"), i("sayburc2", "out")],
    "11.3": [i("urfa_adami", "in", (0.5, 0.4)), i("muze_salon", "right", label=(MUZE, "ŞANLIURFA")), i("totem2", "in")],
    # ── XII · Efsaneler ve Gerçekler ──
    "12.0": [i("akbaba2", "out"), i("d_akbaba_ust", "in"), i("akbaba", "right", (0.5, 0.5))],
    "12.1": [i("akbaba", "in", (0.5, 0.3)), i("d_akbaba_alt", "right"), i("a_yurume", "out")],
    "12.2": [i("diorama_alet", "in"), i("hayvan_giris", "right"), i("c_kabartma", "out"), i("dikilitas_kabartma2", "in")],
    "12.3": [s("gun_batimi_tepe", 0), i("panorama", "in"), i("cati_panorama", "out")],
    # ── Kapanış ──
    "13.0": [i("cati_dis", "in"), i("a_yurume", "right")],
    "13.1": [i("d_kemer", "in", (0.5, 0.5)), i("d_yan", "right"), i("urfa_yuz", "in")],
    "13.2": [s("yildizli_gece", 0, tr="karart")],
}

CARDS = {"1": "tepe_dis", "2": "ceylan", "3": "d_genel", "4": "d_kemer", "5": "akbaba2", "6": "yapi_genel",
         "7": "panorama", "8": "nevali_baslar", "9": "siyez", "10": "f_yapi", "11": "karahan_oda", "12": "akbaba"}
