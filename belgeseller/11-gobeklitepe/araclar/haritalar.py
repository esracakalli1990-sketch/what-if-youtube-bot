"""Göbeklitepe: MapStory haritaları (gerçek boylam/enlem; konumlar yaklaşık, nehirler bugünkü yataklar).

Taban 24000 px genişliğinde (≈67 px/derece): yerel haritalarda boylam genişliği 5°'nin altına inilmez,
yoksa taban bulanıklaşır.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from scripts.doc_maps import fit_bounds  # noqa: E402

NEOLITIK, TARIM, SUMER = "#c99a2e", "#5f8f4e", "#7a7a7a"

C = {
    "Göbeklitepe": [38.92, 37.22], "Şanlıurfa": [38.79, 37.16], "Nevalı Çori": [38.60, 37.48],
    "Karahantepe": [39.42, 37.10], "Çayönü": [39.73, 38.22], "Diyarbakır": [40.23, 37.91],
    "Çatalhöyük": [32.83, 37.67], "Harran": [39.03, 36.86], "Uruk": [45.64, 31.32],
}
FIRAT = [[39.2, 38.6], [38.8, 37.95], [38.5, 37.62], [38.32, 37.48], [38.1, 37.25], [37.99, 37.03],
         [38.0, 36.7], [38.3, 36.2], [39.0, 35.95], [40.1, 35.3], [41.0, 34.5], [42.2, 33.6],
         [43.8, 33.35], [44.4, 32.5], [45.3, 31.3], [46.25, 31.05], [47.4, 31.0]]
DICLE = [[39.3, 38.5], [40.2, 37.9], [41.5, 37.2], [43.1, 36.3], [43.7, 35.0], [44.4, 33.3], [45.8, 32.5],
         [46.7, 31.6], [47.4, 31.0], [47.8, 30.5], [48.5, 29.95]]
HILAL = [[35.0, 31.0], [35.6, 34.0], [36.2, 36.4], [37.8, 37.6], [40.0, 38.1], [43.0, 37.4], [45.6, 35.2],
         [47.8, 32.0], [48.6, 30.2], [46.8, 30.4], [44.6, 32.4], [42.6, 34.6], [40.0, 36.2], [37.6, 35.8],
         [36.4, 33.4], [35.8, 30.6]]


def city(name, start, major=False, side=None, label=None):
    c = {"at": C[name], "label": label or name, "start": start}
    if major:
        c["major"] = True
    if side:
        c["side"] = side
    return c


M = {}

# 1.2 — Nevalı Çori ve Atatürk Barajı gölü
M["m_bolge"] = {"taban": "dunya", "bounds": fit_bounds((38.9, 37.45), 6), "durationSec": 14,
    "title": "Göbeklitepe ve Nevalı Çori", "subtitle": "Şanlıurfa, Fırat havzası",
    "rivers": [{"points": FIRAT, "name": "Fırat", "start": 0.3, "labelAt": [38.15, 37.05]}],
    "cities": [city("Şanlıurfa", 0.6, side="left"), city("Göbeklitepe", 1.2, True, "right"),
               city("Nevalı Çori", 5.0, True, "left")],
    "labels": [{"at": [38.55, 37.78], "text": "Atatürk Barajı Gölü", "start": 7.5, "kind": "sea"}],
    "years": [{"t": 0.5, "text": "1983–1991"}], "note": "Konumlar yaklaşıktır",
    "camera": [{"t": 0, "center": [38.9, 37.3], "zoom": 1.3}, {"t": 5.0, "center": [38.8, 37.45], "zoom": 1.0}]}

# 2.3 — Bereketli Hilal ve Çanak Çömleksiz Neolitik yerleşimler
M["m_hilal"] = {"taban": "dunya", "bounds": fit_bounds((39.8, 34.6), 18), "durationSec": 15,
    "title": "Bereketli Hilal", "subtitle": "Çanak Çömleksiz Neolitik, MÖ ~9500–7000",
    "rivers": [{"points": DICLE, "name": "Dicle", "start": 0.3, "labelAt": [43.9, 35.0]},
               {"points": FIRAT, "name": "Fırat", "start": 1.1, "labelAt": [40.3, 34.7]}],
    "regions": [{"name": "Bereketli Hilal", "color": TARIM, "poly": HILAL, "start": 1.8,
                 "label": [41.6, 35.6]}],
    "cities": [city("Göbeklitepe", 3.0, True, "left"), city("Nevalı Çori", 5.0, side="left"),
               city("Çayönü", 6.0, side="right"), city("Karahantepe", 7.0, side="right"),
               city("Çatalhöyük", 9.0, side="right", label="Çatalhöyük (daha sonra)")],
    "labels": [{"at": [33.8, 34.2], "text": "Akdeniz", "start": 0.4, "kind": "sea"},
               ],
    "years": [{"t": 0.5, "text": "MÖ ~9500"}], "note": "Konumlar ve sınırlar yaklaşıktır",
    "camera": [{"t": 0, "center": [39.8, 34.6], "zoom": 1.0}, {"t": 6.5, "center": [39.0, 37.0], "zoom": 1.8}]}

# 9.1 — Karacadağ: evcil siyezin yabani akrabası
M["m_karacadag"] = {"taban": "dunya", "bounds": fit_bounds((39.45, 37.5), 6), "durationSec": 14,
    "title": "Karacadağ", "subtitle": "Siyez buğdayının yabani akrabası",
    "rivers": [{"points": FIRAT, "name": "Fırat", "start": 0.3, "labelAt": [38.15, 37.05]},
               {"points": DICLE, "name": "Dicle", "start": 0.5, "labelAt": [40.6, 37.75]}],
    "cities": [city("Göbeklitepe", 0.9, True, "left"), city("Diyarbakır", 1.2, side="right")],
    "regions": [{"name": "Karacadağ", "color": TARIM,
                 "poly": [[39.45, 37.95], [40.15, 37.9], [40.25, 37.5], [39.85, 37.35], [39.45, 37.5]],
                 "start": 4.0, "label": [39.85, 37.66]}],
    "routes": [{"points": [[39.8, 37.62], [39.4, 37.45], C["Göbeklitepe"]], "color": TARIM, "start": 7.0,
                "duration": 3.0, "dashed": True}],
    "years": [{"t": 0.5, "text": "1997 genetik çalışma"}], "note": "Konumlar yaklaşıktır",
    "camera": [{"t": 0, "center": [39.2, 37.3], "zoom": 1.2}, {"t": 4.0, "center": [39.45, 37.5], "zoom": 1.0}]}

# 11.0 — Taş Tepeler
M["m_tastepeler"] = {"taban": "dunya", "bounds": fit_bounds((39.1, 37.2), 5.4), "durationSec": 15,
    "title": "Taş Tepeler", "subtitle": "Şanlıurfa çevresindeki Neolitik yerleşimler",
    "cities": [city("Şanlıurfa", 0.6, side="left"), city("Göbeklitepe", 1.2, True, "right"),
               city("Karahantepe", 4.5, True, "right"), city("Nevalı Çori", 6.5, side="left"),
               city("Harran", 8.0, side="right", label="Harran")],
    "regions": [{"name": "Taş Tepeler", "color": NEOLITIK,
                 "poly": [[38.55, 37.55], [39.75, 37.5], [39.85, 36.95], [38.7, 36.95]],
                 "start": 3.0, "label": [39.25, 36.92]}],
    "rivers": [{"points": FIRAT, "name": "Fırat", "start": 0.3, "labelAt": [38.15, 37.05]}],
    "years": [{"t": 0.5, "text": "2021'den beri kazı"}], "note": "Konumlar yaklaşıktır",
    "camera": [{"t": 0, "center": [38.95, 37.2], "zoom": 1.4}, {"t": 4.0, "center": [39.1, 37.2], "zoom": 1.0}]}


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
