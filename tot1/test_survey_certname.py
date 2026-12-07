"""MSP ToT 1 registration form: certificate name (owner requests, 8 Dec 2026).

Locks: participants choose their organisation (alphabetical list) and their name from the participant list;
a listed name must be confirmed ("This is correct") or revised ("I would like to revise it" opens a text box,
pre-filled, for a full name with title); "My organisation is not listed" and "My name is not on the list"
open free text. The value saved as the registration name is the name to print. The record keeps the same
fields (name, affiliation), so the Firestore rules are unchanged.
Run: python3 tot1/test_survey_certname.py"""
import json, pathlib, re, unittest

PAGE = (pathlib.Path(__file__).resolve().parent / "survey.html").read_text(encoding="utf-8")


class CertificateName(unittest.TestCase):
    def roster(self):
        return json.loads(re.search(r"/\*ROSTER\*/var ROSTER=(.*?);/\*END ROSTER\*/", PAGE, re.S).group(1))

    def test_notice_above_fields(self):
        self.assertLess(PAGE.index('<p class="certnote" id="certnote"><b>Please check how your name will appear on your certificate.</b>'),
                        PAGE.index('<select id="orgSel">'))

    def test_roster_alphabetical(self):
        r = self.roster()
        self.assertTrue(r, "participant list is empty")
        orgs = [o for o, _ in r]
        self.assertEqual(orgs, sorted(orgs, key=str.lower))
        strip = lambda n: re.sub(r"^(dr|prof|mr|ms|mrs)\.?\s+", "", n, flags=re.I).lower()
        for o, names in r:
            self.assertEqual(names, sorted(names, key=strip), o)

    def test_confirm_or_revise(self):
        self.assertIn('<input type="radio" name="cfm" value="ok"><span>This is correct</span>', PAGE)
        self.assertIn('<input type="radio" name="cfm" value="rev"><span>I would like to revise it</span>', PAGE)
        self.assertIn('if(rev){if(!nr.value)nr.value=cn.textContent;nr.focus();}', PAGE)
        self.assertIn('if(!c){cf.classList.add("missq");bad=bad||cf;}', PAGE)   # a listed name must be confirmed or revised

    def test_not_listed_paths(self):
        self.assertIn('<option value="__other">My organisation is not listed</option>', PAGE)
        self.assertIn("<option value=\"__new\">My name is not on the list</option>", PAGE)

    def test_saved_fields_unchanged(self):
        self.assertIn('f["name"].value=nm;f["affiliation"].value=org;return bad;', PAGE)
        self.assertIn("var p={event:S(EVENT),code:S(r.code),name:S(r.name),affiliation:S(r.affiliation),clientId:S(r.cid)};", PAGE)
        self.assertIn("cn.textContent=", PAGE)  # names shown with textContent, never parsed as HTML

    def test_short_name_skips_titles(self):
        self.assertIn('replace(/^((dr|prof|mr|mrs|ms)\\.?\\s+)+/i,"")', PAGE)

    def test_welcome_screen_repeats_name(self):
        self.assertIn("Name on your certificate: <b>'+esc(v.name)+'</b>", PAGE)


if __name__ == "__main__":
    unittest.main(verbosity=2)
