

def test_plan_comment_falls_back_to_senaryo(tmp_path):
    import json as _json
    from scripts import channel_setup as cs
    (tmp_path / "cekim_plani.json").write_text(_json.dumps({"maps": {}}), encoding="utf-8")
    (tmp_path / "senaryo.json").write_text(_json.dumps({"ilk_yorum": "Yavuz sorusu"}), encoding="utf-8")
    assert cs._plan_comment(tmp_path) == "Yavuz sorusu"
    assert cs._plan_comment(tmp_path / "yok") is None


def test_remove_old_versions_only_unpublished():
    from scripts import channel_setup as cs

    class Req:
        def __init__(self, val=None, log=None, item=None):
            self.val, self.log, self.item = val, log, item

        def execute(self):
            if self.log is not None:
                self.log.append(self.item)
            return self.val

    class Items:
        def __init__(self):
            self.deleted = []

        def list(self, **kw):
            return Req({"items": [
                {"id": "pi1", "contentDetails": {"videoId": "eski_gizli"}},
                {"id": "pi2", "contentDetails": {"videoId": "yeni"}},
                {"id": "pi3", "contentDetails": {"videoId": "eski_acik"}},
            ]})

        def delete(self, id):
            return Req(log=self.deleted, item=id)

    class YT:
        def __init__(self):
            self.items = Items()

        def playlistItems(self):
            return self.items

    yt = YT()
    older = [{"id": "eski_gizli", "status": {"privacyStatus": "private"}},
             {"id": "eski_acik", "status": {"privacyStatus": "public"}}]
    assert cs.remove_old_versions(yt, "PL", older) == ["eski_gizli"]
    assert yt.items.deleted == ["pi1"]
    assert cs.remove_old_versions(yt, "PL", []) == []
