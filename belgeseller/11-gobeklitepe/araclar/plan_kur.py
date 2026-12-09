"""Göbeklitepe belgeseli: senaryo.md → senaryo.json.

Görsel kavramı (kullanıcı kararı): Mısır/Hitit gibi gerçek müze eserleri (Commons), gerçek mekân
videoları (Pexels/Commons) ve hareketli haritalar. Yapay zekâ klibi yok.
Çekimler `cekimler.py`'de (anahtar "bölüm.paragraf"), görseller `gorseller.py`'de, haritalar `haritalar.py`'de.

    python belgeseller/11-gobeklitepe/araclar/plan_kur.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parents[1]))
sys.path.insert(0, str(HERE))

try:
    from cekimler import SHOTS, CARDS  # noqa: E402
except ImportError:          # taslak (yalnızca ses) aşaması
    SHOTS, CARDS = {}, {}
try:
    from gorseller import IMAGES, STOCK  # noqa: E402
except ImportError:
    IMAGES, STOCK = {}, {}
try:
    from haritalar import M as MAPS  # noqa: E402
except ImportError:
    MAPS = {}
try:
    from gorseller import THUMBS  # noqa: E402
except ImportError:
    THUMBS = []

SEYFULLAH_KARTAL = "mF7tIc9VLrznhGooGjaT"
MUZIK = ["gizem", "derin", "derin", "tapinak", "gizem", "karanlik", "agir", "gizem", "karanlik", "derin", "huzun", "tapinak", "gizem", "huzun"]


def tr_title(text: str) -> str:
    def word(w):
        if re.fullmatch(r"[IVX]+\.", w):   # Roma rakamı (II.) olduğu gibi kalır
            return w
        low = w.replace("I", "ı").replace("İ", "i").lower()
        first = {"i": "İ", "ı": "I"}.get(low[0], low[0].upper())
        return first + low[1:] if low.rstrip("?!.,") not in ("ve", "mı", "mi") else low
    return " ".join(word(w) for w in text.split())


def parse(md: str) -> list[dict]:
    body = md.split("# DOĞRULA")[0]
    chapters, ch = [], None
    for line in body.splitlines():
        line = line.strip()
        if line.startswith("## "):
            title = line[3:].strip()
            title = tr_title(title.split("—", 1)[1].strip() if "—" in title else title)
            ch = {"title": title, "paragraphs": []}
            chapters.append(ch)
            continue
        if line.startswith("*Kart:"):
            parts = [p.strip() for p in line.strip("*").split("·")]
            ch["card"] = {"kicker": parts[0].replace("Kart:", "").strip().upper(), "date": " · ".join(parts[2:])}
            continue
        if not line or line.startswith(("#", "*", ">", "---", "|", "-", "[EKRAN")):
            continue
        ch["paragraphs"].append({"text": line})
    for ci, c in enumerate(chapters):
        c["music"] = MUZIK[ci % len(MUZIK)]
        if c.get("card") and str(ci) in CARDS:
            c["card"]["image"] = CARDS[str(ci)]
        for pi, p in enumerate(c["paragraphs"]):
            p["shots"] = [dict(s) for s in SHOTS.get(f"{ci}.{pi}", [{"clip": "klipler/TBD.mp4"}])]
    return chapters


# Metni sonradan uzayan paragrafların haritalarına pay (ses önbelleği eski süreyi gösterir)
EK_SURE = {}


def stretch_maps(data: dict) -> None:
    """Haritaları gerçek ses yuvasına göre uzat (build/audio varsa)."""
    manifest = ROOT / "build" / "audio" / "manifest.json"
    if not manifest.exists() or not data["maps"]:
        return
    from scripts import doc_timeline as dt
    from haritalar import esnet
    audio = json.loads(manifest.read_text(encoding="utf-8"))
    for ci, ch in enumerate(data["chapters"]):
        for pi, para in enumerate(ch["paragraphs"]):
            au = audio[ci][pi]
            words = json.loads((ROOT / "build" / au["words_path"]).read_text(encoding="utf-8")) \
                if "words_path" in au else au.get("words", [])
            cuts = dt._cut_points(words, len(para["shots"]), au["duration"])
            bounds = [0.0] + cuts + [au["duration"] + dt.PARAGRAPH_GAP]
            for si, shot in enumerate(para["shots"]):
                if "map" in shot and si + 1 < len(bounds):
                    slot = bounds[si + 1] - bounds[si] + 1.0 + EK_SURE.get(shot["map"], 0.0)
                    data["maps"][shot["map"]] = esnet(data["maps"][shot["map"]], max(slot, 8.0))


def main():
    md = (ROOT / "senaryo.md").read_text(encoding="utf-8")
    yavuz = json.loads((ROOT.parent / "04-yavuz" / "senaryo.json").read_text(encoding="utf-8"))
    data = {
        "slug": "11-gobeklitepe",
        "title": "Göbeklitepe'nin Tam Hikâyesi | 12 Bin Yıllık Tapınağın Gerçeği",
        "description": (
            "Şanlıurfa'nın yanında, köylülerin yüzyıllardır Göbekli Tepe dediği alçak bir tepe. "
            "Altında Stonehenge'den de, Mısır piramitlerinden de yaklaşık yedi bin yıl daha eski dev taş çemberler vardı.\n\n"
            "Bu belgeselde tepenin otuz yıl boyunca Orta Çağ mezarlığı sanılmasından Klaus Schmidt'in keşfine, "
            "insan figürü olan T biçimli dikilitaşlardan Akbaba Taşı'na, on tonluk taşların taş aletlerle nasıl dikildiğinden "
            "\"önce tapınak, sonra şehir\" fikrinin bugün neden tartışıldığına, Karacadağ'daki ilk buğdaydan "
            "Karahantepe, Sayburç ve Urfa Adamı'na kadar Göbeklitepe'nin tam hikâyesini gerçek görüntüler eşliğinde anlatıyoruz. "
            "Uzaylı ve kayıp uygarlık iddialarını da bulgularla karşılaştırıyoruz. Tartışmalı bilgiler anlatımda öyle belirtilmiştir.\n\n"
            "Serinin önceki bölümleri: Babil → https://youtu.be/BqdNbrDEiSg · "
            "Asurlular → https://youtu.be/CdabItj9b1Q · Sümerler → https://youtu.be/VvycZragKNw · "
            "Antik Mısır → https://youtu.be/Ns-ozDX_Y6g · Hititler → https://youtu.be/ibuMFDr7rmI"),
        "tags": ["göbeklitepe", "göbekli tepe", "göbeklitepe belgesel", "karahantepe", "taş tepeler", "şanlıurfa",
                 "urfa adamı", "akbaba taşı", "klaus schmidt", "neolitik", "en eski tapınak", "antik tarih",
                 "tarih belgeseli", "belgesel", "türkçe belgesel"],
        "hashtags": ["#Göbeklitepe", "#Şanlıurfa", "#AntikTarih", "#Belgesel", "#Tarih"],
        "ai_disclosure": "",
        "sources": [
            "Klaus Schmidt, Göbekli Tepe: En Eski Tapınağı Yapanlar (özgün: Sie bauten die ersten Tempel, 2006)",
            "Lee Clare, Göbekli Tepe, Turkey: A brief summary of research at a new World Heritage Site (DAI, 2020)",
            "Gresky, Haelm & Clare, Modified human crania from Göbekli Tepe, Science Advances (2017)",
            "Dietrich ve ark., The role of cult and feasting in the emergence of Neolithic communities, Antiquity (2012)",
            "Peters & Schmidt, Animals in the symbolic world of Pre-Pottery Neolithic Göbekli Tepe (2004)",
            "Heun ve ark., Site of Einkorn Wheat Domestication Identified by DNA Fingerprinting, Science (1997)",
            "Necmi Karul, Buried Buildings at Pre-Pottery Neolithic Karahantepe (2021)",
            "Eylem Özdoğan, The Sayburç reliefs: a narrative scene from the Neolithic, Antiquity (2022)",
        ],
        "tts_model": yavuz.get("tts_model", "eleven_v4"),
        "voice_id": SEYFULLAH_KARTAL,
        "voice_settings": yavuz["voice_settings"],
        "kesme_birlestir": True,   # "Tevrat'taki" → "Tevrattaki" (yalnızca seslendirme; 9 Aralık kararı)
        "pronunciations": {"Schmidt": "Şmit", "Hauptmann": "Hauptman", "Stonehenge'den": "Stonhençten", "Stonehenge": "Stonhenç",
                           "UNESCO": "Yunesko"},
        "ilk_yorum": ("Sizce Göbeklitepe bir tapınak mıydı, yoksa bir köy mü? Akbaba Taşı sizce ne anlatıyor? "
                      "Yorumlarda konuşalım.\n\n🔔 Serinin sıradaki bölümü için kanala abone olun."),
        "kurgu": {"gecis": "dissolve", "ton_esitle": 0.5, "bolum_sonu": 3.5, "bolum_karartma": 2.0},
        "music_sources": {k: v for k, v in yavuz["music_sources"].items() if k != "isik"},  # "isik" telif talebi aldı
        "images": dict(IMAGES),
        "thumbnails": THUMBS if IMAGES else [],
        "stock": dict(STOCK),
        "films": {},
        "maps": dict(MAPS),
        "chapters": parse(md),
    }
    stretch_maps(data)
    (ROOT / "senaryo.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(len(c["paragraphs"]) for c in data["chapters"])
    chars = sum(len(re.sub(r"\[[^\]]*\]", "", p["text"])) for c in data["chapters"] for p in c["paragraphs"])
    print(f"{len(data['chapters'])} bölüm, {n} paragraf, {chars} karakter")


if __name__ == "__main__":
    main()
