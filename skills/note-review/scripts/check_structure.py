"""Validate independently annotated mapping records, not prose semantics."""
import json,sys
from pathlib import Path

def check(case):
    errors=[]
    expected=case['expected']; actual=case['actual']; ids=[x['id'] for x in expected]
    seen=[x['id'] for x in actual]
    if len(set(ids))!=len(ids): errors.append('duplicate expected IDs')
    if len(set(seen))!=len(seen): errors.append('duplicate actual IDs')
    if seen!=ids: errors.append('function order/coverage mismatch')
    if case['expected_products']!=case['actual_products']: errors.append('product count mismatch')
    if case.get('expected_form')!=case.get('actual_form'): errors.append('form mismatch')
    for x in actual:
        if x.get('status')!='covered': errors.append(f"{x['id']}: {x.get('status','missing status')}")
        if not x.get('draft_excerpt','').strip(): errors.append(f"{x['id']}: empty draft excerpt")
    for a,b in zip(actual,actual[1:]):
        if a.get('position',-1)>b.get('position',-1): errors.append('reordered positions')
    if case.get('extras'): errors.append('extra functions: '+', '.join(case['extras']))
    if case.get('expected_focus') is not None and case['expected_focus']!=case.get('actual_focus'): errors.append('focus mismatch')
    return errors
if __name__=='__main__':
    c=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')); e=check(c)
    print('PASS (mapping consistency only)' if not e else 'FAIL: '+'; '.join(e)); sys.exit(bool(e))
