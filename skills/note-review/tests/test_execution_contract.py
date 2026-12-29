import json, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
def read(p): return (ROOT / p).read_text()
class Contract(unittest.TestCase):
    def test_version_consistency(self):
        v = read("VERSION").strip()
        for p in ["plugin.json", ".codex-plugin/plugin.json"]:
            self.assertEqual(v, json.loads(read(p))["version"])
        self.assertIn("v"+v, read("AGENTS.md"))
        self.assertIn("## "+v, read("CHANGELOG.md"))
    def test_all_core_dimensions(self):
        s=read("shared/rules/MEASUREMENT_DIMENSIONS.md")
        for d in ("1. 高度","2. 软硬","3. 回弹","4. 脖颈贴合与支撑","5. 面料","6. 其他维度（辅助）"):
            self.assertIn(d,s)
        self.assertIn("枕面宽度属于尺寸，是辅助卖点",s)
    def test_sop_mirrors(self):
        for mod in ("note-writing","note-review"):
            self.assertEqual(read("shared/rules/PROJECT_SOP.md"),read(f"skills/{mod}/references/RULES.md"))
    def test_entrypoints(self):
        for p in ["AGENTS.md","skills/note-writing/SKILL.md","skills/note-review/SKILL.md","skills/note-voice/SKILL.md"]:
            self.assertIn("EXECUTION_PROTOCOL.md",read(p))
            self.assertIn("MEASUREMENT_DIMENSIONS.md",read(p))
    def test_load_routing_contract(self):
        s=read("shared/rules/EXECUTION_PROTOCOL.md")
        for phrase in ["每次开始核对 GitHub","三个 SKILL.md","局部修改","只实际读取关联模块","已读文件清单","不把计划当完成","独立反向"]:
            self.assertIn(phrase,s)
    def test_regression_index(self):
        s=read("skills/note-review/tests/EXECUTION_REGRESSION.md")
        for i in range(1,21): self.assertIn(f"| E{i:02} |",s)
    def test_legacy_rules_not_active(self):
        for p in ["shared/rules/PROJECT_SOP.md","skills/note-writing/SKILL.md","skills/note-writing/references/DECISION_PLAYBOOK.md","skills/note-writing/references/WRITING_METHOD.md","skills/note-writing/references/AGENTS.md","skills/note-review/references/AGENTS.md"]:
            s=read(p)
            for stale in ["七维观察","七项是研究分类","高度、软硬、支撑、贴合、回弹、价格、品牌是固定研究维度","正式标准以Google Drive"]:
                self.assertNotIn(stale,s)
    def test_fidelity_entrypoints(self):
        for p in ["AGENTS.md","shared/rules/PROJECT_SOP.md","shared/rules/EXECUTION_PROTOCOL.md","skills/note-writing/SKILL.md","skills/note-review/SKILL.md","skills/note-voice/SKILL.md","skills/note-review/references/HARD_GATES.md"]:
            self.assertIn("FIDELITY_GATE.md",read(p))
    def test_three_cold_start_cases(self):
        s=read("skills/note-review/tests/CLEAN_START.md")
        for case in ("A｜","B｜","C｜"): self.assertIn(case,s)
if __name__=="__main__": unittest.main()
