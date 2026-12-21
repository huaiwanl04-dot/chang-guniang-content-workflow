import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from check_gates import GATES, check
def record():
    return {"mode":"simulation","label":"内部模拟练习｜人物及体验为模拟内容，非真实亲测","history_scope":"checked","gates":{g:{"status":"pass","evidence":"审稿实际位置示例"} for g in GATES}}
class Gates(unittest.TestCase):
    def test_pass(self): self.assertFalse(check(record()))
    def test_each_unresolved(self):
        for g in GATES:
            r=record(); r["gates"][g]["status"]="fail"; self.assertIn(g+": unresolved",check(r))
    def test_missing_evidence(self):
        r=record(); r["gates"]["facts"]["evidence"]=""; self.assertTrue(check(r))
    def test_missing_label(self):
        r=record(); r["label"]=""; self.assertTrue(check(r))
    def test_history_unknown(self):
        r=record(); r["history_scope"]=""; self.assertTrue(check(r))
    def test_missing_gate(self):
        r=record(); del r["gates"]["medical"]; self.assertTrue(check(r))
if __name__=="__main__": unittest.main()
