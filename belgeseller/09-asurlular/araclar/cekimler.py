"""Asurlular — çekim listesi (gerçek ses süreleriyle, 2 Aralık). Anahtar "bölüm.paragraf".
Gerçek müze eserleri (i), Pexels mekân videoları (s), hareketli haritalar (m). Yapay zekâ klibi yok.
Hareket sırası değişken tutulur; aynı görsel tekrar kullanılırsa farklı odak (focus) verilir."""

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
    "0.0": [s("nehir_gunbatimi", 0), i("ninova_kapi", "in", label=("NİNOVA", "MUSUL, IRAK")),
            i("ninova_nergal", "left"), s("col_ruzgar", 4)],
    "0.1": [i("lamassu_yan", "in", (0.5, 0.35)), i("lamassu1", "out"), i("lamassu_yuz", "in", (0.5, 0.45))],
    "0.2": [i("laki3", "right"), i("aslan_genis", "in"), i("tufan1", "out", (0.5, 0.45))],
    "0.3": [i("kt1", "in"), i("asurnasirpal_met", "left"), i("karaciger", "in"), i("ninova_kapi2", "out")],
    # ── I · Aşşur'un Tüccarları ──
    "1.0": [m("m_kervan")],
    "1.1": [i("kultepe_saray", "in", label=("KÜLTEPE (KANİŞ)", "KAYSERİ")), i("kultepe_cesme", "right"),
            i("kultepe_kap", "in"), s("bugday_ruzgar", 0)],
    "1.2": [i("kultepe_tabletler", "in", label=("KÜLTEPE TABLETLERİ", "ANADOLU MEDENİYETLERİ MÜZESİ")),
            i("kt1", "left"), i("zarf2", "in"), i("kt2", "out")],
    "1.3": [i("kt_mektup", "in"), i("kt_vasiyet", "right"), i("zarf1", "in"), i("kt_zarf", "out")],
    "1.4": [i("kultepe_saray", "out", (0.4, 0.5)), s("harabe_gunbatimi", 10), i("zarf3", "in")],
    # ── II · Krallıktan Büyük Güce ──
    "2.0": [m("m_mitanni")],
    "2.1": [i("amarna1", "in", label=("AMARNA MEKTUBU", "AŞŞUR-UBALLİT'TEN FİRAVUNA")), i("amarna3", "left"),
            i("amarna1", "out", (0.5, 0.4))],
    "2.2": [m("m_nihriya")],
    "2.3": [i("orta_tablet", "in"), i("tukulti", "right", label=("I. TUKULTİ-NİNURTA'NIN SUNAĞI", "İSTANBUL")),
            i("tukulti2", "in")],
    "2.4": [i("orta_tablet", "out", (0.4, 0.5)), s("col_ruzgar", 10), s("harabe_gunbatimi", 0)],
    # ── III · Nemrut ──
    "3.0": [m("m_kalhu")],
    "3.1": [i("asurnasirpal1", "in", label=("II. AŞURNASİRPAL", "IRAK MÜZESİ")), i("ruh1", "right"),
            i("apkallu1", "in"), i("lamassu_met", "out", label=("LAMASSU", "KAPI KORUYUCUSU"))],
    "3.2": [i("asurnasirpal_met", "in"), i("ruh_yakin", "left"), i("apkallu2", "in"), i("asurnasirpal2", "out")],
    "3.3": [i("asurnasirpal2", "in", (0.4, 0.4)), i("suvari1", "right"), i("asurnasirpal1", "out", (0.5, 0.35))],
    "3.4": [i("nemrut_kapi", "in"), i("lamassu_yan", "right", (0.5, 0.5)), s("harabe_gunbatimi", 6),
            s("katman_toz", 0)],
    # ── IV · Savaş Makinesi ──
    "4.0": [m("m_karkar")],
    "4.1": [i("kurkh1", "in", label=("KURKH STELİ", "ÜÇTEPE, DİYARBAKIR")), i("kurkh2", "left"),
            i("kurkh1", "out", (0.5, 0.3))],
    "4.2": [i("dikilitas", "in", label=("KARA DİKİLİTAŞ", "BRITISH MUSEUM")), i("yehu", "right"),
            i("yehu2", "in"), i("dikilitas", "out", (0.5, 0.6))],
    "4.3": [i("tp3", "in", label=("III. TİGLAT-PİLESER", "MÖ 745–727")), i("kusatma1", "right"),
            i("kusatma2", "in"), i("suvari2", "left"), i("migfer", "in")],
    "4.4": [i("surgun1", "in"), i("surgun2", "right"), i("surgun3", "in"), i("tp3_saldiri", "out")],
    # ── V · II. Sargon ──
    "5.0": [i("lamassu_louvre", "in", tr="erit", label=("DUR-ŞARRUKİN LAMASSULARI", "LOUVRE")),
            i("sargon1", "out")],
    "5.1": [m("m_urartu"), i("van", "in", label=("VAN KALESİ", "URARTU BAŞKENTİ TUŞPA"))],
    "5.2": [i("horsabad1", "in"), i("lamassu_louvre2", "right"), i("botta_lamassu", "in"),
            i("sargon2", "out", label=("II. SARGON", "LOUVRE"))],
    "5.3": [m("m_tabal")],
    "5.4": [i("sargon_irak", "in", (0.5, 0.35)), i("sargon_araba", "left"), i("horsabad2", "out")],
    # ── VI · Sanherib ve Ninova ──
    "6.0": [m("m_ninova")],
    "6.1": [i("jerwan1", "in", label=("JERWAN SU KEMERİ", "MÖ ~690")), i("jerwan2", "right"), i("jerwan3", "in"),
            i("bahce", "out")],
    "6.2": [i("laki1", "right", label=("LAKİ KUŞATMASI", "BRITISH MUSEUM")), i("laki3", "in"), i("laki2", "out"),
            i("laki4", "left")],
    "6.3": [i("taylor1", "in", label=("SANHERİB PRİZMASI", "BRITISH MUSEUM")), i("taylor2", "right"),
            i("sanherib_asker", "in")],
    "6.4": [i("sanherib_sapan", "in"), i("sanherib_muhafiz", "left"), i("esarhaddon_prizma", "right")],
    # ── VII · Mısır'ı Fetheden Kral ──
    "7.0": [m("m_misir")],
    "7.1": [i("zincirli1", "in", label=("ESARHADDON'UN ZAFER STELİ", "ZİNCİRLİ, GAZİANTEP")),
            i("zincirli_detay", "right"), i("zincirli2", "out")],
    "7.2": [i("karaciger", "in", label=("KİL KARACİĞER MODELİ", "KEHANET")), i("karaciger2", "left"),
            i("esarhaddon_prizma", "in")],
    "7.3": [s("yildizli_gece", 0), i("karaciger", "out", (0.4, 0.5)), i("karaciger2", "in", (0.5, 0.5))],
    "7.4": [i("esarhaddon_prizma", "out", (0.5, 0.4)), i("zincirli2", "right", (0.5, 0.3)),
            s("nehir_gunbatimi", 12)],
    # ── VIII · Asurbanipal'in Kütüphanesi ──
    "8.0": [i("asurbanipal1", "in", tr="erit", label=("ASURBANİPAL", "MÖ 669–631")), i("aslan_genis", "right"),
            i("asurbanipal2", "out")],
    "8.1": [i("kutup1", "in"), i("kutup_enuma", "left"), i("kutup_istar", "in"), i("kutup1", "out", (0.4, 0.4))],
    "8.2": [i("tufan1", "in", label=("TUFAN TABLETİ", "GILGAMIŞ DESTANI")), i("smith", "right"), i("tufan2", "out"),
            i("kutup_tufan", "in")],
    "8.3": [i("aslan_olen", "in", label=("ASLAN AVI", "BRITISH MUSEUM")), i("aslan_kral", "right"),
            i("aslan_donus", "out")],
    "8.4": [m("m_elam"), i("elam", "in"), i("aslan_kopek", "left")],
    # ── IX · Çöküş ──
    "9.0": [i("asurbanipal1", "out", (0.5, 0.4)), i("asurbanipal2", "right", (0.5, 0.4)), i("ninova_kapi2", "in", (0.5, 0.6))],
    "9.1": [m("m_cokus")],
    "9.2": [i("kutup1", "out", (0.5, 0.5)), i("tufan2", "in", (0.4, 0.5)), s("katman_toz", 0)],
    "9.3": [m("m_harran"), i("harran1", "in", label=("HARRAN", "ŞANLIURFA")), i("kargamis1", "right", label=("KARGAMIŞ", "GAZİANTEP ARKEOLOJİ MÜZESİ"))],
    "9.4": [s("harabe_gunbatimi", 2), i("harran3", "in"), i("ninova_nergal", "out"), s("col_ruzgar", 16)],
    # ── X · Yeniden Keşif ──
    "10.0": [i("musul2", "in", tr="erit"), i("ninova_kapi", "right", (0.5, 0.5))],
    "10.1": [i("botta_kereste", "in"), i("sal_lamassu", "right"), i("layard_portre", "in",
             label=("AUSTEN HENRY LAYARD", "1817–1894")), i("botta_lamassu", "out")],
    "10.2": [i("rassam", "in", label=("HÜRMÜZ RASSAM", "1826–1910")), i("aslan_sergi", "left"),
             i("kutup_istar", "out")],
    "10.3": [i("tp1_prizma", "in", label=("I. TİGLAT-PİLESER PRİZMASI", "1857 SINAVI")), i("kutup_enuma", "right"),
             i("tp1_prizma", "out", (0.5, 0.35))],
    "10.4": [i("musul1", "in"), i("ninova_kapi2", "left", (0.4, 0.5))],
    # ── XI · Asurlulardan Kalanlar ──
    "11.0": [m("m_eyalet")],
    "11.1": [i("katip1", "in"), i("katip2", "right"), i("katip_anah", "in")],
    "11.2": [i("lamassu1", "in", (0.5, 0.5)), i("asur_kabartma", "left"), i("kultepe_tabletler", "in", (0.5, 0.4)),
             i("kargamis2", "out")],
    "11.3": [s("nehir_gunbatimi", 20), i("lamassu_yan", "out", (0.5, 0.3)), i("zirh", "in")],
    # ── Kapanış ──
    "12.0": [i("lamassu_yuz", "out", (0.5, 0.45), tr="erit"), i("laki3", "in", (0.5, 0.5))],
    "12.1": [i("kt1", "in", (0.5, 0.5)), i("tufan1", "right", (0.5, 0.5)), s("harabe_gunbatimi", 12)],
    "12.2": [i("lamassu1", "out", (0.5, 0.45))],
}

# Bölüm kartı görselleri (bölüm sırası → görsel)
CARDS = {"1": "kt1", "2": "amarna1", "3": "apkallu1", "4": "kusatma1", "5": "lamassu_louvre", "6": "laki3",
         "7": "zincirli1", "8": "aslan_olen", "9": "ninova_kapi2", "10": "sal_lamassu", "11": "katip1"}
