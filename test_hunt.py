"""One treasure hunt for every MSP session (12 Dec 2026): scoring, set, sessions, scoreboard."""
import json, pathlib, re, subprocess, unittest
HERE = pathlib.Path(__file__).resolve().parent
IDX = (HERE / "index.html").read_text(encoding="utf-8")
SB = (HERE / "scoreboard.html").read_text(encoding="utf-8")

def block(src, a, b):
    return src[src.index("// " + a + " START"):src.index("// " + a + " END")]

def node(code):
    return json.loads(subprocess.check_output(["node", "-e", code], text=True, cwd=HERE))

LOAD = "global.window={};require('./sets/msp-core.js');require('./events.js');const S=window.HUNT_SET;"

class Scoring(unittest.TestCase):
    def test_best_answers_give_full_points(self):
        code = LOAD + block(IDX, "SCORING", "SCORING") + """
        const out=S.Q.map(q=>{const best=Object.keys(q.w).map(Number).filter(k=>q.w[k]===Math.max(...Object.values(q.w)));
          return [mark(q, q.type==='one'?[best[0]]:Object.keys(q.w).map(Number)), q.pts];});
        process.stdout.write(JSON.stringify(out));"""
        for got, pts in node(code):
            self.assertEqual(got, pts)

    def test_wrong_choice_costs_a_point_never_below_zero(self):
        code = LOAD + block(IDX, "SCORING", "SCORING") + """
        const q=S.Q.find(x=>x.type==='many');const right=Object.keys(q.w).map(Number);
        const wrong=q.o.map((_,k)=>k).filter(k=>!(k in q.w));
        process.stdout.write(JSON.stringify([mark(q,[right[0],wrong[0]]),mark(q,wrong),mark(q,[])]));"""
        self.assertEqual(node(code), [0, 0, 0])

    def test_total_is_the_4_november_total(self):
        self.assertEqual(node(LOAD + "process.stdout.write(JSON.stringify(S.Q.filter(x=>!x.bonus).reduce((a,x)=>a+x.pts,0)))"), 13)

class Sessions(unittest.TestCase):
    def test_every_session_names_a_known_set(self):
        self.assertTrue(node(LOAD + "process.stdout.write(JSON.stringify(Object.values(window.HUNT_EVENTS).every(e=>e.set===S.id)))"))

    def test_scores_go_to_msp_nepal_only(self):
        for s in (IDX, SB):
            self.assertIn("window.HUNT_PROJECT", s)
            self.assertNotIn("script.google.com", s)
            self.assertNotIn("mhpss-nepal-hub", s)
        self.assertIn("window.HUNT_PROJECT = 'msp-nepal';", (HERE / "events.js").read_text(encoding="utf-8"))

    def test_practice_and_closed_sessions_send_nothing(self):
        self.assertIn("const LIVE=!!(EV&&!EV.closed);", IDX)
        self.assertIn("if(!LIVE||!st)return;", IDX)

    def test_no_gold(self):
        for s in (IDX, SB):
            self.assertNotIn("E2A93B", s.upper())

class Scoreboard(unittest.TestCase):
    def test_latest_submission_per_group_counts(self):
        code = block(SB, "LATEST", "LATEST") + """
        const rows=[{gid:'a',group:'A',score:5,bonus:0,secs:900,at:'2026-12-20T04:00:00Z'},
                    {gid:'a',group:'A',score:9,bonus:0,secs:950,at:'2026-12-20T04:05:00Z'},
                    {gid:'b',group:'Test B',score:13,bonus:1,secs:600,at:'2026-12-20T04:02:00Z'},
                    {gid:'c',group:'C',score:9,bonus:1,secs:1200,at:'2026-12-20T04:03:00Z'}];
        process.stdout.write(JSON.stringify([latest(rows,true).map(r=>r.gid+r.score),latest(rows,false).length]));"""
        self.assertEqual(node(code), [["c9", "a9"], 3])

if __name__ == "__main__":
    unittest.main()
