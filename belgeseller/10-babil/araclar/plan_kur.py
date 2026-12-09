"""Babil belgeseli: senaryo.md → senaryo.json.

Görsel kavramı (kullanıcı kararı): Mısır/Hitit gibi gerçek müze eserleri (Commons), gerçek mekân
videoları (Pexels/Commons) ve hareketli haritalar. Yapay zekâ klibi yok.
Çekimler `cekimler.py`'de (anahtar "bölüm.paragraf"), görseller `gorseller.py`'de, haritalar `haritalar.py`'de.

    python belgeseller/10-babil/araclar/plan_kur.py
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
MUZIK = ["gizem", "derin", "tapinak", "karanlik", "agir", "tapinak", "gizem", "gizem", "derin", "huzun", "agir", "huzun", "derin", "huzun"]


def tr_title(text: str) -> str:
    def word(w):
        if re.fullmatch(r"[IVX]+\.", w):   # Roma rakamı (II.) olduğu gibi kalır
            return w
        low = w.replace("I", "ı").replace("İ", "i").lower()
        first = {"i": "İ", "ı": "I"}.get(low[0], low[0].upper())
        return first + low[1:] if low not in ("ve",) else low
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
        "slug": "10-babil",
        "title": "Babil'in Tam Hikâyesi | Hammurabi'den Nebukadnezar'a, Babil Kulesi'nin Gerçeği",
        "description": (
            "Fırat kıyısında adı bile bilinmeyen küçük bir kasaba, dünyanın en ünlü şehrine dönüştü. "
            "Adı kibirle, kargaşayla ve çöküşle anıldı; ama toprağın altından çıkan gerçek Babil bambaşka bir hikâye anlatıyor.\n\n"
            "Bu belgeselde Hammurabi'nin 'göze göz' yasasının gerçekte ne dediğinden Hititlerin Babil seferine, "
            "Nebukadnezar'ın İştar Kapısı'ndan bugün İstanbul Arkeoloji Müzeleri'nde duran sırlı tuğla aslanlara, "
            "Babil Kulesi'nin gerçeği Etemenanki'den Asma Bahçeler tartışmasına, altı yüz yıl tutulan gökyüzü günlüklerinden "
            "Pers kralı Kiros'un Babil'e girişine ve Büyük İskender'in Babil'deki son günlerine kadar Babil'in tam hikâyesini "
            "gerçek müze eserleri eşliğinde anlatıyoruz. Tartışmalı bilgiler anlatımda öyle belirtilmiştir.\n\n"
            "Serinin önceki bölümleri: Asurlular → https://youtu.be/CdabItj9b1Q · "
            "Sümerler → https://youtu.be/VvycZragKNw · Antik Mısır → https://youtu.be/Ns-ozDX_Y6g · "
            "Hititler → https://youtu.be/ibuMFDr7rmI"),
        "tags": ["babil", "babil tarihi", "babil kulesi", "hammurabi", "hammurabi kanunları", "nebukadnezar",
                 "babil asma bahçeleri", "iştar kapısı", "mezopotamya", "babilliler", "etemenanki", "antik tarih",
                 "tarih belgeseli", "belgesel", "türkçe belgesel"],
        "hashtags": ["#Babil", "#Mezopotamya", "#AntikTarih", "#Belgesel", "#Tarih"],
        "ai_disclosure": "",
        "sources": [
            "Paul-Alain Beaulieu, A History of Babylon, 2200 BC - AD 75 (2018)",
            "Marc Van De Mieroop, A History of the Ancient Near East",
            "Dominique Charpin, Hammurabi of Babylon (2012)",
            "Martha Roth, Law Collections from Mesopotamia and Asia Minor (1997)",
            "Irving Finkel & Michael Seymour (ed.), Babylon: Myth and Reality (British Museum, 2008)",
            "Stephanie Dalley, The Mystery of the Hanging Garden of Babylon (2013)",
            "A. Sachs & H. Hunger, Astronomical Diaries and Related Texts from Babylonia",
        ],
        "tts_model": yavuz.get("tts_model", "eleven_v4"),
        "voice_id": SEYFULLAH_KARTAL,
        "voice_settings": yavuz["voice_settings"],
        "pronunciations": {"Koldewey": "Koldevay", "Koldewey'in": "Koldevay'ın", "Babylon": "Babilon",
                           "Plimpton": "Plimptın", "UNESCO": "Yunesko"},
        "ilk_yorum": ("Sizce Babil Kulesi anlatısı gerçek Etemenanki'den mi doğdu? Asma Bahçeler gerçekten var mıydı? "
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
