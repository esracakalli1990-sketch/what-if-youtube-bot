"""Babil — çekim listesi (gerçek ses süreleriyle, 9 Aralık).
Anahtar "bölüm.paragraf". Gerçek müze eserleri (i), Pexels mekân videoları (s), hareketli haritalar (m).
Kullanılmayanlar: mum_isigi, kurak_toprak; Ur merdiveni gösteren "Reconstructed Babylon" fotoğrafları."""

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


SHOTS = {
    # ── Giriş ──
    "0.0": [i("istanbul_aslan2", "in", (0.5, 0.45), label=("İSTANBUL ARKEOLOJİ MÜZELERİ", "GÜLHANE, İSTANBUL")),
            i("istanbul_aslan", "left"), i("istanbul_aslan3", "out", (0.45, 0.5))],
    "0.1": [i("bruegel", "in", (0.5, 0.4)), i("asma_gravur", "right"), i("rembrandt", "out", (0.6, 0.4))],
    "0.2": [i("hammurabi_ust", "in", (0.5, 0.3)), i("gunluk", "left"), s("harabe_gunbatimi", 0)],
    "0.3": [i("hammurabi_yazi", "out"), i("etemenanki_model", "in"), i("gunluk_iskender", "right"),
            i("istar_kapisi", "out", (0.5, 0.45))],
    # ── I · Tanrının Kapısı ──
    "1.0": [s("nehir_kamis", 0), i("tablet_eski", "in"), i("muhur", "right")],
    "1.1": [m("m_dogus"), i("babil_harabe", "out", label=("BABİL", "HİLLE, IRAK")), s("hurma_nehir", 0)],
    "1.2": [i("mari_mektup", "in"), i("tablet_vitrin", "left"), i("muhur2", "out")],
    # ── II · Hammurabi ──
    "2.0": [i("hammurabi_tam", "in", (0.5, 0.3)), i("tablet_zarf", "right"), s("nehir_gunbatimi", 0)],
    "2.1": [i("mari_saray", "in", label=("MARİ SARAYI", "TELL HARİRİ, SURİYE")), i("mari_mektup", "out", (0.4, 0.5)),
            i("mari_saray2", "left")],
    "2.2": [m("m_hammurabi"), i("babil_harabe3", "in", (0.5, 0.5)), i("hammurabi_salon", "in", (0.5, 0.4))],
    "2.3": [i("hammurabi_salon", "out", (0.5, 0.55)), i("hammurabi_ust2", "in", (0.5, 0.35)), i("hammurabi_ust", "right", (0.5, 0.3))],
    "2.4": [i("hammurabi_yazi", "in", (0.5, 0.4)), i("hammurabi_tam", "out", (0.5, 0.7)), i("tablet_zarf", "left", (0.5, 0.5)),
            i("hammurabi_yazi", "right", (0.5, 0.7))],
    "2.5": [i("hammurabi_ust2", "out", (0.5, 0.5)), i("tablet_vitrin", "in"), i("tablet_eski", "right", (0.5, 0.4)), i("hammurabi_tam", "in", (0.5, 0.25))],
    # ── III · Yağmalar ve Tanrılar ──
    "3.0": [m("m_mursili"), i("babil_harabe2", "in"), s("col_ruzgar", 3)],
    "3.1": [i("kudurru", "in", (0.5, 0.4)), i("kudurru_bm", "out", (0.5, 0.3)), i("kudurru_detay", "right"), s("kerpic_harabe", 9)],
    "3.2": [i("amarna_babil", "in", (0.5, 0.35)), i("amarna_babil", "out", (0.5, 0.7)), i("tablet_eski", "left", (0.5, 0.6))],
    "3.3": [i("marduk", "in", (0.5, 0.4)), i("ejderha_detroit", "right"), i("hammurabi_salon", "out", (0.5, 0.3)), i("istar_ejderha", "right", (0.5, 0.5))],
    "3.4": [i("kudurru_neb1", "in", (0.5, 0.3)), i("enuma_elis", "out", (0.5, 0.4)), i("enuma_elis", "right", (0.5, 0.7))],
    # ── IV · Asur'un Gölgesinden Çıkış ──
    "4.0": [m("m_asur_golge"), i("babil_harabe3", "in"), s("harabe_gunbatimi", 6)],
    "4.1": [i("nabopolassar", "in"), i("nabopolassar", "left", (0.3, 0.5)), s("kerpic_harabe", 0)],
    "4.2": [m("m_kargamis"), i("kargamis", "in", label=("KARGAMIŞ", "GAZİANTEP")), i("neb_tugla", "out")],
    # ── V · Nebukadnezar'ın Babil'i ──
    "5.0": [i("neb_silindir", "in"), i("neb_tugla2", "right"), i("neb_silindir2", "out")],
    "5.1": [i("esagila_cizim", "in"), i("babil_sokak", "left"), i("istar_kapisi", "out", (0.5, 0.5))],
    "5.2": [i("istar_salon", "in", (0.5, 0.45), label=("İŞTAR KAPISI", "PERGAMON MÜZESİ, BERLİN")),
            i("istar_boga2", "out"), i("istar_ejderha", "in")],
    "5.3": [i("toren_duvar", "right"), i("toren_aslan", "in"), i("aslan_louvre", "left"),
            i("istanbul_aslan4", "out", (0.5, 0.5))],
    "5.4": [m("m_kudus"), i("kudus_kronik", "in", (0.5, 0.4)), i("kudus_kronik", "out", (0.5, 0.6)), s("col_ruzgar", 12)],
    "5.5": [i("yehoyakin", "in"), i("yehoyakin", "right", (0.6, 0.5)), i("tablet_vitrin", "out")],
    # ── VI · Babil Kulesi'nin Gerçeği ──
    "6.0": [i("bruegel2", "in", (0.5, 0.4)), i("bruegel", "out"), i("bruegel2", "left", (0.5, 0.6))],
    "6.1": [i("ur_ziggurat", "in"), i("etemenanki_cizim", "out"), i("etemenanki_model", "right")],
    "6.2": [i("esagila_tablet", "in", (0.5, 0.4)), i("esagila_tablet2", "out", (0.5, 0.3)), i("etemenanki_model", "in", (0.5, 0.35)), i("etemenanki_cizim", "right", (0.5, 0.4))],
    "6.3": [i("etemenanki_stel", "in", (0.4, 0.6)), i("etemenanki_stel", "out", (0.7, 0.4)), i("bruegel", "in", (0.5, 0.3)), s("nehir_kamis", 6)],
    "6.4": [i("iskender_bas", "in", (0.5, 0.4)), i("babil_harabe4", "out"), s("kerpic_harabe", 5)],
    # ── VII · Asma Bahçeler ──
    "7.0": [i("asma_gravur2", "in", (0.5, 0.45)), i("asma_gravur", "out"), s("hurma_nehir", 4)],
    "7.1": [i("neb_silindir2", "right"), i("neb_silindir", "in", (0.4, 0.5)), i("asma_gravur", "in", (0.5, 0.4))],
    "7.2": [i("koldewey_portre", "in", (0.5, 0.3)), i("babil_harabe2", "out", (0.5, 0.5)), i("babil_harabe3", "left")],
    "7.3": [i("bahce_ziyafeti", "in", (0.5, 0.4)), i("bahce_ziyafeti", "out", (0.5, 0.6)), s("nehir_gunbatimi", 5)],
    # ── VIII · Göğü Okuyanlar ──
    "8.0": [s("yildizli_gece", 0), i("gunluk", "in"), s("yildiz_donus", 0)],
    "8.1": [i("gunluk", "out", (0.4, 0.5)), i("gunluk_iskender", "in"), s("yildiz_donus", 6)],
    "8.2": [i("plimpton", "in"), i("plimpton", "right", (0.3, 0.5)), i("tablet_eski", "out", (0.5, 0.3))],
    "8.3": [i("ybc", "in"), i("ybc", "out", (0.5, 0.5)), i("tablet_zarf", "right", (0.5, 0.3))],
    "8.4": [i("dunya_haritasi", "in", (0.5, 0.3)), i("dunya_haritasi2", "out")],
    # ── IX · Son Kral ──
    "9.0": [i("nabonid_stel", "in", (0.5, 0.3)), i("nabonid_ust", "out")],
    "9.1": [i("harran_camii", "in", label=("HARRAN", "ŞANLIURFA")), i("harran_kovan", "right"), i("harran_camii2", "out")],
    "9.2": [m("m_nabonid"), i("teyma", "in", label=("TEYMA", "SUUDİ ARABİSTAN")), i("nabonid_kronik", "out", (0.5, 0.4))],
    "9.3": [i("nabonid_silindir2", "in"), i("nabonid_silindir", "left"), i("nabonid_detay", "out", (0.5, 0.3))],
    "9.4": [i("rembrandt", "in", (0.55, 0.4)), i("rembrandt", "out", (0.8, 0.35)), i("babil_harabe4", "right")],
    # ── X · Babil Düşüyor ──
    "10.0": [m("m_kiros"), i("pers_muhafiz", "in"), s("nehir_gunbatimi", 14)],
    "10.1": [i("nabonid_kronik", "in", (0.5, 0.6)), s("nehir_gunbatimi", 8), i("istar_replika", "out")],
    "10.2": [i("kiros", "in"), i("kiros2", "right", (0.5, 0.5)), i("kiros", "out", (0.3, 0.5)), i("marduk", "right", (0.5, 0.5))],
    "10.3": [i("kiros2", "in", (0.7, 0.5)), i("pers_muhafiz", "out", (0.5, 0.4)), i("neb_silindir2", "left")],
    # ── XI · İskender'in Son Günleri ──
    "11.0": [m("m_iskender"), i("iskender", "in", (0.5, 0.3)), i("istar_boga", "out")],
    "11.1": [i("iskender_sikke", "in"), i("babil_sokak", "out", (0.5, 0.5)), s("col_ruzgar", 8)],
    "11.2": [s("yildizli_gece", 10), i("gunluk_iskender", "in", (0.5, 0.45)), i("gunluk_iskender", "out", (0.5, 0.55))],
    "11.3": [s("kerpic_harabe", 3), i("babil_harabe", "in", (0.5, 0.5)), i("tablet_eski", "left", (0.5, 0.5)), i("istar_kazi2", "in")],
    # ── XII · Yeniden Keşif ──
    "12.0": [i("koldewey_portre", "out", (0.5, 0.4)), i("istar_kazi", "in"), i("boga_kazi", "right")],
    "12.1": [i("ejderha_kazi", "in"), i("istar_yazit", "out", (0.5, 0.3)), i("istar_salon", "left", (0.5, 0.5)),
             i("istanbul_boga", "in", label=("İSTANBUL ARKEOLOJİ MÜZELERİ", "BABİL ESERLERİ"))],
    "12.2": [i("saray_yeni_duvar", "in"), i("saddam_tugla", "out"), i("saddam_tugla2", "right")],
    "12.3": [i("babil_harabe2", "in", (0.4, 0.5)), i("istar_replika", "left", (0.5, 0.45)), s("harabe_gunbatimi", 12)],
    # ── Kapanış ──
    "13.0": [i("istar_boga3", "in"), i("ejderha_boga", "out", (0.5, 0.4)), i("istar_kapisi", "in", (0.5, 0.4))],
    "13.1": [i("toren_aslan", "right", (0.5, 0.5)), i("istanbul_ejderha", "in"), i("istanbul_aslan2", "out", (0.5, 0.5))],
    "13.2": [i("istanbul_aslan3", "in", (0.5, 0.45))],
}

CARDS = {"1": "babil_harabe", "2": "hammurabi_ust", "3": "kudurru_bm", "4": "nabopolassar", "5": "istar_kapisi",
         "6": "etemenanki_model", "7": "asma_gravur2", "8": "gunluk", "9": "nabonid_stel", "10": "kiros",
         "11": "iskender", "12": "istar_kazi"}
