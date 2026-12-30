import contextlib
import copy
import io
import json
import unittest
from unittest.mock import patch
import workbench
import render_catalog

class CatalogTests(unittest.TestCase):
    def setUp(self): self.data=workbench.load()
    def test_count(self): self.assertEqual(len(self.data['items']),18)
    def test_category_counts(self):
        self.assertEqual({c:sum(r['category']==c for r in self.data['items']) for c in workbench.CATEGORIES},{'research':4,'development':6,'operations':4,'creative':4})
    def test_documented_hosts(self):
        self.assertEqual({h:{r['id'] for r in self.data['items'] if h in r['grok_routes']} for h in workbench.HOSTS},{'bot':{'obsidian-skills','last30days'},'build':{'vercel-skills','last30days','firecrawl','railway-skills'},'chat-beta':{'hyperframes'}})
    def test_six_distinct(self):
        self.assertEqual(sum(bool(r['grok_routes']) for r in self.data['items']),6)
    def test_firecrawl_license(self):
        r=next(r for r in self.data['items'] if r['id']=='firecrawl')
        self.assertEqual(r['license'],'AGPL-3.0');self.assertIn('README',r['license_evidence'])
    def test_vercel_evidence(self):
        r=next(r for r in self.data['items'] if r['id']=='vercel-skills')
        self.assertTrue(workbench.evidence(r,'host_evidence_path').endswith('/docs/agents.md'))
    def test_reject_bad_url(self):
        self.data['items'][0]['url']='https://example.com'; self.reject()
    def test_reject_bad_sha(self):
        self.data['items'][0]['commit']='main';self.reject()
    def test_reject_duplicate_id(self):
        self.data['items'][1]['id']=self.data['items'][0]['id']; self.reject()
    def test_reject_duplicate_repository(self):
        self.data['items'][1]['repo']=self.data['items'][0]['repo'];self.data['items'][1]['url']=self.data['items'][0]['url'];self.reject()
    def test_reject_unknown_route(self):
        self.data['items'][0]['grok_routes']=['magic'];self.reject()
    def test_reject_duplicate_route(self):
        self.data['items'][0]['grok_routes']=['build','build'];self.reject()
    def test_reject_traversal(self):
        self.data['items'][0]['host_evidence_path']='../../secrets';self.reject()
    def test_reject_unverified_execution_claim(self):
        self.data['items'][0]['verification']='runtime-tested';self.reject()
    def test_reject_count(self):
        self.data['items'].pop();self.reject()
    def test_render_catalog_current(self):
        for lang in ('en','ja'):
            self.assertEqual(render_catalog.render(lang),(workbench.ROOT/'docs'/f'CATALOG.{lang}.md').read_text(encoding='utf-8'))
    def reject(self):
        with self.assertRaises(workbench.CatalogError):workbench.validate(self.data)

class PlanTests(unittest.TestCase):
    def setUp(self):self.data=workbench.load()
    def test_bot_plan(self):
        p=workbench.plan(self.data,'public-research','bot')
        self.assertEqual([s['decision'] for s in p['steps']],['review-before-any-use','hold','review-before-any-use'])
    def test_build_plan_not_bot(self):
        p=workbench.plan(self.data,'public-research','build')
        self.assertEqual([s['decision'] for s in p['steps']],['review-before-any-use','review-before-any-use','hold'])
    def test_hyperframes_beta_only(self):
        p=workbench.plan(self.data,'local-media','bot');self.assertEqual(p['steps'][0]['decision'],'hold')
        p=workbench.plan(self.data,'local-media','chat-beta');self.assertEqual(p['steps'][0]['decision'],'review-before-any-use')
    def test_archived_is_hold(self):
        next(r for r in self.data['items'] if r['id']=='last30days')['archived']=True
        self.assertEqual(workbench.plan(self.data,'public-research','bot')['steps'][0]['decision'],'hold')
    def test_all_plans_no_execution(self):
        for profile in workbench.PROFILES:
            for host in workbench.HOSTS:
                p=workbench.plan(self.data,profile,host); self.assertEqual(p['mode'],'planning-only');self.assertTrue(all(not s['executed'] for s in p['steps']))
    def test_finance_education_only(self):
        p=workbench.plan(self.data,'finance-education','bot')
        self.assertIn('no live brokerage',p['steps'][0]['risk'])
    def test_dedup_extra(self):
        p=workbench.plan(self.data,'public-research','bot',['last30days','last30days'])
        self.assertEqual(len(p['steps']),3)
    def test_unknown_extra(self):
        with self.assertRaises(workbench.CatalogError):workbench.plan(self.data,'public-research','bot',['unknown'])
    def test_unknown_host(self):
        with self.assertRaises(workbench.CatalogError):workbench.plan(self.data,'public-research','magic')
    def test_no_mutation(self):
        before=copy.deepcopy(self.data);workbench.plan(self.data,'public-research','bot');self.assertEqual(before,self.data)
    def test_cli_no_process_or_socket(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            with patch('socket.socket',side_effect=AssertionError('no network')),patch('subprocess.Popen',side_effect=AssertionError('no process')):
                code=workbench.main(['plan','--profile','public-research','--host','bot'])
        self.assertEqual(code,0);self.assertEqual(json.loads(out.getvalue())['mode'],'planning-only')
    def test_list_bot(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(workbench.main(['list','--host','bot']),0)
        self.assertEqual(len(json.loads(out.getvalue())),2)
    def test_show_invalid(self):
        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(workbench.main(['show','nonexistent']),2)
        self.assertIn('unknown',err.getvalue())
if __name__=='__main__':unittest.main()
