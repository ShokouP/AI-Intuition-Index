"""Search the local archive with deterministic keywords. No inference, no external requests."""
from pathlib import Path
from collections import Counter
import sys, re, csv, json
ROOT=Path(__file__).resolve().parent
ARC=ROOT.parent/'ideas-preview'
IND=ARC/'index-next'
def save(fn,headers,rows):
    with (ROOT/fn).open("w",newline='',encoding="utf-8-sig") as f:
        w=csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)
def records():
    candidates=[]
    seen=set()
    counts=Counter()
    for fname in ['y2025/arxiv_2025.jsonl','full/arxiv_2026.jsonl']:
        with (ARC/'scan'/fname).open(encoding='utf-8-sig') as f:
            for line in f:
                r=json.loads(line);k=r['arxiv_id']
                if k in seen: continue
                seen.add(k)
                title=r['title'] or ''
                a=title.lower()+' '+(r['abstract'] or '').lower()
                counts[fname]+=1
                flags=[]
                if 'mcnemar' in a:flags.append('McNemar')
                if ('mlscorecheck' in a or 'statcheck' in a or 'grim test' in a or
                  (('reported' in a or 'published' in a or 'reporting' in a) and
                   any(b in a for b in ['inconsisten','consistency check','impossible','infeasib','discrepanc','numerical error','arithmet','statistical error','metric validation','rounding','numerical integrity']) and
                   any(b in a for b in ['performance metric','classification metric','confusion matri','benchmark score','reported score','scientific paper','reported performance','statistical result','research paper','reported metric','evaluation result','reported accurac','classification score','machine learning paper','reported number']))):
                    flags.append('report')
                if ('multi-image' in a or 'multiple images' in a or 'multi image' in a or 'cross-image' in a) and any(t in a for t in ['shortcut','leave-one','necessity','necessary','indispensab','ablat','counterfactual','evidence depend','image depend','partial identif','subset of images','image removal','single image','single-image bias','sufficien']):
                    flags.append('image')
                if 'partial identification' in a and any(t in a for t in ['evaluat','multimodal','language model','benchmark','pairwise','classifier','ablation']):
                    flags.append('identification')
                if flags:
                    candidates.append([k,','.join(flags),title,'https://arxiv.org/abs/'+k])
                    counts.update(flags)
    save('abstract_hits.csv',['arxiv','match','title','link'],candidates)
    print(len(seen),len(candidates),counts)
def papers():
    import pymupdf as fitz
    fitz.TOOLS.mupdf_display_errors(False);fitz.TOOLS.mupdf_display_warnings(False)
    with (IND/'reader81'/'附件核验清单.csv').open(encoding='utf-8-sig') as f:
        allfiles=list(csv.DictReader(f))
    raw=json.loads((IND/'v81/work/papercheck.json').read_text(encoding='utf-8-sig'))
    hash_to_file={r['sha256']: k for k,r in raw.items()}
    idx=[];n=0;pg=0
    patterns={'McNemar':r'mc[\s-]*ne[\s-]*mar', 'mlscorecheck':r'mlscorecheck|statcheck|\bGRIM[- ]test',
              'image_mask':r'leave[- ]one[- ](?:image|frame|view|modality)[- ]out|(?:drop|withhold|remov|mask)(?:ping|ing|ed|s|e)? (?:any|each|one|a single|an input|individual) (?:input )?image',
              'discordance':r'discordant pairs|wrong[- ]to[- ](?:right|correct)|(?:right|correct)[- ]to[- ]wrong|incorrect[- ]to[- ]correct'}
    regex={k:re.compile(v,re.I)for k,v in patterns.items()}
    for r in allfiles:
        if not r['附件名']:continue
        key=hash_to_file[r['SHA256']]
        path=IND/'v81/papers'/(key+'.pdf')
        hits={k:[] for k in patterns}
        with fitz.open(path) as f:
            for p in f:
                s=re.sub(r'\s+',' ',p.get_text())
                pg+=1
                for k,pattern in regex.items():
                    if pattern.search(s):hits[k].append(str(p.number+1))
        n+=1
        idx.append([r['文献号'],key,r['题名'],*[','.join(hits[k])for k in patterns]])
        if n%250==0:print('files',n,flush=True)
    save('paper_hits.csv',['id','local_key','title']+list(patterns),idx)
    print(n,pg,{k:len(set(r[0]for r in idx if r[i+3]))for i,k in enumerate(patterns)})
if __name__=='__main__':
    if 'pdf' in sys.argv:papers()
    else:records()
