"""MSP ToT 1 registration form: cluster/sector question (owner decision, 3 Dec 2026).

Locks: the question is on the registration form, one answer, required (the form refuses to send without it,
and "Other" needs a short text); the nine options are complete and in order; the answer is written to the
registration record with the codes the Firestore rules accept and the registration desk counts.
Run: python3 tot1/test_survey_cluster.py"""
import json, pathlib, re, subprocess, unittest

PAGE = (pathlib.Path(__file__).resolve().parent / "survey.html").read_text(encoding="utf-8")
CLUSTERS = [["health", "Health"], ["protection", "Protection"], ["cp", "Child Protection"],
            ["gbv", "Gender-Based Violence"], ["shelter", "Shelter / CCCM"], ["wash", "WASH"],
            ["education", "Education"], ["fsn", "Food Security / Nutrition"], ["other", "Other (please specify)"]]
QUESTION = "Which cluster/sector best describes your work?"


class ClusterQuestion(unittest.TestCase):
    def test_options_complete_and_in_order(self):
        m = re.search(r"var CLUSTERS=(\[\[.*?\]\]);", PAGE)
        self.assertIsNotNone(m)
        self.assertEqual(json.loads(m.group(1)), CLUSTERS)

    def test_question_on_registration_form_single_choice_required(self):
        self.assertIn(QUESTION + ' <span class="req">*</span>', PAGE)
        self.assertIn("'</div>'+clusterQ()+'<p style=\"margin-top:14px\"><button class=\"btn\" type=\"submit\" id=\"go\">Register</button>", PAGE)
        self.assertIn('type="radio" name="cluster"', PAGE)
        self.assertIn('aria-required="true"', PAGE)
        self.assertIn("Mark only one answer.", PAGE)
        # submit is refused without an answer, and "Other" needs a short text
        self.assertIn("var clMiss=!v.cluster, otMiss=v.cluster===\"other\"&&v.clusterOther.length<2;", PAGE)
        self.assertIn("if(idMiss||miss.length||clMiss||otMiss)", PAGE)

    def test_answer_written_to_registration_record(self):
        self.assertIn("if(r.cluster)p.cluster=S(r.cluster); if(r.cluster===\"other\"&&r.clusterOther)p.clusterOther=S(r.clusterOther);", PAGE)
        self.assertIn("cluster:v.cluster,clusterOther:v.clusterOther};", PAGE)
        self.assertIn('maxlength="60"', PAGE)

    def test_rendered_markup(self):
        js = re.search(r"<script>([\s\S]*?)</script>", PAGE).group(1)
        fns = "\n".join(re.findall(r"^var CLUSTERS=.*$", js, re.M)) + "\n" + \
            re.search(r"function esc\(s\)\{.*?\}\n", js, re.S).group(0) + \
            re.search(r"function clusterQ\(\)\{[\s\S]*?\n\}\n", js).group(0)
        html = subprocess.check_output(["node", "-e", fns + "process.stdout.write(clusterQ());"], text=True)
        self.assertEqual(re.findall(r'name="cluster" value="([a-z]+)"', html), [c[0] for c in CLUSTERS])
        self.assertEqual(html.count('type="radio"'), 9)
        self.assertIn('name="clusterOther"', html)


if __name__ == "__main__":
    unittest.main()
