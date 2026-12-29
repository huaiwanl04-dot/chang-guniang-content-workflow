"""Synthetic fixture: no user-provided original text or personal records."""
import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_fidelity import check

def span(text, part):
    s = text.index(part)
    return {"start": s, "end": s+len(part), "text": part}

def mapping():
    # Three distinct functional nodes: result -> older difficulty -> further result.
    old = ["盖子不漏水了。", "以前打开就洒。", "现在包里干干净净。"]
    new = ["今晚喝水没洒。", "旧杯口总漏。", "放包里也没湿。"]
    source, draft = " ".join(old), " ".join(new)
    return {"mode":"mapping", "source":source, "draft":draft,
            "expected":[{"id":i, "source":span(source,a), "function":f} for i,(a,f) in enumerate(zip(old,["即时结果","旧困扰","进一步结果"]))],
            "actual":[{"id":i,"draft":span(draft,b),"status":"covered","review":"合成标注"} for i,b in enumerate(new)]}

def editing():
    original = "杯盖一开就洒。换个新的用用。"
    target = span(original, "用用")
    return {"mode":"edit", "original":original,
            "revised":original.replace("用用","试试"),
            "scopes":[{"start":target["start"],"end":target["end"],"basis":"合成任务：只改这两个字"}],
            "edits":[{"before":target,"after":"试试","reason":"user_request","basis":"明确只要求修改此处"}]}

class Fidelity(unittest.TestCase):
    def test_ordered_three_nodes(self): self.assertEqual(check(mapping()), [])
    def test_deleted_first_result(self):
        r=mapping(); r["actual"].pop(0)
        self.assertTrue(check(r))
    def test_reordered_positions(self):
        r=mapping(); r["actual"][0]["draft"],r["actual"][1]["draft"]=r["actual"][1]["draft"],r["actual"][0]["draft"]
        self.assertIn("draft: reordered spans", check(r))
    def test_same_excerpt_multiple_functions(self):
        r=mapping(); r["actual"][1]["draft"]=copy.deepcopy(r["actual"][0]["draft"])
        self.assertIn("draft: overlapping spans", check(r))
    def test_fake_excerpt(self):
        r=mapping(); r["actual"][0]["draft"]["text"]="不在成稿的内容"
        self.assertTrue(any("excerpt differs" in e for e in check(r)))
    def test_unmapped_source(self):
        r=mapping(); r["expected"].pop(); r["actual"].pop()
        self.assertIn("source: uncovered tail", check(r))
    def test_unmapped_extra(self):
        r=mapping(); r["draft"]+="宣传附句。"
        self.assertIn("draft: uncovered tail", check(r))
    def test_no_review(self):
        r=mapping(); del r["actual"][0]["review"]
        self.assertTrue(any("missing independent review" in e for e in check(r)))
    def test_unresolved_node(self):
        r=mapping(); r["actual"][0]["status"]="missing"
        self.assertTrue(any("unresolved status" in e for e in check(r)))
    def test_exception_missing_basis(self):
        r=mapping(); r["actual"][0].update(status="exception",draft=None,reason="fact")
        self.assertTrue(any("exception missing reason/basis" in e for e in check(r)))
    def test_exception_explicit(self):
        r=mapping(); r["actual"][0].update(status="exception",reason="user_request",basis="合成明确授权替换")
        self.assertEqual(check(r),[])
    def test_recorded_local_edit(self): self.assertEqual(check(editing()),[])
    def test_unrecorded_change(self):
        r=editing(); r["revised"]=r["revised"].replace("杯盖","杯口")
        self.assertIn("actual revised text differs from recorded edits",check(r))
    def test_change_outside_scope(self):
        r=editing(); r["scopes"][0].update(start=0,end=1)
        self.assertTrue(any("outside authorised scope" in e for e in check(r)))
    def test_preference_not_reason(self):
        r=editing(); r["edits"][0]["reason"]="AI偏好"
        self.assertTrue(any("missing necessary reason/basis" in e for e in check(r)))
    def test_no_change_preserves_original(self):
        r=editing(); r["edits"]=[];r["revised"]=r["original"]
        self.assertEqual(check(r),[])
    def test_insertion(self):
        r=editing(); end=len(r["original"])
        r["scopes"]=[{"start":end,"end":end,"basis":"明确要求末尾增加"}]
        r["edits"]=[{"before":{"start":end,"end":end,"text":""},"after":"！","reason":"user_request","basis":"明确指定增加"}]
        r["revised"]=r["original"]+"！"
        self.assertEqual(check(r),[])
    def test_bad_record(self): self.assertTrue(check({"mode":"mapping"}))

if __name__=="__main__": unittest.main()
