#!/usr/bin/env python3
"""Offline skill catalog and review planner; no network, installation or execution."""
from __future__ import annotations
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'sources.lock.json'
HOSTS = {'bot', 'build', 'chat-beta'}
CATEGORIES = {'research', 'development', 'operations', 'creative'}
PROFILES = {
    'public-research': ('last30days', 'firecrawl', 'obsidian-skills'),
    'product-discovery': ('pm-skills', 'addy-agent-skills', 'gstack'),
    'safe-automation': ('n8n-skills', 'workspace-cli', 'railway-skills'),
    'local-media': ('hyperframes', 'taste-skill', 'deepgram-skills'),
    'finance-education': ('finance-skills',),
    'ai-research': ('ai-research-skills', 'addy-agent-skills'),
}
ID = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')
REPO = re.compile(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z')
SHA = re.compile(r'[0-9a-f]{40}\Z')


class CatalogError(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise CatalogError(message)


def safe_path(value):
    return (
        isinstance(value, str)
        and re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*', value)
        and all(p not in ('.', '..') for p in value.split('/'))
    )


def validate(data):
    require(isinstance(data, dict) and data.get('schema') == 1, 'unsupported schema')
    require(isinstance(data.get('reviewed_utc'), str), 'missing timestamp')
    dt = datetime.fromisoformat(data['reviewed_utc'])
    require(dt.utcoffset() is not None, 'timestamp needs timezone')
    items = data.get('items')
    require(isinstance(items, list) and len(items) == 18, 'expected 18 items')
    ids, repos = set(), set()
    for r in items:
        require(isinstance(r, dict), 'invalid row')
        for k in ('id', 'repo', 'url', 'branch', 'commit', 'readme_path',
                  'license', 'license_evidence', 'category', 'host_evidence_path',
                  'summary_en', 'summary_ja', 'requirements_en', 'requirements_ja',
                  'risk_en', 'risk_ja', 'verification'):
            require(isinstance(r.get(k), str) and r[k].strip() and not any(ord(c)<32 for c in r[k]), f'invalid field: {k}')
        require(ID.fullmatch(r['id']) and r['id'] not in ids, 'invalid/duplicate ID')
        require(REPO.fullmatch(r['repo']) and all(p not in ('.','..') for p in r['repo'].split('/')) and r['repo'].lower() not in repos, 'invalid/duplicate repository')
        require(r['url'] == 'https://github.com/' + r['repo'], 'invalid source URL')
        require(SHA.fullmatch(r['commit']), 'invalid fixed commit')
        require(safe_path(r['readme_path']) and safe_path(r['host_evidence_path']), 'unsafe source path')
        require(r['category'] in CATEGORIES, 'unknown category')
        require(type(r.get('archived')) is bool and r['verification']=='documentation-only', 'invalid review status')
        hosts=r.get('grok_routes')
        require(isinstance(hosts,list) and all(isinstance(h,str) and h in HOSTS for h in hosts) and len(hosts)==len(set(hosts)), 'unknown/duplicate Grok route')
        repos.add(r['repo'].lower())
        ids.add(r['id'])
    require(all(id in ids for v in PROFILES.values() for id in v), 'profile references unknown source')
    return data


def load():
    return validate(json.loads(SOURCE.read_text(encoding='utf-8')))


def evidence(row, path_key='readme_path'):
    return f"{row['url']}/blob/{row['commit']}/{row[path_key]}"


def route_status(row, host):
    return 'documented-not-tested' if host in row['grok_routes'] else 'not-documented-in-reviewed-sources'


def plan(data, profile, host, extra=()):
    require(profile in PROFILES and host in HOSTS, 'invalid profile/host')
    lookup={r['id']:r for r in data['items']}
    ids = list(dict.fromkeys([*PROFILES[profile],*extra]))
    require(all(id in lookup for id in ids), 'unknown additional component')
    steps=[]
    for id in ids:
        r=lookup[id]
        status=route_status(r,host)
        steps.append({
            'id': id, 'repository':r['repo'], 'source':evidence(r),
            'host_source':evidence(r,'host_evidence_path'),
            'grok_status':status, 'license':r['license'],
            'requirements':r['requirements_en'], 'risk':r['risk_en'],
            'decision':'review-before-any-use' if status=='documented-not-tested' and not r['archived'] else 'hold',
            'executed':False,
        })
    return {'mode':'planning-only', 'profile':profile,'host':host,'steps':steps,
            'gates':['Read pinned README and selected skill dependencies offline.',
                     'Verify the exact agent host, install surface and package integrity.',
                     'Approve account scope, data access, and any costs separately.',
                     'Use synthetic public data in an isolated environment; no write or network permissions by default.',
                     'Measure a defined task against the existing baseline before rollout.'],
            'note':'No upstream code or service has been executed, installed, connected, or validated by this tool.'}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('validate')
    ls=sub.add_parser('list')
    ls.add_argument('--category',choices=sorted(CATEGORIES)); ls.add_argument('--host',choices=sorted(HOSTS))
    sh=sub.add_parser('show');sh.add_argument('id')
    pl=sub.add_parser('plan');pl.add_argument('--profile',choices=sorted(PROFILES),required=True);pl.add_argument('--host',choices=sorted(HOSTS),required=True);pl.add_argument('--add',action='append',default=[])
    args=p.parse_args(argv)
    try:
        data=load()
        if args.cmd=='validate':
            print('PASS: 18 pinned documentation records; no integrations executed.');return 0
        if args.cmd=='list':
            rows=[r for r in data['items'] if (not args.category or r['category']==args.category) and (not args.host or args.host in r['grok_routes'])]
            out=[{'id':r['id'],'repo':r['repo'],'category':r['category'],'documented_routes':r['grok_routes'],'source':evidence(r)} for r in rows]
        elif args.cmd=='show':
            row=next((r for r in data['items'] if r['id']==args.id),None);require(row is not None,'unknown tool')
            out=dict(row,readme_url=evidence(row),host_evidence_url=evidence(row,'host_evidence_path'))
        else:
            out=plan(data,args.profile,args.host,args.add)
        print(json.dumps(out,indent=2,ensure_ascii=False));return 0
    except (OSError, ValueError, TypeError, KeyError) as e:
        print(f'Catalog error: {e}',file=sys.stderr);return 2


if __name__=='__main__':
    raise SystemExit(main())
