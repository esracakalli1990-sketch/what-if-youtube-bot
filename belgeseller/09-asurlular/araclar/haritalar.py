"""Asurlular: MapStory haritaları (gerçek boylam/enlem; nehir yatakları bugünkü, sınırlar yaklaşık)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from scripts.doc_maps import fit_bounds  # noqa: E402

ASUR, MITANNI, HITIT, URARTU, MED, BABIL, ELAM, MISIR, YESIL = (
    "#b5302a", "#6b4f8f", "#3f6fa0", "#5f8f4e", "#8a6a3a", "#c99a2e", "#7a5a9a", "#d0a040", "#5f8f4e")

C = {
    "Aşşur": [43.26, 35.46], "Kalhu": [43.33, 36.10], "Ninova": [43.15, 36.36], "Dur-Şarrukin": [43.23, 36.51],
    "Kaniş": [35.64, 38.85], "Babil": [44.42, 32.54], "Susa": [48.26, 32.19], "Memfis": [31.25, 29.85],
    "Karkar": [36.33, 35.78], "Harran": [39.03, 36.86], "Kargamış": [38.04, 36.83], "Van": [43.35, 38.50],
    "Musasir": [44.55, 36.72], "Kudüs": [35.23, 31.78], "Laki": [34.85, 31.56], "Waşukanni": [40.07, 36.85],
    "Ekbatana": [48.51, 34.80], "Hattuşa": [34.62, 40.02], "Kurkh": [40.86, 37.85], "Şam": [36.29, 33.51],
    "Tabal": [35.5, 38.2], "Nihriya": [40.3, 38.3],
}
DICLE = [[39.3, 38.5], [40.2, 37.9], [41.5, 37.2], [43.1, 36.3], [43.7, 35.0], [44.4, 33.3], [45.8, 32.5],
         [46.7, 31.6], [47.4, 31.0], [47.8, 30.5], [48.5, 29.95]]
FIRAT = [[38.8, 38.8], [38.3, 37.5], [38.0, 36.7], [39.0, 35.95], [40.1, 35.3], [41.0, 34.5], [42.2, 33.6],
         [43.8, 33.35], [44.4, 32.5], [45.3, 31.3], [46.25, 31.05], [47.4, 31.0]]

ASUR_CEKIRDEK = [[42.4, 37.0], [44.5, 37.0], [44.8, 35.2], [43.8, 34.6], [42.4, 35.2]]
MITANNI_ULKE = [[36.5, 37.5], [41.5, 37.8], [43.8, 36.6], [43.0, 35.0], [39.5, 34.8], [36.5, 35.8]]
ASUR_ORTA = [[38.0, 37.8], [42.5, 38.0], [44.8, 37.0], [45.0, 34.6], [43.0, 34.0], [40.0, 34.6], [38.0, 36.2]]
ASUR_853 = [[37.8, 37.9], [43.0, 38.0], [45.5, 36.5], [45.5, 34.0], [42.5, 33.6], [39.0, 34.5], [37.6, 36.2]]
ASUR_EN_GENIS = [[30.2, 31.4], [31.0, 29.4], [32.6, 29.6], [34.9, 31.0], [35.8, 34.0], [35.9, 36.0],
                 [35.2, 37.2], [37.0, 38.2], [42.0, 38.1], [44.6, 37.6], [46.8, 35.5], [47.8, 33.0],
                 [48.0, 31.2], [47.4, 30.1], [45.0, 31.4], [41.5, 33.0], [38.6, 33.2], [36.2, 31.0], [33.0, 30.6]]
URARTU_ULKE = [[41.5, 40.6], [45.5, 40.6], [46.0, 38.6], [44.5, 37.7], [42.0, 38.1]]
MED_ULKE = [[46.5, 37.6], [50.5, 37.2], [51.0, 34.0], [47.6, 33.6], [46.0, 35.0]]
BABIL_ULKE = [[43.4, 33.7], [45.8, 33.1], [47.6, 31.0], [46.0, 30.4], [44.0, 31.8]]
ELAM_ULKE = [[47.6, 33.5], [50.5, 32.6], [50.0, 30.0], [48.0, 30.4]]


def city(name, start, major=False, side=None, label=None):
    c = {"at": C[name], "label": label or name, "start": start}
    if major:
        c["major"] = True
    if side:
        c["side"] = side
    return c


def nehirler(start):
    return [{"points": DICLE, "name": "Dicle", "start": start, "labelAt": [43.9, 35.0]},
            {"points": FIRAT, "name": "Fırat", "start": start + 0.8, "labelAt": [40.3, 34.7]}]


SEALAR = [{"at": [34.0, 34.0], "text": "Akdeniz", "start": 0.4, "kind": "sea"},
          {"at": [49.6, 28.6], "text": "Basra Körfezi", "start": 0.4, "kind": "sea"}]

M = {}

M["m_kervan"] = {"taban": "dunya", "bounds": fit_bounds((39.3, 37.4), 12), "durationSec": 15,
    "title": "Aşşur'dan Kaniş'e", "subtitle": "Kervan yolu, MÖ ~1950–1750",
    "rivers": nehirler(0.3),
    "cities": [city("Aşşur", 0.6, True, "right"), city("Kaniş", 6.5, True, "left", "Kaniş (Kültepe, Kayseri)")],
    "routes": [{"points": [C["Aşşur"], [42.2, 36.6], [40.0, 37.0], [38.3, 37.6], [36.8, 38.2], C["Kaniş"]],
                "color": ASUR, "start": 1.8, "duration": 5.0, "label": "Kalay ve kumaş", "dashed": True},
               {"points": [C["Kaniş"], [37.2, 38.0], [39.4, 37.3], [41.8, 36.9], C["Aşşur"]],
                "color": BABIL, "start": 8.5, "duration": 4.5, "label": "Gümüş ve altın", "dashed": True}],
    "labels": [{"at": [37.0, 39.6], "text": "Anadolu", "start": 0.4, "kind": "land"},
               {"at": [36.6, 37.4], "text": "Toroslar", "start": 3.0, "kind": "land"}],
    "years": [{"t": 0.5, "text": "MÖ ~1900"}], "note": "Güzergâh yaklaşıktır",
    "camera": [{"t": 0, "center": [43.0, 35.8], "zoom": 1.5}, {"t": 7.0, "center": [39.3, 37.4], "zoom": 1.0}]}

M["m_mitanni"] = {"taban": "dunya", "bounds": fit_bounds((40.5, 36.3), 9), "durationSec": 14,
    "title": "Mitanni'nin Gölgesinden", "subtitle": "MÖ 15.–13. yüzyıl",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Mitanni", "color": MITANNI, "poly": MITANNI_ULKE, "start": 1.0, "end": 7.5,
                 "label": [39.0, 36.5]},
                {"name": "Asur", "color": ASUR, "poly": ASUR_CEKIRDEK, "start": 1.5, "end": 7.5, "label": [43.6, 36.0]},
                {"name": "Asur", "color": ASUR, "poly": ASUR_ORTA, "start": 7.5, "label": [41.5, 36.2]}],
    "cities": [city("Aşşur", 0.6, True, "right"), city("Waşukanni", 1.2, side="left", label="Waşukanni (?)")],
    "years": [{"t": 0.5, "text": "MÖ ~1450"}, {"t": 7.5, "text": "MÖ ~1300"}], "note": "Yaklaşık sınırlar",
    "camera": [{"t": 0, "center": [40.5, 36.3], "zoom": 1.0}]}

M["m_nihriya"] = {"taban": "dunya", "bounds": fit_bounds((37.6, 38.4), 11), "durationSec": 13,
    "title": "Asur ile Hitit", "subtitle": "Nihriya, MÖ ~1237",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Hitit", "color": HITIT, "poly": [[29.0, 41.5], [37.5, 41.5], [39.5, 39.0], [37.0, 36.5],
                                                          [33.5, 36.5], [29.0, 38.0]], "start": 0.6, "label": [33.8, 39.3]},
                {"name": "Asur", "color": ASUR, "poly": ASUR_ORTA, "start": 0.6, "label": [41.8, 35.8]}],
    "routes": [{"points": [C["Aşşur"], [42.2, 37.0], C["Nihriya"]], "color": ASUR, "start": 2.0, "duration": 4.0,
                "label": "Tukulti-Ninurta", "dashed": False},
               {"points": [C["Hattuşa"], [37.0, 39.4], [39.3, 38.6]], "color": HITIT, "start": 2.5,
                "duration": 3.8, "label": "IV. Tuthalya", "dashed": False}],
    "clashes": [{"at": C["Nihriya"], "start": 6.8}],
    "cities": [city("Aşşur", 0.8, True, "right"), city("Hattuşa", 0.8, True, "left"),
               city("Nihriya", 6.4, side="right", label="Nihriya (?)")],
    "note": "Nihriya'nın yeri tartışmalıdır",
    "camera": [{"t": 0, "center": [37.6, 38.4], "zoom": 1.0}, {"t": 7.0, "center": [39.6, 38.2], "zoom": 1.4}]}

M["m_kalhu"] = {"taban": "dunya", "bounds": fit_bounds((43.25, 36.0), 2.4), "durationSec": 13,
    "title": "Asur'un Kalbi", "subtitle": "Dicle boyunca dört başkent",
    "rivers": nehirler(0.3),
    "cities": [city("Aşşur", 0.8, True, "left"), city("Kalhu", 3.5, True, "right", "Kalhu (Nemrut)"),
               city("Dur-Şarrukin", 6.5, side="right", label="Dur-Şarrukin (Horsabad)"),
               city("Ninova", 8.5, True, "left")],
    "labels": [{"at": [43.9, 35.6], "text": "MÖ 879", "start": 3.8, "kind": "land"}],
    "years": [{"t": 0.5, "text": "MÖ 883"}],
    "camera": [{"t": 0, "center": [43.25, 35.8], "zoom": 1.0}, {"t": 9.0, "center": [43.25, 36.2], "zoom": 1.3}]}

M["m_karkar"] = {"taban": "dunya", "bounds": fit_bounds((39.5, 35.5), 10), "durationSec": 14,
    "title": "Batıya Doğru", "subtitle": "III. Salmanasar ve Karkar, MÖ 853",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Asur", "color": ASUR, "poly": ASUR_853, "start": 0.8, "label": [41.8, 36.0]}],
    "routes": [{"points": [C["Kalhu"], [41.0, 36.6], C["Kargamış"], [37.0, 36.3], C["Karkar"]], "color": ASUR,
                "start": 2.0, "duration": 5.0, "label": "Asur ordusu", "dashed": False},
               {"points": [C["Şam"], [36.3, 34.8], [36.32, 35.6]], "color": MITANNI, "start": 3.5,
                "duration": 3.5, "label": "Birleşik ordu", "dashed": False}],
    "clashes": [{"at": C["Karkar"], "start": 7.5}],
    "cities": [city("Kalhu", 0.8, True, "right"), city("Karkar", 6.8, side="left"), city("Şam", 3.2, side="left"),
               city("Kurkh", 10.0, side="right", label="Kurkh (Üçtepe, Diyarbakır)")],
    "labels": SEALAR[:1], "years": [{"t": 0.5, "text": "MÖ 853"}], "note": "Yaklaşık sınırlar",
    "camera": [{"t": 0, "center": [39.5, 35.5], "zoom": 1.0}]}

M["m_urartu"] = {"taban": "dunya", "bounds": fit_bounds((43.8, 37.8), 6), "durationSec": 14,
    "title": "Urartu Seferi", "subtitle": "II. Sargon, MÖ 714",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Urartu", "color": URARTU, "poly": URARTU_ULKE, "start": 0.8, "label": [43.6, 39.6]}],
    "routes": [{"points": [C["Kalhu"], [44.4, 36.4], [45.8, 37.4], [45.6, 38.4], [44.9, 37.4], C["Musasir"]],
                "color": ASUR, "start": 2.0, "duration": 6.5, "label": "Asur ordusu", "dashed": True}],
    "cities": [city("Kalhu", 0.8, True, "left"), city("Van", 1.2, True, "left", "Tuşpa (Van)"),
               city("Musasir", 8.2, side="right", label="Musasir (?)")],
    "clashes": [{"at": C["Musasir"], "start": 8.8}],
    "labels": [{"at": [43.3, 38.85], "text": "Van Gölü", "start": 0.6, "kind": "sea"}],
    "note": "Güzergâh ve Musasir'in yeri yaklaşıktır",
    "camera": [{"t": 0, "center": [43.8, 37.8], "zoom": 1.0}]}

M["m_tabal"] = {"taban": "dunya", "bounds": fit_bounds((39.0, 37.6), 11.5), "durationSec": 12,
    "title": "Tabal", "subtitle": "II. Sargon'un son seferi, MÖ 705",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Tabal", "color": HITIT, "poly": [[33.8, 39.3], [37.0, 39.4], [37.4, 37.6], [34.2, 37.4]],
                 "start": 0.8, "label": [35.5, 38.5]}],
    "routes": [{"points": [C["Kalhu"], [40.5, 37.0], [38.0, 37.2], [36.6, 37.9]], "color": ASUR, "start": 2.0,
                "duration": 5.5, "label": "Asur ordusu", "dashed": True}],
    "clashes": [{"at": [36.4, 38.0], "start": 7.8}],
    "cities": [city("Kalhu", 0.8, True, "right"), city("Kaniş", 1.0, side="left", label="Kayseri")],
    "note": "Savaşın yeri bilinmiyor",
    "camera": [{"t": 0, "center": [39.0, 37.6], "zoom": 1.0}, {"t": 8.0, "center": [36.8, 38.0], "zoom": 1.4}]}

M["m_ninova"] = {"taban": "dunya", "bounds": fit_bounds((43.2, 36.2), 1.5), "durationSec": 12,
    "title": "Ninova", "subtitle": "Sanherib'in başkenti, MÖ 705–612",
    "rivers": [{"points": DICLE, "name": "Dicle", "start": 0.3, "labelAt": [43.3, 36.0]}],
    "cities": [city("Ninova", 0.8, True, "left"), city("Dur-Şarrukin", 2.0, side="right"),
               city("Kalhu", 2.6, side="right")],
    "routes": [{"points": [[43.45, 36.75], [43.30, 36.60], C["Ninova"]], "color": MED, "start": 4.5,
                "duration": 3.5, "label": "Sanherib'in kanalları (Jerwan)", "dashed": True}],
    "note": "Kanal güzergâhı yaklaşıktır",
    "camera": [{"t": 0, "center": [43.2, 36.3], "zoom": 1.0}]}

M["m_misir"] = {"taban": "dunya", "bounds": fit_bounds((38.5, 33.5), 20), "durationSec": 15,
    "title": "En Geniş Sınırlar", "subtitle": "Esarhaddon ve Mısır, MÖ 671",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Asur İmparatorluğu", "color": ASUR, "poly": ASUR_EN_GENIS, "start": 8.0,
                 "label": [40.5, 34.8]}],
    "routes": [{"points": [C["Ninova"], [40.0, 36.4], C["Kargamış"], C["Şam"], [34.6, 31.2], [32.6, 30.9],
                           C["Memfis"]], "color": ASUR, "start": 1.5, "duration": 6.0, "label": "Asur ordusu",
                "dashed": False}],
    "cities": [city("Ninova", 0.8, True, "right"), city("Memfis", 7.2, True, "left"),
               city("Babil", 9.0, side="right"), city("Kudüs", 9.4, side="left")],
    "labels": SEALAR + [{"at": [36.0, 39.3], "text": "Anadolu", "start": 0.4, "kind": "land"},
                        {"at": [30.6, 27.8], "text": "Mısır", "start": 6.0, "kind": "land"}],
    "years": [{"t": 0.5, "text": "MÖ 671"}], "note": "Yaklaşık sınırlar",
    "camera": [{"t": 0, "center": [40.0, 34.5], "zoom": 1.1}, {"t": 7.5, "center": [37.5, 33.2], "zoom": 1.0}]}

M["m_elam"] = {"taban": "dunya", "bounds": fit_bounds((45.8, 34.2), 10.5), "durationSec": 13,
    "title": "Kardeş Savaşı ve Elam", "subtitle": "MÖ 652–647",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Babil", "color": BABIL, "poly": BABIL_ULKE, "start": 1.0, "label": [45.3, 32.3]},
                {"name": "Elam", "color": ELAM, "poly": ELAM_ULKE, "start": 5.5, "label": [49.0, 31.6]}],
    "routes": [{"points": [C["Ninova"], [43.8, 34.5], C["Babil"]], "color": ASUR, "start": 2.0, "duration": 3.0,
                "label": "Babil kuşatması", "dashed": False},
               {"points": [C["Babil"], [46.5, 32.6], C["Susa"]], "color": ASUR, "start": 6.5, "duration": 3.5,
                "label": "Susa'ya", "dashed": False}],
    "clashes": [{"at": C["Babil"], "start": 5.0}, {"at": C["Susa"], "start": 10.2}],
    "cities": [city("Ninova", 0.6, True, "left"), city("Babil", 1.0, True, "left"), city("Susa", 5.8, True, "right")],
    "years": [{"t": 0.5, "text": "MÖ 652"}, {"t": 6.5, "text": "MÖ ~647"}],
    "camera": [{"t": 0, "center": [45.8, 34.2], "zoom": 1.0}]}

M["m_cokus"] = {"taban": "dunya", "bounds": fit_bounds((45.0, 34.5), 9), "durationSec": 15,
    "title": "Asur'un Çöküşü", "subtitle": "MÖ 614–612",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Medler", "color": MED, "poly": MED_ULKE, "start": 0.8, "label": [48.6, 35.8]},
                {"name": "Babil", "color": BABIL, "poly": BABIL_ULKE, "start": 0.8, "label": [45.3, 32.3]},
                {"name": "Asur", "color": ASUR, "poly": ASUR_CEKIRDEK, "start": 0.8, "label": [43.6, 36.0]}],
    "routes": [{"points": [C["Ekbatana"], [46.0, 35.4], C["Aşşur"]], "color": MED, "start": 2.0, "duration": 3.5,
                "label": "Medler", "dashed": False},
               {"points": [C["Babil"], [43.8, 34.0], [43.5, 35.6], C["Ninova"]], "color": BABIL, "start": 6.5,
                "duration": 3.5, "label": "Babil", "dashed": False},
               {"points": [C["Aşşur"], [43.4, 36.0], C["Ninova"]], "color": MED, "start": 7.0, "duration": 3.0,
                "dashed": False}],
    "clashes": [{"at": C["Aşşur"], "start": 5.6}, {"at": C["Ninova"], "start": 10.4}],
    "cities": [city("Aşşur", 0.6, True, "left"), city("Ninova", 0.6, True, "left"),
               city("Ekbatana", 1.2, side="right"), city("Babil", 1.2, side="left")],
    "years": [{"t": 0.5, "text": "MÖ 614"}, {"t": 6.5, "text": "MÖ 612"}], "note": "Yaklaşık sınırlar",
    "camera": [{"t": 0, "center": [45.5, 34.3], "zoom": 1.0}, {"t": 9.5, "center": [43.4, 35.9], "zoom": 1.6}]}

M["m_harran"] = {"taban": "dunya", "bounds": fit_bounds((40.0, 36.4), 7), "durationSec": 13,
    "title": "Son Direniş", "subtitle": "Harran ve Kargamış, MÖ 610–605",
    "rivers": nehirler(0.3),
    "routes": [{"points": [C["Ninova"], [41.5, 36.6], C["Harran"]], "color": ASUR, "start": 1.0, "duration": 3.5,
                "label": "Asur'un kalanları", "dashed": True},
               {"points": [[36.5, 33.5], [37.0, 35.5], C["Kargamış"]], "color": MISIR, "start": 4.5,
                "duration": 3.0, "label": "Mısır ordusu", "dashed": False},
               {"points": [C["Babil"], [41.0, 34.4], [39.0, 35.9], C["Kargamış"]], "color": BABIL, "start": 7.0,
                "duration": 3.5, "label": "Babil ordusu", "dashed": False}],
    "clashes": [{"at": C["Harran"], "start": 4.6}, {"at": C["Kargamış"], "start": 10.8}],
    "cities": [city("Ninova", 0.6, True, "right"), city("Harran", 1.0, True, "right", "Harran (Şanlıurfa)"),
               city("Kargamış", 4.8, True, "left", "Kargamış (Gaziantep)")],
    "years": [{"t": 0.5, "text": "MÖ 610"}, {"t": 7.0, "text": "MÖ 605"}],
    "camera": [{"t": 0, "center": [40.5, 36.4], "zoom": 1.0}, {"t": 9.0, "center": [38.6, 36.8], "zoom": 1.5}]}

M["m_eyalet"] = {"taban": "dunya", "bounds": fit_bounds((40.0, 34.0), 18), "durationSec": 14,
    "title": "Eyaletler ve Ulak Yolları", "subtitle": "Asur yönetim düzeni",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Asur İmparatorluğu", "color": ASUR, "poly": ASUR_EN_GENIS, "start": 0.8,
                 "label": [40.5, 34.8]}],
    "routes": [{"points": [C["Ninova"], C["Harran"], C["Kargamış"], C["Şam"]], "color": BABIL, "start": 3.0,
                "duration": 4.0, "dashed": True},
               {"points": [C["Ninova"], C["Aşşur"], C["Babil"]], "color": BABIL, "start": 4.0, "duration": 3.0,
                "dashed": True},
               {"points": [C["Ninova"], [44.0, 37.2], C["Van"]], "color": BABIL, "start": 5.0, "duration": 2.5,
                "dashed": True}],
    "cities": [city("Ninova", 0.6, True, "right"), city("Harran", 3.5, side="right"), city("Şam", 6.5, side="left"),
               city("Babil", 6.5, side="right"), city("Kargamış", 5.0, side="left")],
    "labels": SEALAR, "note": "Yaklaşık sınırlar ve güzergâhlar",
    "camera": [{"t": 0, "center": [40.0, 34.0], "zoom": 1.0}]}


def esnet(spec: dict, seconds: float) -> dict:
    """Haritayı yuvaya göre uzat: bütün zamanlar orantılı ölçeklenir."""
    k = seconds / spec["durationSec"]
    out = {**spec, "durationSec": round(seconds, 1)}
    for key in ("regions", "routes", "units", "clashes", "cities", "labels", "rivers", "lines", "convoys"):
        if key in spec:
            out[key] = [{**it, **{f: round(it[f] * k, 2) for f in ("start", "end", "duration") if f in it}}
                        for it in spec[key]]
    for key in ("years", "camera"):
        if key in spec:
            out[key] = [{**it, "t": round(it["t"] * k, 2)} for it in spec[key]]
    return out
