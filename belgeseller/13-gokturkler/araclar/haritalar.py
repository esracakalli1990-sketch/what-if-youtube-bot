"""Göktürkler: MapStory haritaları (gerçek boylam/enlem; konumlar ve sınırlar yaklaşık).

Bozkır haritaları geniş: boylam genişliği 26°–95°. Sınır çokgenleri kaba çizimdir (ekranda
"Konumlar ve sınırlar yaklaşıktır" notu var).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from scripts.doc_maps import fit_bounds  # noqa: E402

TURK, JUAN, CIN, SASANI, AKHUN, UYGUR, ROTA = "#c99a2e", "#6d6aa8", "#a8483c", "#3f7f8c", "#7a6a5a", "#4f8a4f", "#d9b44a"

C = {
    "Ötüken": [101.6, 47.4], "Orhun": [102.8, 47.6], "Çangan": [108.9, 34.3], "Semerkant": [66.96, 39.65],
    "Buhara": [64.42, 39.77], "Konstantinopolis": [28.98, 41.01], "Ktesifon": [44.58, 33.09],
    "Kerç": [36.47, 45.36], "Beşbalık": [89.1, 44.1], "Karabalgasun": [102.66, 47.43],
}
JUAN_POLY = [[88, 50], [100, 52], [115, 49.5], [118, 44.5], [108, 41.5], [96, 42], [88, 45]]
WEI_POLY = [[100, 36], [104, 40.5], [111, 40.5], [113, 36], [111, 31], [104, 30], [100, 32]]
CIN_POLY = [[98, 36], [105, 41], [115, 41.5], [122, 40.5], [121, 30], [113, 23], [104, 23], [100, 28]]
TURK_POLY = [[34, 47.5], [45, 49.5], [60, 52], [80, 53], [100, 53], [118, 51], [125, 45.5], [118, 42.5],
             [106, 41.5], [95, 41.5], [80, 40], [70, 37.5], [62, 37.5], [55, 41], [48, 42.5], [40, 44.5], [34, 45.5]]
BATI_POLY = [[34, 47.5], [45, 49.5], [60, 52], [80, 53], [88, 51], [88, 44], [80, 40], [70, 37.5], [62, 37.5],
             [55, 41], [48, 42.5], [40, 44.5], [34, 45.5]]
DOGU_POLY = [[88, 51], [100, 53], [118, 51], [125, 45.5], [118, 42.5], [106, 41.5], [95, 41.5], [88, 44]]
SASANI_POLY = [[44, 30], [47, 37], [53, 37.5], [58, 38], [62, 36.5], [61.5, 28], [56, 26], [50, 28.5], [46, 29]]
AKHUN_POLY = [[60, 36.5], [64, 40], [70, 40.5], [75, 37], [72, 33], [64, 33]]
UYGUR_POLY = [[100, 50.5], [108, 51], [110, 48.5], [105, 47.8], [100, 48.5]]
BASMIL_POLY = [[85, 45.5], [92, 46], [94, 43.5], [88, 42.5], [84, 43.5]]
KARLUK_POLY = [[76, 47.5], [84, 48.5], [85, 45.5], [80, 44], [75, 45]]
OTUKEN_POLY = [[98, 49], [104, 49], [105.5, 46], [100, 45.5], [97.5, 47]]


def city(name, start, major=False, side=None, label=None):
    c = {"at": C[name], "label": label or name, "start": start}
    if major:
        c["major"] = True
    if side:
        c["side"] = side
    return c


M = {}

# 1.3 — Altay'ın demircileri ve efendileri Juan-juanlar; güneyde Batı Wei
M["m_bozkir"] = {"taban": "dunya", "bounds": fit_bounds((101.0, 42.5), 40), "durationSec": 14,
    "title": "Bozkırda Güç Dengesi", "subtitle": "Türkler Juan-juanlara bağlı",
    "regions": [{"name": "Juan-juan", "color": JUAN, "poly": JUAN_POLY, "start": 0.6, "label": [104.0, 47.0]},
                {"name": "Batı Wei", "color": CIN, "poly": WEI_POLY, "start": 2.0, "label": [106.0, 37.0]}],
    "cities": [city("Çangan", 2.6, side="right")],
    "labels": [{"at": [88.5, 48.6], "text": "Altay Dağları", "start": 1.2},
               {"at": [87.0, 47.2], "text": "Türkler", "start": 3.4}],
    "years": [{"t": 0.5, "text": "6. yüzyıl başı"}], "note": "Konumlar ve sınırlar yaklaşıktır",
    "camera": [{"t": 0, "center": [101.0, 42.5], "zoom": 1.0}, {"t": 5.0, "center": [96.0, 45.0], "zoom": 1.15}]}

# 3.1 — İmparatorluk doğudan batıya; Akhunlar ve Sasaniler
M["m_genisleme"] = {"taban": "dunya", "bounds": fit_bounds((78.0, 40.0), 95), "durationSec": 15,
    "title": "Doğudan Batıya", "subtitle": "Göktürk Kağanlığı, 6. yüzyılın sonu",
    "regions": [{"name": "Göktürk Kağanlığı", "color": TURK, "poly": TURK_POLY, "start": 2.5, "label": [78.0, 47.5]},
                {"name": "Sasani", "color": SASANI, "poly": SASANI_POLY, "start": 0.6, "label": [53.0, 32.0]},
                {"name": "Akhun", "color": AKHUN, "poly": AKHUN_POLY, "start": 1.0, "end": 2.6, "label": [68.0, 36.0]}],
    "cities": [city("Ötüken", 1.4, True, "right"), city("Semerkant", 3.2, side="left"),
               city("Kerç", 4.2, side="left", label="Kırım")],
    "labels": [{"at": [35.0, 43.0], "text": "Karadeniz", "start": 0.4, "kind": "sea"},
               {"at": [50.8, 42.0], "text": "Hazar", "start": 0.4, "kind": "sea"}],
    "years": [{"t": 0.5, "text": "552–576"}], "note": "Konumlar ve sınırlar yaklaşıktır",
    "camera": [{"t": 0, "center": [78.0, 40.0], "zoom": 1.0}]}

# 4.3 — İpek için Bizans'a: Soğd'dan Hazar'ın kuzeyinden Konstantinopolis'e
M["m_bizans"] = {"taban": "dunya", "bounds": fit_bounds((50.0, 41.0), 50), "durationSec": 15,
    "title": "İpek İçin Bizans'a", "subtitle": "Türk elçiliği Konstantinopolis'te, 568",
    "regions": [{"name": "Sasani", "color": SASANI, "poly": SASANI_POLY, "start": 0.6, "label": [53.0, 32.0]}],
    "cities": [city("Semerkant", 1.2, True, "right"), city("Ktesifon", 1.6, side="left"),
               city("Konstantinopolis", 2.2, True, "left")],
    "routes": [{"points": [C["Semerkant"], [60.0, 44.5], [52.0, 47.5], [44.0, 46.0], [38.0, 45.0], [32.0, 43.0],
                           C["Konstantinopolis"]], "color": ROTA, "start": 3.5, "duration": 5.0, "dashed": True}],
    "labels": [{"at": [35.0, 43.3], "text": "Karadeniz", "start": 0.4, "kind": "sea"},
               {"at": [50.8, 42.0], "text": "Hazar", "start": 0.4, "kind": "sea"},
               {"at": [60.0, 45.0], "text": "Aral", "start": 0.4, "kind": "sea"}],
    "years": [{"t": 0.5, "text": "568"}], "note": "Güzergâh yaklaşıktır",
    "camera": [{"t": 0, "center": [50.0, 41.0], "zoom": 1.0}]}

# 5.1 — Bölünme: Doğu ve Batı Göktürk; güneyde Sui Çin'i
M["m_bolunme"] = {"taban": "dunya", "bounds": fit_bounds((82.0, 42.0), 90), "durationSec": 14,
    "title": "Bölünme", "subtitle": "Doğu ve Batı Göktürk, 582 civarı",
    "regions": [{"name": "Batı Göktürk", "color": TURK, "poly": BATI_POLY, "start": 1.6, "label": [62.0, 47.0]},
                {"name": "Doğu Göktürk", "color": "#b5822a", "poly": DOGU_POLY, "start": 1.0, "label": [104.0, 47.5]},
                {"name": "Sui", "color": CIN, "poly": CIN_POLY, "start": 2.6, "label": [110.0, 32.0]}],
    "years": [{"t": 0.5, "text": "582"}], "note": "Konumlar ve sınırlar yaklaşıktır",
    "camera": [{"t": 0, "center": [82.0, 42.0], "zoom": 1.0}]}

# 6.3 — Ötüken'e dönüş: İkinci Kağanlık ve Tang Çin'i
M["m_otuken"] = {"taban": "dunya", "bounds": fit_bounds((105.0, 42.0), 30), "durationSec": 14,
    "title": "Ötüken", "subtitle": "İkinci Göktürk Kağanlığı, 682",
    "regions": [{"name": "Ötüken", "color": TURK, "poly": OTUKEN_POLY, "start": 2.0, "label": [100.5, 48.3]},
                {"name": "Tang", "color": CIN, "poly": CIN_POLY, "start": 0.6, "label": [110.0, 36.5]}],
    "cities": [city("Orhun", 2.8, True, "right", label="Orhun Vadisi"), city("Çangan", 1.2, side="right")],
    "routes": [{"points": [[111.0, 40.8], [108.0, 43.5], [104.5, 46.0], C["Orhun"]], "color": ROTA,
                "start": 3.5, "duration": 3.5, "dashed": True}],
    "years": [{"t": 0.5, "text": "682"}], "note": "Konumlar ve sınırlar yaklaşıktır",
    "camera": [{"t": 0, "center": [105.0, 42.0], "zoom": 1.0}]}

# 9.1 — Yıkılış: Uygur, Basmıl, Karluk
M["m_yikilis"] = {"taban": "dunya", "bounds": fit_bounds((94.0, 46.0), 32), "durationSec": 14,
    "title": "Yıkılış", "subtitle": "Uygur, Basmıl ve Karluk ayaklanması, 742",
    "regions": [{"name": "Ötüken", "color": TURK, "poly": OTUKEN_POLY, "start": 0.6, "label": [100.5, 47.0]},
                {"name": "Uygur", "color": UYGUR, "poly": UYGUR_POLY, "start": 1.6, "label": [105.0, 50.0]},
                {"name": "Basmıl", "color": JUAN, "poly": BASMIL_POLY, "start": 2.2, "label": [89.0, 44.4]},
                {"name": "Karluk", "color": SASANI, "poly": KARLUK_POLY, "start": 2.8, "label": [80.0, 46.4]}],
    "routes": [{"points": [[105.0, 49.5], [102.5, 47.8]], "color": ROTA, "start": 4.0, "duration": 2.0},
               {"points": [[89.5, 44.5], [95.0, 46.0], [100.0, 47.0]], "color": ROTA, "start": 4.3, "duration": 2.5}],
    "years": [{"t": 0.5, "text": "742–745"}], "note": "Konumlar ve sınırlar yaklaşıktır",
    "camera": [{"t": 0, "center": [94.0, 46.0], "zoom": 1.0}]}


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
