"""Göktürkler belgeseli: senaryo.md → senaryo.json.

Görsel kavramı: Orhun yazıtları, Kül Tigin büstü gibi gerçek eserler (Commons), gerçek mekân
videoları (Pexels/Commons), hareketli haritalar ve birkaç kilit anda yapay zekâ klibi (temsili; gerçek kişi yüzü yok).
Çekimler `cekimler.py`'de (anahtar "bölüm.paragraf"), görseller `gorseller.py`'de, haritalar `haritalar.py`'de.

    python belgeseller/13-gokturkler/araclar/plan_kur.py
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
MUZIK = ["gizem", "derin", "agir", "tapinak", "gizem", "karanlik", "agir", "derin", "tapinak", "huzun", "gizem", "derin", "huzun"]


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
        "slug": "13-gokturkler",
        "title": "Göktürklerin Tam Hikâyesi | Türk Adının Taşa Yazıldığı İmparatorluk",
        "description": (
            "Altay dağlarında demircilikle tanınan küçük bir boy, birkaç on yıl içinde Kore yakınlarından "
            "Karadeniz'in kuzeyine uzanan bir imparatorluk kurdu. Ve kendi hikâyesini, kendi dilinde taşa yazdı.\n\n"
            "Bu belgeselde Bumin Kağan'a söylenen \"demirci kölem\" hakaretinden İl Kağan unvanına, İstemi'nin İpek Yolu "
            "için Bizans'a gönderdiği elçilerden elli yıllık Tang esaretine, İlteriş Kağan'ın on yedi kişiyle başlattığı "
            "isyandan Bilge Kağan, Kül Tigin ve Tonyukuk'a, Orhun Yazıtları'nın Vilhelm Thomsen tarafından çözülmesinden "
            "Bilge Kağan hazinesine kadar Göktürklerin tam hikâyesini gerçek görüntüler eşliğinde anlatıyoruz. "
            "Tartışmalı bilgiler anlatımda öyle belirtilmiştir.\n\n"
            "Hititler → https://youtu.be/ibuMFDr7rmI · Antik Mısır → https://youtu.be/Ns-ozDX_Y6g · "
            "Tutankamon → https://youtu.be/h8gGwvz7FV4 · Göbeklitepe → https://youtu.be/kKpQtDASBU0"),
        "tags": ["göktürkler", "göktürk", "göktürkler belgesel", "göktürk tarihi", "orhun yazıtları", "bilge kağan",
                 "kül tigin", "tonyukuk", "bumin kağan", "türk tarihi", "eski türkler", "ötüken",
                 "tarih belgeseli", "belgesel", "türkçe belgesel"],
        "hashtags": ["#Göktürkler", "#OrhunYazıtları", "#TürkTarihi", "#Belgesel", "#Tarih"],
        "ai_disclosure": ("Bazı sahnelerde yapay zekâ ile üretilmiş temsili canlandırmalar kullanılmıştır; "
                          "bu sahneler videoda \"Temsili canlandırma\" olarak işaretlidir."),
        "sources": [
            "Talat Tekin, Orhon Yazıtları (TDK, 1988)",
            "Vilhelm Thomsen, Inscriptions de l'Orkhon déchiffrées (1896)",
            "Peter B. Golden, An Introduction to the History of the Turkic Peoples (1992)",
            "Ahmet Taşağıl, Gök-Türkler I–III (TTK, 1995–2004)",
            "Denis Sinor (ed.), The Cambridge History of Early Inner Asia (1990)",
            "R. C. Blockley, The History of Menander the Guardsman (1985)",
            "Liu Mau-tsai, Die chinesischen Nachrichten zur Geschichte der Ost-Türken (1958)",
            "TİKA, Bilge Kağan Anıt Alanı Kazı Raporu (2001–2003)",
        ],
        "tts_model": yavuz.get("tts_model", "eleven_v4"),
        "voice_id": SEYFULLAH_KARTAL,
        "voice_settings": yavuz["voice_settings"],
        "kesme_birlestir": True,   # "Tevrat'taki" → "Tevrattaki" (yalnızca seslendirme; 9 Aralık kararı)
        "pronunciations": {"Juan-juan": "Cuan-cuan", "Anagui": "Anagu-i", "Tujue": "Tu-cüe", "Wei": "Vey", "Maniakh": "Maniyah", "Zemarkhos": "Zemarhos", "Thomsen": "Tomsen", "Wilhelm": "Vilhelm", "Radloff": "Radlof", "UNESCO": "Unesko"},
        "ilk_yorum": ("Bilge Kağan'ın yazıtlarındaki sözlerden hangisi sizi en çok etkiledi? "
                      "Göktürklerden sonra hangi Türk devletinin hikâyesini görmek istersiniz? Yorumlarda konuşalım.\n\n"
                      "🔔 Hititlerin ve Antik Mısır'ın tam hikâyesi kanalımızda; serinin sıradaki bölümü için abone olun."),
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
