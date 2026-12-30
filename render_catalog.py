"""Generate bilingual tables using local source records only."""
import argparse
from workbench import ROOT, load, evidence

def render(lang):
    ja=lang=='ja'
    data=load()
    lines=['# 18件の固定ソース' if ja else '# Eighteen pinned sources', '', data['reviewed_utc'], '',
           'Grok経路は上流記載のみ、未実行。空欄は確認資料に明示なし。' if ja else 'Routes are documentary evidence only, not runtime tests. A dash indicates no explicit route in reviewed sources.', '',
           '| Source | Purpose | License metadata | Grok route | Access & review |','|---|---|---|---|---|']
    cell=lambda x:x.replace('|','\\|').replace('\n',' ')
    for r in data['items']:
        route=', '.join(r['grok_routes']) or '—'
        line=[f"[{r['repo']}]({evidence(r)})",r['summary_'+lang],r['license']+' ('+r['license_evidence']+')',f"[{route}]({evidence(r,'host_evidence_path')})",r['requirements_'+lang]+' '+r['risk_'+lang]]
        lines.append('| '+' | '.join(cell(x) for x in line)+' |')
    return '\n'.join(lines)+'\n'

def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true'); args=p.parse_args()
    for lang in ['en','ja']:
        f=ROOT/'docs'/f'CATALOG.{lang}.md'; expected=render(lang)
        if args.check:
            if f.read_text(encoding='utf-8')!=expected:
                print('Catalog drift:',f.name);return 1
        else:f.write_text(expected,encoding='utf-8')
    print('Catalog tables current');return 0

if __name__=='__main__':raise SystemExit(main())
