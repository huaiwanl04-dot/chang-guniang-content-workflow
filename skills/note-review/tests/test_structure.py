import sys, unittest, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from check_structure import check

def case(form='list', n=3):
    ids=['title','need','list','focus','primary1','primary2','supplement','close','tags']
    return {'expected':[{'id':x} for x in ids], 'actual':[{'id':x,'status':'covered','position':i,'draft_excerpt':'独立审稿标注示例'} for i,x in enumerate(ids)],'expected_products':n,'actual_products':n,'expected_form':form,'actual_form':form,'expected_focus':['A','B'],'actual_focus':['A','B']}
class Regression(unittest.TestCase):
    def test_correct_mapping_control(self): self.assertEqual(check(case()),[])
    def test_r003_missing_focus(self):
        c=case(); c['actual']=[x for x in c['actual'] if x['id']!='focus']; self.assertTrue(check(c))
    def test_r003_guide_instead_of_product_list(self):
        c=case(); c['actual_form']='guide'; c['extras']=['维度科普']; self.assertTrue(check(c))
    def test_f21_single_wrong_product_count(self):
        c=case('single',1); c['actual_products']=2; self.assertTrue(check(c))
    def test_main_product_demoted(self):
        c=case(); c['actual_focus']=['B','C']; self.assertTrue(check(c))
    def test_f22_redundant_extra_paragraph(self):
        c=case(); c['extras']=['额外总结']; self.assertTrue(check(c))
    def test_unmatched_evidence_gap_not_pass(self):
        c=case(); c['actual'][4]['status']='gap'; self.assertTrue(check(c))
    def test_wrong_order(self):
        c=case(); c['actual'][4],c['actual'][5]=c['actual'][5],c['actual'][4]; self.assertTrue(check(c))
    def test_historical_r003_08_rejected(self):
        c=json.loads((Path(__file__).parent/'fixtures/r003-08-before.json').read_text(encoding='utf-8'))
        e=check(c)
        self.assertIn('function order/coverage mismatch',e)
        self.assertIn('form mismatch',e)
    def test_no_excerpt(self):
        c=case(); c['actual'][3]['draft_excerpt']=''; self.assertTrue(check(c))
if __name__=='__main__': unittest.main()
