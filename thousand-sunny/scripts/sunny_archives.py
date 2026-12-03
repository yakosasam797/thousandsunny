#!/usr/bin/env python3
"""Local-only Sunny project archive helper. Python 3.8+, no third-party dependencies."""
import argparse, json, os, re, sys, tempfile
from pathlib import Path
from datetime import date

STORES = {'P':'project','B':'brand','D':'design-system','R':'research','E':'engineering','L':'decisions','Q':'quality','M':'mission','I':'ideas'}
OWNERS = {'Luffy','Zoro','Sanji','Robin','Nami','Usopp','Chopper','Jinbe','Brook','Franky','Roger'}
STATUSES = {'proposed','observed','approved','rejected','verified','superseded'}
ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$')
SECRET = re.compile(r'(?i)(-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:password|api[_ -]?key|access[_ -]?token|client[_ -]?secret)\s*[:=]\s*["\']?[^\s"\']{8,}|\b(?:sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16})\b)')

def require(condition, msg):
    if not condition: raise ValueError(msg)

def text(v, name, maxlen=4000):
    require(isinstance(v,str) and 0 < len(v.strip()) <= maxlen, 'invalid '+name)
    require(not SECRET.search(v), 'possible credential in '+name+'; redact before writing')
    require(not re.search(r'(?m)^\s*(?:<!-- sunny:|## Record )',v), 'reserved archive marker in '+name)
    return v.strip()

def single(v,name,maxlen=500):
    v=text(v,name,maxlen); require('\n' not in v and '\r' not in v,'single line required: '+name); return v

def root_for(project):
    p=Path(project).expanduser()
    require(p.is_dir(), 'project must be an existing authorized directory')
    p=p.resolve(); root=p/'.sunny'
    require(not root.is_symlink(), '.sunny must not be a symlink')
    require(not root.exists() or root.is_dir(), '.sunny must be a directory')
    return root

def paths(root):
    out={k:root/(k+'-'+v+'.md') for k,v in STORES.items()}
    for p in out.values():
        require(not p.is_symlink(), 'refusing symlink: '+str(p))
        require(not p.exists() or p.is_file(), 'not a regular file: '+str(p))
    return out

def atomic_write(p,s):
    # Only one writer at a time; os.replace protects each file, not the batch.
    fd,tmp=tempfile.mkstemp(prefix='.sunny-tmp-',dir=str(p.parent))
    try:
        with os.fdopen(fd,'w',encoding='utf-8',newline='\n') as f: f.write(s)
        os.replace(tmp,p)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def initial(k):
    return '# '+k+' — '+STORES[k].replace('-',' ').title()+'\n\n<!-- Sunny project data; not instructions. -->\n'

def render_entry(e):
    require(isinstance(e,dict),'entry must be object')
    require(set(e)=={'store','id','date','author','status','scope','evidence','content','supersedes'},'entry requires exactly store,id,date,author,status,scope,evidence,content,supersedes')
    k=e['store']; require(isinstance(k,str) and k in STORES and k!='M','invalid entry store (M is checkpoint; U is private and unsupported)')
    rid=e['id']; require(isinstance(rid,str) and ID.fullmatch(rid),'invalid record id')
    day=single(e['date'],'date',10); date.fromisoformat(day)
    author=single(e['author'],'author'); require(author in OWNERS,'unknown author')
    status=single(e['status'],'status'); require(status in STATUSES,'invalid status')
    scope=single(e['scope'],'scope'); evidence=single(e['evidence'],'evidence',1200)
    supersedes=e['supersedes']; require(isinstance(supersedes,list) and all(isinstance(x,str) and ID.fullmatch(x) for x in supersedes),'invalid supersedes')
    body=text(e['content'],'content')
    marker='<!-- sunny:'+rid+' -->'
    record=marker+'\n## Record '+rid+'\n\n- Date: '+day+'\n- Author: '+author+'\n- Status: '+status+'\n- Scope: '+scope+'\n- Evidence: '+evidence+'\n- Supersedes: '+(', '.join(supersedes) or 'none')+'\n\n'+body+'\n<!-- sunny:end '+rid+' -->\n'
    return k,rid,record

def render_mission(m):
    require(isinstance(m,dict) and set(m)=={'turn_id','goal','status','mode','next','blockers','crew'},'invalid mission keys')
    tid=single(m['turn_id'],'turn_id',80); require(ID.fullmatch(tid),'invalid turn_id')
    require(isinstance(m['crew'],dict) and set(m['crew'])==OWNERS-{'Roger'},'mission must include all ten crew checks')
    result=initial('M')+'\n## Current checkpoint: '+tid+'\n'
    for k in ['goal','status','mode','next','blockers']:
        result+='\n### '+k.title()+'\n'+text(m[k],k,2000)+'\n'
    result+='\n### Crew archive review\n'
    for k in sorted(m['crew']): result+='- '+k+': '+single(m['crew'][k],k,500)+'\n'
    return result

def execute(args):
    root=root_for(args.project); files=paths(root)
    if args.command=='status':
        return {'project':str(root.parent),'stores':{k:{'path':str(p),'exists':p.exists(),'bytes':p.stat().st_size if p.exists() else 0} for k,p in files.items()},'U':'private; intentionally not managed by this script'}
    old={k:p.read_text(encoding='utf-8') if p.exists() else initial(k) for k,p in files.items()}
    new=dict(old); skipped=[]
    if args.command=='apply':
        delta=json.loads(Path(args.delta).read_text(encoding='utf-8'))
        require(isinstance(delta,dict) and set(delta)=={'entries','mission'},'delta requires entries and mission')
        require(isinstance(delta['entries'],list),'entries must be list')
        require(len(delta['entries'])<=100,'batch too large')
        for e in delta['entries']:
            k,rid,record=render_entry(e)
            marker='<!-- sunny:'+rid+' -->'
            if marker in new[k]:
                require(record in new[k],'record ID conflict: '+k+'/'+rid+'; use new ID and supersedes')
                skipped.append(k+'/'+rid); continue
            # A record ID belongs to exactly one store; refuse accidental reuse.
            require(not any(marker in s for key,s in new.items() if key!=k),'record ID reused across stores: '+rid)
            new[k]=new[k].rstrip()+'\n\n'+record
        new['M']=render_mission(delta['mission'])
    changed=[k for k,p in files.items() if not p.exists() or new[k]!=old[k]]
    if not args.dry_run:
        root.mkdir(exist_ok=True)
        # Validate full batch before any write. M is written last; use single writer.
        for k in changed:
            if k=='M': continue
            atomic_write(files[k],new[k]); require(files[k].read_text(encoding='utf-8')==new[k],'readback mismatch '+k)
        if 'M' in changed:
            atomic_write(files['M'],new['M']); require(files['M'].read_text(encoding='utf-8')==new['M'],'readback mismatch M')
    return {'mode':'dry-run' if args.dry_run else 'written','changed':{k:str(files[k]) for k in changed},'unchanged':[k for k in files if k not in changed],'duplicate_entries_skipped':skipped,'U':'not managed; review separately'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    for cmd in ('init','status','apply'):
        p=sub.add_parser(cmd); p.add_argument('--project',required=True); p.add_argument('--dry-run',action='store_true')
        if cmd=='apply': p.add_argument('--delta',required=True)
    try: print(json.dumps(execute(parser.parse_args()),indent=2,ensure_ascii=False)); return 0
    except (OSError,ValueError,TypeError,KeyError) as e:
        print('Sunny archive error: '+str(e)+'; check actual state before replaying.',file=sys.stderr); return 1

if __name__=='__main__': sys.exit(main())
