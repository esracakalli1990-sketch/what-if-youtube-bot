"""Babil — görseller (Commons müze eserleri) ve hazır videolar (Pexels).
IMAGES, inceleme sonrası (commons_adaylar.json) doldurulacak.
Not: mum_isigi ve kurak_toprak kullanılmaz (kullanıcı kararı, AJAN_DERSLERI §9)."""
import json
from pathlib import Path

_HITIT = json.loads((Path(__file__).resolve().parents[2] / "01-hititler" / "senaryo.json").read_text(encoding="utf-8"))

IMAGES = {}

STOCK = {
    "yildizli_gece": _HITIT["stock"]["yildizli_gece"],
    "nehir_kamis": {"q": "river reeds marsh sunrise", "id": 6444542},
    "col_ruzgar": {"q": "desert wind sand dunes sunset", "id": 16442972},
    "nehir_gunbatimi": {"q": "wide river sunset calm water", "id": 15393010},
    "harabe_gunbatimi": {"q": "ancient mud brick ruins desert", "id": 30546581},
    "hurma_nehir": {"q": "date palm trees river", "id": 14158721},
    "kerpic_harabe": {"q": "ancient ruins aerial desert", "id": 30546580},
    "yildiz_donus": {"q": "star trails night sky timelapse", "id": 29628756},
}

THUMBS = []
