"""Tutankamon: MapStory haritaları (gerçek boylam/enlem; konumlar yaklaşık, nehirler bugünkü yataklar).

Taban 24000 px genişliğinde (≈67 px/derece): yerel haritalarda boylam genişliği 5°'nin altına inilmez,
yoksa taban bulanıklaşır.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from scripts.doc_maps import fit_bounds  # noqa: E402

MISIR, HITIT, MITANNI, ROTA = "#c99a2e", "#8a5a3c", "#6d6aa8", "#d9b44a"

C = {
    "Memfis": [31.25, 29.85], "Amarna": [30.90, 27.65], "Teb": [32.64, 25.70], "Abydos": [31.92, 26.18],
    "Krallar Vadisi": [32.60, 25.74], "Karnak": [32.66, 25.72], "Gize": [31.13, 29.98],
    "Hattuşa": [34.62, 40.02], "Kargamış": [38.03, 36.83], "Kadeş": [36.52, 34.56],
    "Vaşukanni": [40.07, 36.83], "Ugarit": [35.78, 35.60],
}
NIL = [[32.89, 24.09], [32.88, 24.9], [32.62, 25.45], [32.64, 25.70], [32.72, 26.16], [32.2, 26.12],
       [31.9, 26.3], [31.55, 26.75], [31.18, 27.18], [30.90, 27.65], [30.75, 28.10], [30.85, 28.6],
       [31.10, 29.07], [31.20, 29.6], [31.23, 30.05], [31.05, 30.45], [30.75, 30.9], [30.40, 31.45]]
NIL_DOGU = [[31.05, 30.45], [31.3, 30.8], [31.6, 31.15], [31.82, 31.45]]
MISIR_POLY = [[29.6, 31.3], [32.4, 31.4], [33.0, 29.9], [32.8, 27.6], [33.3, 25.6], [33.2, 24.0],
              [32.4, 24.0], [31.9, 25.6], [30.4, 27.4], [30.3, 29.6]]
HITIT_POLY = [[29.5, 41.0], [36.5, 41.3], [38.5, 39.2], [38.6, 36.4], [36.4, 35.0], [35.6, 36.6],
              [32.5, 36.8], [29.8, 38.4]]
MITANNI_POLY = [[37.9, 37.7], [42.5, 37.6], [43.0, 35.8], [40.0, 35.3], [37.9, 36.2]]


def city(name, start, major=False, side=None, label=None):
    c = {"at": C[name], "label": label or name, "start": start}
    if major:
        c["major"] = True
    if side:
        c["side"] = side
    return c


M = {}

# 1.1 — Nil vadisi: Memfis, Amarna (Ahetaton), Teb
M["m_nil"] = {"taban": "dunya", "bounds": fit_bounds((31.8, 27.8), 10), "durationSec": 14,
    "title": "Nil Vadisi", "subtitle": "Akhenaton'un yeni başkenti, MÖ ~1346",
    "rivers": [{"points": NIL, "name": "Nil", "start": 0.3, "labelAt": [31.45, 28.6]},
               {"points": NIL_DOGU, "start": 0.6}],
    "cities": [city("Memfis", 1.0, side="left"), city("Teb", 1.8, side="right", label="Teb (Luksor)"),
               city("Amarna", 4.0, True, "left", label="Amarna (Ahetaton)")],
    "labels": [{"at": [33.9, 27.0], "text": "Kızıldeniz", "start": 0.6, "kind": "sea"}],
    "years": [{"t": 0.5, "text": "MÖ ~1346"}], "note": "Konumlar yaklaşıktır",
    "camera": [{"t": 0, "center": [31.8, 27.8], "zoom": 1.0}, {"t": 5.0, "center": [31.4, 27.9], "zoom": 1.2}]}

# 2.1 — Saray Amarna'dan ayrılıyor: Memfis ve Teb
M["m_donus"] = {"taban": "dunya", "bounds": fit_bounds((31.8, 27.8), 10), "durationSec": 14,
    "title": "Eski Tanrılara Dönüş", "subtitle": "Saray Amarna'yı terk ediyor",
    "rivers": [{"points": NIL, "name": "Nil", "start": 0.3, "labelAt": [31.45, 28.6]},
               {"points": NIL_DOGU, "start": 0.6}],
    "cities": [city("Amarna", 0.8, True, "left"), city("Memfis", 3.0, True, "left"),
               city("Teb", 5.5, True, "right", label="Teb (Luksor)")],
    "routes": [{"points": [C["Amarna"], [31.0, 28.6], C["Memfis"]], "color": ROTA, "start": 2.0, "duration": 2.5},
               {"points": [C["Amarna"], [31.4, 27.0], [32.1, 26.1], C["Teb"]], "color": ROTA, "start": 4.5,
                "duration": 2.5, "dashed": True}],
    "years": [{"t": 0.5, "text": "MÖ ~1332"}], "note": "Konumlar yaklaşıktır",
    "camera": [{"t": 0, "center": [31.8, 27.8], "zoom": 1.0}]}

# 5.0 — Mısır'dan Hitit kralına mektup
M["m_hitit"] = {"taban": "dunya", "bounds": fit_bounds((34.0, 35.0), 21), "durationSec": 15,
    "title": "Mısır ve Hitit", "subtitle": "Kraliçenin mektubu, MÖ ~1323",
    "regions": [{"name": "Mısır", "color": MISIR, "poly": MISIR_POLY, "start": 0.4, "label": [30.2, 30.0]},
                {"name": "Hitit", "color": HITIT, "poly": HITIT_POLY, "start": 1.2, "label": [33.6, 39.2]}],
    "rivers": [{"points": NIL, "start": 0.3}, {"points": NIL_DOGU, "start": 0.3}],
    "cities": [city("Memfis", 1.8, side="left"), city("Hattuşa", 2.4, True, "right"),
               city("Kargamış", 3.0, side="right")],
    "routes": [{"points": [C["Memfis"], [33.5, 31.6], [35.6, 34.5], [36.4, 36.6], C["Hattuşa"]],
                "color": ROTA, "start": 4.0, "duration": 4.0, "dashed": True}],
    "labels": [{"at": [31.0, 33.4], "text": "Akdeniz", "start": 0.4, "kind": "sea"}],
    "years": [{"t": 0.5, "text": "MÖ ~1323"}], "note": "Konumlar ve sınırlar yaklaşıktır",
    "camera": [{"t": 0, "center": [34.0, 35.0], "zoom": 1.0}]}

# 6.0 — Teb: Krallar Vadisi, Nil'in batı yakası
M["m_vadi"] = {"taban": "dunya", "bounds": fit_bounds((32.6, 25.9), 5), "durationSec": 14,
    "title": "Krallar Vadisi", "subtitle": "Teb'in karşısında, Nil'in batı yakası",
    "rivers": [{"points": NIL, "name": "Nil", "start": 0.3, "labelAt": [32.95, 25.3]}],
    "cities": [city("Teb", 0.8, side="right", label="Teb (Luksor)"),
               city("Krallar Vadisi", 2.5, True, "left")],
    "years": [{"t": 0.5, "text": "KV62"}], "note": "Konumlar yaklaşıktır",
    "camera": [{"t": 0, "center": [32.6, 25.9], "zoom": 1.0}, {"t": 4.0, "center": [32.6, 25.75], "zoom": 1.3}]}

# 12.2 — Hançerin olası yolu: Mitanni/Anadolu → Mısır
M["m_hancer"] = {"taban": "dunya", "bounds": fit_bounds((35.5, 33.6), 24), "durationSec": 15,
    "title": "Krallar Arası Hediyeler", "subtitle": "Hançer nerede dövüldü?",
    "regions": [{"name": "Hitit", "color": HITIT, "poly": HITIT_POLY, "start": 0.6, "label": [33.6, 39.2]},
                {"name": "Mitanni", "color": MITANNI, "poly": MITANNI_POLY, "start": 1.2, "label": [40.4, 36.4]},
                {"name": "Mısır", "color": MISIR, "poly": MISIR_POLY, "start": 1.8, "label": [30.2, 30.0]}],
    "rivers": [{"points": NIL, "start": 0.3}, {"points": NIL_DOGU, "start": 0.3}],
    "cities": [city("Vaşukanni", 2.4, side="right"), city("Amarna", 3.0, True, "left")],
    "routes": [{"points": [C["Vaşukanni"], [38.0, 36.5], [36.2, 34.8], [34.5, 31.5], [32.0, 29.5], C["Amarna"]],
                "color": ROTA, "start": 4.0, "duration": 4.0, "dashed": True}],
    "labels": [{"at": [31.0, 33.4], "text": "Akdeniz", "start": 0.4, "kind": "sea"}],
    "years": [{"t": 0.5, "text": "MÖ 14. yüzyıl"}], "note": "Konumlar ve sınırlar yaklaşıktır",
    "camera": [{"t": 0, "center": [35.5, 33.6], "zoom": 1.0}]}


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
