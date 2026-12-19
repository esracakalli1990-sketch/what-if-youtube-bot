"""Tutankamon belgeseli: senaryo.md → senaryo.json.

Görsel kavramı (kullanıcı kararı): Mısır/Hitit gibi gerçek müze eserleri (Commons), gerçek mekân
videoları (Pexels/Commons), hareketli haritalar ve 4 kilit anda yapay zekâ klibi (temsili; gerçek kişi yüzü yok).
Çekimler `cekimler.py`'de (anahtar "bölüm.paragraf"), görseller `gorseller.py`'de, haritalar `haritalar.py`'de.

    python belgeseller/12-tutankamon/araclar/plan_kur.py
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
MUZIK = ["gizem", "tapinak", "derin", "huzun", "karanlik", "agir", "karanlik", "huzun", "gizem", "derin", "tapinak", "karanlik", "gizem", "huzun"]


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
        "slug": "12-tutankamon",
        "title": "Tutankamon'un Tam Hikâyesi | Çocuk Firavun, Kayıp Mezar ve Lanetin Gerçeği",
        "description": (
            "Dokuz yaşında tahta çıktı, on dokuz yaşında öldü. Ölümünden sonra adı kral listelerinden silindi. "
            "Üç bin yıl sonra mezarı açıldığında ise bütün firavunların en ünlüsü oldu.\n\n"
            "Bu belgeselde güneş tanrısı Aton'un şehri Amarna'dan çocuk kralın tahta çıkışına, mumya incelemelerinin "
            "ölüm nedeni hakkında söylediklerinden dul kraliçenin Hitit kralı Şuppiluliuma'ya yazdığı mektuba, "
            "aceleyle kapanan KV62 mezarından Howard Carter ve Lord Carnarvon'un 1922'deki keşfine, altın maskeden "
            "göktaşı demirinden yapılmış hançere kadar Tutankamon'un tam hikâyesini gerçek görüntüler eşliğinde anlatıyoruz. "
            "\"Firavunun laneti\" efsanesini de bulgularla karşılaştırıyoruz. Tartışmalı bilgiler anlatımda öyle belirtilmiştir.\n\n"
            "Antik Mısır'ın tam hikâyesi → https://youtu.be/Ns-ozDX_Y6g · Hititler → https://youtu.be/ibuMFDr7rmI · "
            "Göbeklitepe → https://youtu.be/kKpQtDASBU0 · Babil → https://youtu.be/BqdNbrDEiSg"),
        "tags": ["tutankamon", "tutankamon belgesel", "tutankamon mezarı", "firavunun laneti", "altın maske",
                 "howard carter", "antik mısır", "mısır tarihi", "firavun", "krallar vadisi", "akhenaton",
                 "antik tarih", "tarih belgeseli", "belgesel", "türkçe belgesel"],
        "hashtags": ["#Tutankamon", "#AntikMısır", "#Firavun", "#Belgesel", "#Tarih"],
        "ai_disclosure": ("Bazı sahnelerde yapay zekâ ile üretilmiş temsili canlandırmalar kullanılmıştır; "
                          "bu sahneler videoda \"Temsili canlandırma\" olarak işaretlidir."),
        "sources": [
            "Howard Carter & A. C. Mace, The Tomb of Tut.ankh.Amen (1923–1933); Griffith Institute arşivi",
            "Nicholas Reeves, The Complete Tutankhamun (1990, 2022)",
            "Hawass ve ark., Ancestry and Pathology in King Tutankhamun's Family, JAMA (2010)",
            "Mark R. Nelson, The mummy's curse: historical cohort study, BMJ (2002)",
            "Comelli ve ark., The meteoritic origin of Tutankhamun's iron dagger blade (2016)",
            "Matsui ve ark., The manufacture and origin of the Tutankhamen meteoritic iron dagger (2022)",
            "Güterbock, The Deeds of Suppiluliuma as Told by His Son, Mursili II, JCS (1956)",
            "William L. Moran, The Amarna Letters (1992)",
        ],
        "tts_model": yavuz.get("tts_model", "eleven_v4"),
        "voice_id": SEYFULLAH_KARTAL,
        "voice_settings": yavuz["voice_settings"],
        "kesme_birlestir": True,   # "Tevrat'taki" → "Tevrattaki" (yalnızca seslendirme; 9 Aralık kararı)
        "pronunciations": {"Carnarvon": "Karnarvın", "Carter": "Kartır", "Howard": "Havırd", "KV": "Ka-Ve"},
        "ilk_yorum": ("Sizce Tutankamon nasıl öldü: bir kaza mı, hastalık mı, yoksa başka bir şey mi? "
                      "Hititlere mektubu yazan kraliçe sizce kimdi? Yorumlarda konuşalım.\n\n"
                      "🔔 Antik Mısır'ın tam hikâyesi kanalımızda; serinin sıradaki bölümü için abone olun."),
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
