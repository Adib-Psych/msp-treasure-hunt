"""MSP ToT 1 registration form: name-spelling notice for the certificate (owner request, 8 Dec 2026).

Locks: a highlighted notice above the registration fields asks participants to check the spelling of their
name because it is printed on the certificate as typed; a live line under the name field shows the name as it
will appear; the welcome screen repeats the name and points to the registration desk for corrections.
Run: python3 tot1/test_survey_certname.py"""
import pathlib, unittest

PAGE = (pathlib.Path(__file__).resolve().parent / "survey.html").read_text(encoding="utf-8")


class CertificateName(unittest.TestCase):
    def test_notice_above_fields(self):
        i = PAGE.index('<p class="certnote" id="certnote"><b>Please check the spelling of your name.</b>')
        self.assertLess(i, PAGE.index('<b>Full name <span class="req">*</span></b>'))
        self.assertIn("It will be printed on your certificate exactly as you type it here", PAGE)

    def test_live_preview_under_name(self):
        self.assertIn('<span class="certprev" id="certprev" hidden>On your certificate: <b id="certname"></b></span>', PAGE)
        self.assertIn('$("certname").textContent=t;', PAGE)  # textContent: typed text is never parsed as HTML

    def test_welcome_screen_repeats_name(self):
        self.assertIn("Name on your certificate: <b>'+esc(v.name)+'</b>", PAGE)
        self.assertIn("please tell the registration desk today", PAGE)

    def test_style_has_no_yellow(self):
        css = PAGE[PAGE.index(".certnote{"):PAGE.index(".certnote{") + 300]
        self.assertNotIn("--yellow", css)


if __name__ == "__main__":
    unittest.main(verbosity=2)
