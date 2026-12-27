import unittest

from voice_cues import plan


def event(model, **beat):
    return plan(dict(model=model, beats=[beat]))["events"][0]


class VoiceCues(unittest.TestCase):
    def test_requested_cues(self):
        cues = ("angry|sad|embarrassed|emphasis|whispering|soft|breathy|excited|laughing|"
                "chuckling|moaning|clear throat|sobbing|crying loudly|sighing|panting|"
                "groaning|crowd laughing|background laughter|audience laughing|pause|long pause").split("|")
        for model in ("fish-s2", "fish-s3", "fish-drama3", "eleven-v3", "eleven-v4", "plain"):
            for i, cue in enumerate(cues):
                beat = dict(cue=cue)
                if i < 17:
                    beat["text"] = "Wait."
                result = plan(dict(model=model, beats=[beat]))
                self.assertEqual(result["dialogue"], beat.get("text", ""))
                if 17 <= i < 20:
                    self.assertEqual(result["events"][0]["track"], "ambience")

    def test_timing(self):
        for model in ("fish-s2", "eleven-v3", "plain"):
            row = event(model, cue="pause", duration_ms=700)
            self.assertEqual((row["track"], row["duration_ms"]), ("timeline", 700))
        self.assertEqual(event("fish-s2", cue="long pause")["synthesis"], "[long-break]")

    def test_emphasis(self):
        result = plan(dict(model="fish-s3", beats=[dict(text="Use the "),
                      dict(text="east", cue="emphasis"), dict(text=" gate.")]))
        self.assertEqual(result["dialogue"], "Use the east gate.")
        self.assertEqual(result["events"][1]["synthesis"], "<emphasis>east</emphasis>")

    def test_model_fallback(self):
        self.assertEqual(event("eleven-v4", cue="whispering", text="Hi")["synthesis"], "[whispers] Hi")
        self.assertEqual(event("plain", cue="sad", text="Hi")["synthesis"], "Hi")
        self.assertEqual(event("eleven-v3", cue="groaning")["track"], "effort")
        self.assertNotIn("synthesis", event("fish-s2", text="Press [F]"))

    def test_invalid(self):
        for beat in (dict(cue="crowd laughing", text="Hi"), dict(cue="pause", duration_ms=-1),
                     dict(cue="angry"), dict(cue="unrecognized"), dict(text="A", duration_ms=1)):
            with self.assertRaises(ValueError):
                event("plain", **beat)
