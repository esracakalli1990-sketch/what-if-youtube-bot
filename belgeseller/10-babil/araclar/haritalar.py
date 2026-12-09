"""Babil: MapStory haritaları (gerçek boylam/enlem; nehir yatakları bugünkü, sınırlar yaklaşık)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from scripts.doc_maps import fit_bounds  # noqa: E402

BABIL, ASUR, HITIT, MISIR, PERS, MAKEDON, YAHUDA, SUMER = (
    "#c99a2e", "#b5302a", "#3f6fa0", "#d0a040", "#5f8f4e", "#6b4f8f", "#8a6a3a", "#7a7a7a")

C = {
    "Babil": [44.42, 32.54], "Ur": [46.10, 30.96], "Uruk": [45.64, 31.32], "Larsa": [45.85, 31.29],
    "Eşnunna": [44.73, 33.48], "Mari": [40.89, 34.55], "Aşşur": [43.26, 35.46], "Ninova": [43.15, 36.36],
    "Hattuşa": [34.62, 40.02], "Halep": [37.16, 36.20], "Kargamış": [38.04, 36.83], "Kudüs": [35.23, 31.78],
    "Harran": [39.03, 36.86], "Teyma": [38.55, 27.63], "Opis": [44.50, 33.40], "Sippar": [44.25, 33.06],
    "Susa": [48.26, 32.19], "Ekbatana": [48.51, 34.80], "Pasargad": [53.17, 30.20], "Gaugamela": [43.40, 36.60],
    "Pella": [22.52, 40.76], "Sardes": [28.04, 38.49], "Memfis": [31.25, 29.85], "Nippur": [45.23, 32.13],
}
DICLE = [[39.3, 38.5], [40.2, 37.9], [41.5, 37.2], [43.1, 36.3], [43.7, 35.0], [44.4, 33.3], [45.8, 32.5],
         [46.7, 31.6], [47.4, 31.0], [47.8, 30.5], [48.5, 29.95]]
FIRAT = [[38.8, 38.8], [38.3, 37.5], [38.0, 36.7], [39.0, 35.95], [40.1, 35.3], [41.0, 34.5], [42.2, 33.6],
         [43.8, 33.35], [44.4, 32.5], [45.3, 31.3], [46.25, 31.05], [47.4, 31.0]]

BABIL_KUCUK = [[43.9, 33.1], [44.95, 33.1], [44.95, 32.05], [43.9, 32.05]]
HAMMURABI_ULKE = [[40.4, 35.1], [43.0, 35.1], [45.2, 33.9], [46.6, 32.0], [47.5, 30.6], [46.0, 30.3],
                  [44.0, 31.6], [41.6, 33.5], [40.2, 34.3]]
ASUR_EN_GENIS = [[30.2, 31.4], [31.0, 29.4], [32.6, 29.6], [34.9, 31.0], [35.8, 34.0], [35.9, 36.0],
                 [35.2, 37.2], [37.0, 38.2], [42.0, 38.1], [44.6, 37.6], [46.8, 35.5], [47.8, 33.0],
                 [48.0, 31.2], [47.4, 30.1], [45.0, 31.4], [41.5, 33.0], [38.6, 33.2], [36.2, 31.0], [33.0, 30.6]]
BABIL_YENI = [[34.2, 31.0], [35.0, 33.5], [35.8, 36.2], [38.0, 37.3], [41.0, 36.9], [43.5, 35.2], [45.6, 33.8],
              [47.8, 31.0], [47.0, 29.8], [45.0, 30.9], [42.0, 32.4], [38.8, 31.8], [36.2, 29.8], [34.4, 30.0]]
PERS_539 = [[26.5, 40.8], [36.0, 41.5], [44.0, 41.3], [52.0, 39.0], [60.0, 38.5], [61.0, 30.0], [53.0, 26.8],
            [49.0, 29.8], [47.2, 32.6], [45.8, 34.0], [44.8, 35.6], [42.0, 37.4], [37.0, 37.0], [33.0, 36.2],
            [29.5, 36.5], [26.5, 38.5]]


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

M["m_dogus"] = {"taban": "dunya", "bounds": fit_bounds((43.6, 33.2), 9), "durationSec": 14,
    "title": "Tanrının Kapısı", "subtitle": "Babil'in doğuşu, MÖ ~1894",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Babil", "color": BABIL, "poly": BABIL_KUCUK, "start": 6.0, "label": [44.4, 31.85]}],
    "cities": [city("Ur", 0.6, True, "right"), city("Uruk", 0.8, side="left"),
               city("Babil", 5.0, True, "left"), city("Larsa", 8.0, side="right"),
               city("Eşnunna", 8.4, side="right"), city("Mari", 8.8, side="left"), city("Aşşur", 9.2, side="right")],
    "labels": [{"at": [45.8, 30.4], "text": "Sümer", "start": 0.6, "kind": "land"}],
    "years": [{"t": 0.5, "text": "MÖ ~2000"}, {"t": 5.0, "text": "MÖ ~1894"}], "note": "Yaklaşık sınırlar",
    "camera": [{"t": 0, "center": [45.4, 31.6], "zoom": 1.5}, {"t": 5.5, "center": [43.6, 33.2], "zoom": 1.0}]}

M["m_hammurabi"] = {"taban": "dunya", "bounds": fit_bounds((43.5, 33.0), 10), "durationSec": 15,
    "title": "Hammurabi'nin Seferleri", "subtitle": "MÖ 1763–1759",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Babil", "color": BABIL, "poly": BABIL_KUCUK, "start": 0.8, "end": 10.0,
                 "label": [44.4, 31.85]},
                {"name": "Hammurabi'nin Babil'i", "color": BABIL, "poly": HAMMURABI_ULKE, "start": 10.0,
                 "label": [43.0, 33.4]}],
    "routes": [{"points": [C["Babil"], [45.2, 31.9], C["Larsa"]], "color": BABIL, "start": 1.5, "duration": 2.5,
                "label": "Larsa", "dashed": False},
               {"points": [C["Babil"], [44.6, 33.0], C["Eşnunna"]], "color": BABIL, "start": 4.5, "duration": 2.0,
                "dashed": False},
               {"points": [C["Babil"], [42.8, 33.7], [41.6, 34.2], C["Mari"]], "color": BABIL, "start": 7.0,
                "duration": 2.8, "label": "Mari", "dashed": False}],
    "clashes": [{"at": C["Larsa"], "start": 4.0}, {"at": C["Eşnunna"], "start": 6.5}, {"at": C["Mari"], "start": 9.8}],
    "cities": [city("Babil", 0.6, True, "left"), city("Larsa", 1.0, side="right"), city("Eşnunna", 1.0, side="right"),
               city("Mari", 1.0, side="left"), city("Aşşur", 1.0, side="right")],
    "years": [{"t": 0.5, "text": "MÖ 1763"}, {"t": 7.0, "text": "MÖ ~1761"}], "note": "Yaklaşık sınırlar",
    "camera": [{"t": 0, "center": [43.5, 33.0], "zoom": 1.0}]}

M["m_mursili"] = {"taban": "dunya", "bounds": fit_bounds((39.5, 36.2), 14), "durationSec": 14,
    "title": "Hitit Seferi", "subtitle": "I. Murşili, MÖ 1595",
    "rivers": nehirler(0.3),
    "routes": [{"points": [C["Hattuşa"], [35.6, 38.6], [36.6, 37.0], C["Halep"], [38.6, 36.0], [40.1, 35.3],
                           [41.0, 34.5], [42.2, 33.6], [43.8, 33.35], C["Babil"]],
                "color": HITIT, "start": 1.2, "duration": 7.5, "label": "I. Murşili", "dashed": False}],
    "clashes": [{"at": C["Babil"], "start": 8.9}],
    "cities": [city("Hattuşa", 0.6, True, "right"), city("Halep", 3.8, side="left"), city("Babil", 0.6, True, "left")],
    "labels": [{"at": [33.5, 39.2], "text": "Anadolu", "start": 0.4, "kind": "land"},
               {"at": [33.5, 34.4], "text": "Akdeniz", "start": 0.4, "kind": "sea"}],
    "years": [{"t": 0.5, "text": "MÖ 1595"}], "note": "Güzergâh yaklaşıktır",
    "camera": [{"t": 0, "center": [37.0, 38.0], "zoom": 1.3}, {"t": 5.0, "center": [40.5, 35.0], "zoom": 1.0}]}

M["m_asur_golge"] = {"taban": "dunya", "bounds": fit_bounds((40.0, 33.8), 18), "durationSec": 13,
    "title": "Asur'un Gölgesinde", "subtitle": "MÖ 9.–7. yüzyıl",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Asur İmparatorluğu", "color": ASUR, "poly": ASUR_EN_GENIS, "start": 1.0,
                 "label": [40.5, 35.4]}],
    "clashes": [{"at": C["Babil"], "start": 6.0}],
    "cities": [city("Ninova", 0.6, True, "right"), city("Babil", 0.6, True, "left")],
    "labels": SEALAR, "years": [{"t": 0.5, "text": "MÖ ~700"}, {"t": 6.0, "text": "MÖ 689"}],
    "note": "Yaklaşık sınırlar",
    "camera": [{"t": 0, "center": [40.0, 33.8], "zoom": 1.0}, {"t": 6.5, "center": [43.8, 34.0], "zoom": 1.5}]}

M["m_kargamis"] = {"taban": "dunya", "bounds": fit_bounds((37.5, 33.5), 16), "durationSec": 13,
    "title": "Kargamış", "subtitle": "Babil ile Mısır, MÖ 605",
    "rivers": nehirler(0.3),
    "routes": [{"points": [C["Memfis"], [32.8, 30.9], [34.6, 31.4], [35.6, 33.8], [36.6, 35.6], C["Kargamış"]],
                "color": MISIR, "start": 1.0, "duration": 4.5, "label": "Mısır ordusu", "dashed": False},
               {"points": [C["Babil"], [42.2, 33.6], [40.1, 35.3], [38.9, 36.0], C["Kargamış"]], "color": BABIL,
                "start": 3.0, "duration": 4.5, "label": "Nebukadnezar", "dashed": False}],
    "clashes": [{"at": C["Kargamış"], "start": 8.0}],
    "cities": [city("Babil", 0.6, True, "left"), city("Memfis", 0.6, True, "right"),
               city("Kargamış", 0.8, True, "left", "Kargamış (Gaziantep)")],
    "labels": [{"at": [34.0, 34.0], "text": "Akdeniz", "start": 0.4, "kind": "sea"},
               {"at": [31.0, 28.4], "text": "Mısır", "start": 0.4, "kind": "land"}],
    "years": [{"t": 0.5, "text": "MÖ 605"}],
    "camera": [{"t": 0, "center": [37.5, 33.5], "zoom": 1.0}, {"t": 7.5, "center": [38.0, 36.2], "zoom": 1.8}]}

M["m_kudus"] = {"taban": "dunya", "bounds": fit_bounds((39.8, 33.6), 13), "durationSec": 15,
    "title": "Kudüs ve Sürgün", "subtitle": "MÖ 597–586",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Yeni Babil", "color": BABIL, "poly": BABIL_YENI, "start": 0.8, "label": [41.0, 33.6]}],
    "routes": [{"points": [C["Babil"], [42.2, 33.6], [40.1, 35.3], [37.5, 35.6], [36.2, 33.6], C["Kudüs"]],
                "color": BABIL, "start": 1.5, "duration": 4.5, "label": "Babil ordusu", "dashed": False},
               {"points": [C["Kudüs"], [36.2, 33.7], [37.6, 35.7], [40.2, 35.4], [42.3, 33.7], C["Babil"]],
                "color": YAHUDA, "start": 8.5, "duration": 5.0, "label": "Sürgün yolu", "dashed": True}],
    "clashes": [{"at": C["Kudüs"], "start": 6.2}],
    "cities": [city("Babil", 0.6, True, "left"), city("Kudüs", 0.8, True, "left")],
    "labels": [{"at": [34.0, 34.0], "text": "Akdeniz", "start": 0.4, "kind": "sea"}],
    "years": [{"t": 0.5, "text": "MÖ 597"}, {"t": 6.0, "text": "MÖ ~586"}], "note": "Yaklaşık sınırlar ve güzergâh",
    "camera": [{"t": 0, "center": [39.8, 33.6], "zoom": 1.0}]}

M["m_nabonid"] = {"taban": "dunya", "bounds": fit_bounds((40.8, 32.2), 18), "durationSec": 15,
    "title": "Nabonid'in Yolları", "subtitle": "Harran ve Teyma, MÖ 556–543",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Yeni Babil", "color": BABIL, "poly": BABIL_YENI, "start": 0.8, "label": [41.0, 33.6]}],
    "routes": [{"points": [C["Babil"], [42.2, 33.6], [40.1, 35.3], C["Harran"]], "color": BABIL, "start": 1.5,
                "duration": 3.5, "label": "Ay tanrısının şehri", "dashed": True},
               {"points": [C["Babil"], [42.5, 31.0], [40.5, 29.2], C["Teyma"]], "color": BABIL, "start": 7.0,
                "duration": 4.5, "label": "~10 yıl çölde", "dashed": False}],
    "cities": [city("Babil", 0.6, True, "right"), city("Harran", 1.0, True, "right", "Harran (Şanlıurfa)"),
               city("Teyma", 6.8, True, "left", "Teyma vahası")],
    "labels": [{"at": [39.8, 29.8], "text": "Arabistan Çölü", "start": 6.5, "kind": "land"}],
    "years": [{"t": 0.5, "text": "MÖ 556"}, {"t": 7.0, "text": "MÖ ~552"}], "note": "Güzergâh yaklaşıktır",
    "camera": [{"t": 0, "center": [41.0, 34.6], "zoom": 1.4}, {"t": 6.5, "center": [40.8, 32.2], "zoom": 1.0}]}

M["m_kiros"] = {"taban": "dunya", "bounds": fit_bounds((44.0, 34.0), 22), "durationSec": 15,
    "title": "Pers Kralı Kiros", "subtitle": "Babil'in düşüşü, MÖ 539",
    "rivers": nehirler(0.3),
    "regions": [{"name": "Pers İmparatorluğu", "color": PERS, "poly": PERS_539, "start": 0.8, "label": [51.0, 34.8]},
                {"name": "Babil", "color": BABIL, "poly": BABIL_YENI, "start": 0.8, "end": 11.5,
                 "label": [40.5, 33.2]}],
    "routes": [{"points": [C["Ekbatana"], [46.5, 34.2], C["Opis"]], "color": PERS, "start": 2.5, "duration": 3.0,
                "dashed": False},
               {"points": [C["Opis"], C["Sippar"], C["Babil"]], "color": PERS, "start": 6.5, "duration": 3.5,
                "label": "Savaşmadan", "dashed": True}],
    "clashes": [{"at": C["Opis"], "start": 5.6}],
    "cities": [city("Babil", 0.6, True, "left"), city("Ekbatana", 0.6, side="right"), city("Pasargad", 0.6, side="right"),
               city("Opis", 5.0, side="right"), city("Sippar", 7.5, side="left")],
    "labels": SEALAR, "years": [{"t": 0.5, "text": "MÖ 539"}], "note": "Yaklaşık sınırlar; Opis'in yeri tartışmalı",
    "camera": [{"t": 0, "center": [44.0, 34.0], "zoom": 1.0}, {"t": 4.5, "center": [44.6, 33.2], "zoom": 2.6}]}

M["m_iskender"] = {"taban": "dunya", "bounds": fit_bounds((34.0, 36.0), 28), "durationSec": 15,
    "title": "İskender Babil'de", "subtitle": "MÖ 331–323",
    "rivers": nehirler(0.3),
    "routes": [{"points": [C["Pella"], [26.4, 40.2], C["Sardes"], [32.0, 37.5], [35.5, 36.9], C["Halep"],
                           [39.5, 36.6], C["Gaugamela"]], "color": MAKEDON, "start": 1.0, "duration": 6.0,
                "label": "İskender", "dashed": False},
               {"points": [C["Gaugamela"], [43.7, 35.0], [44.3, 33.6], C["Babil"]], "color": MAKEDON,
                "start": 8.0, "duration": 3.0, "dashed": False}],
    "clashes": [{"at": C["Gaugamela"], "start": 7.2}],
    "cities": [city("Pella", 0.6, True, "right", "Pella (Makedonya)"), city("Gaugamela", 6.8, side="right",
               label="Gaugamela (Erbil yakınları)"), city("Babil", 0.6, True, "left")],
    "labels": [{"at": [33.0, 39.2], "text": "Anadolu", "start": 0.4, "kind": "land"},
               {"at": [31.0, 34.0], "text": "Akdeniz", "start": 0.4, "kind": "sea"}],
    "years": [{"t": 0.5, "text": "MÖ 334"}, {"t": 7.0, "text": "MÖ 331"}], "note": "Güzergâh yaklaşıktır",
    "camera": [{"t": 0, "center": [34.0, 36.0], "zoom": 1.0}, {"t": 8.0, "center": [43.0, 34.5], "zoom": 1.8}]}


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
