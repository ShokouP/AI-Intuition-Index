"""Small constructions for the Twinkle LLM paper reading notes. Standard Python, offline.

Run python worked_examples.py for all checks or use the slug of one note.
Outputs are derived from the numbers in these notes, not from trained systems.
"""
import argparse
import json
from fractions import Fraction as F
from math import log2
from pathlib import Path

def evaluate():
    rows = {}
    def row(key, labels, pairs):
        rows[key] = {'columns': labels.split('|'), 'rows': [list(map(str, x)) for x in pairs]}

    # A fixed budget of one extra draw. All entries use units of expected correct answers.
    gains = [F(1, 50), F(1, 5)]
    row('test-time-compute','Extra draw|Gain|Net after 0.04 charge',
        [(k, v, v-F(1,25)) for k,v in zip(('Easy','Hard','Random, equally likely'),
        (gains[0],gains[1],sum(gains)/2))])
    assert gains[1]-sum(gains)/2 == F(9,100)

    # A lower baseline can have a smaller marginal improvement.
    row('learning-how-hard','Input|One draw|Two draws|Gain',
        [(k,F(x,100),F(y,100),F(y-x,100)) for k,x,y in [('A',20,21),('B',70,82)]])
    assert 82-70>21-20

    # Binary empirical vote entropy in bits, with zero-mass terms omitted.
    def entropy(c):
        return -sum((v/sum(c))*log2(v/sum(c)) for v in c if v)
    votes=[(4,0),(3,1),(2,2)]
    row('uab','Pilot votes|Entropy (bits)|Extra votes for a possible tie',
        [(f'{x} to {y}',format(abs(entropy((x,y))),'.3f'), x-y) for x,y in votes])
    assert entropy(votes[2])==1 and entropy(votes[0])==0

    # Apply two different test mixtures to identical per-stratum accuracies.
    row('mathbench','Group|Basic / advanced items|Correct|Accuracy',
        [(k,f'{x} / {10-x}',z,f'{z*10}%') for k,x in [('A',8),('B',2),('Balanced',5)]
        for z in [x]]) # 100% on basic, 0% on advanced
    assert (F(1)+F(0))/2 == F(1,2)

    row('rag-query-robustness','Query|First relevant rank|Recall@5|Reciprocal rank',
        [(n,r,int(r<=5),F(1,r)) for n,r in [('Original',1),('Typo',5)]])
    assert F(1)-F(1,5)==F(4,5)

    # Each set gives the documents returned. v2 is the sole active version on the test date.
    row('hoh','Retrieved|Any version hit|Current hit|Obsolete present',
        [(' + '.join(d),int(bool(d)),int('v2' in d),int('v1' in d))
         for d in [['v1'],['v2'],['v1','v2']]])
    assert 'v2' in ['v1','v2'] and 'v1' in ['v1','v2']

    # Validity is half-open. The boundary day belongs to the successor.
    spans=[('v1',1,10,5),('v2',10,20,7)]
    def value(t):return next(v for _,lo,hi,v in spans if lo<=t<hi)
    row('versionrag','Query day|Valid value|Latest-only value|Absolute error',
        [(d,value(d),value(19),abs(value(d)-value(19))) for d in [9,10,19]])
    assert value(10)-value(9)==2

    row('uaeval4rag','Policy|Refuse without answer|Refuse despite answer|Overall refusal',
        [(k,f'{x}/5',f'{y}/5',F(x+y,10)) for k,x,y in [('A',5,0),('B',0,5)]])
    assert F(5+0,10)==F(0+5,10)

    trials=[('A',[1,1,0,0]),('B',[1,0,1,0])]
    def pair(xs):return [(xs[i],xs[i+1]) for i in (0,2)]
    row('tau-bench','Agent|Successes in two trials per task|Per trial|Both trials succeed',
        [(k,' / '.join(str(sum(g)) for g in pair(x)),F(sum(x),4),F(sum(map(all,pair(x))),2)) for k,x in trials])
    assert sum(trials[0][1])==sum(trials[1][1])

    # Two-view success set has four items. Identities differ across the single-view conditions.
    all_items=set(range(1,5))
    row('mantis','Case|A alone correct|B alone correct|Both needed by ablation',
        [(k,'1, 2',', '.join(map(str,sorted(b))),len(all_items-{1,2}-b))
         for k,b in [('Same successes',{1,2}),('Disjoint successes',{3,4})]])
    assert len(all_items-{1,2}-{3,4})==0

    row('mixtral','Denominator|Expert output|After residual of −8/9',
        [(d,F(7,d),F(7,d)-F(8,9)) for d in [7,9]])
    assert F(7,9)-F(8,9)==-F(1,9)

    # Group ranges for a small matrix with one large, nearly constant channel.
    x=[[0,99],[1,100]]
    row('kivi','Grouping|Ranges|Steps over 3 intervals',
        [(k,', '.join(map(str,z)),', '.join(str(F(n,3)) for n in z))
         for k,g in [('Rows',x),('Columns',list(zip(*x)))] for z in [[max(u)-min(u) for u in g]]])
    assert (100-1)==99 and (100-99)==1

    row('pagedattention','Common tokens|Complete blocks|Reusable tokens|Partial tail',
        [(n,n//16,n//16*16,n%16) for n in (15,16,31,32)])
    assert 31//16==1 and 32//16==2

    row('ruler','Alignment of failures|Hit rate A|Hit rate B|Joint coverage',
        [(k,F(8,10),F(8,10),F(len(set(range(8)) & set(b)),10)) for k,b in
         [('Same misses',range(8)),('Disjoint misses',range(2,10))]])
    assert F(8,10)*2-1==F(6,10)

    # A rank-one diagonal update in each of two orthogonal coordinates.
    row('lora','Update|Diagonal|Determinant|Rank',
        [(k,f'({x}, {y})',x*y,int(bool(x))+int(bool(y)))
         for k,x,y in [('First',1,0),('Second',0,1),('Sum',1,1)]])
    assert 1*1!=0

    row('dpo','Policy odds|Reference odds|Relative odds|Log margin sign',
        [(3,r,F(3,r),'positive' if r<3 else ('zero' if r==3 else 'negative')) for r in (1,3,9)])
    assert F(3,9)<1<F(3,1)

    # Binary logits (ln 4, 0). Raising the unnormalized weights to power 1/T keeps the winner.
    row('temperature-scaling','Temperature|Odds|Top probability|Pass threshold 0.75',
        [(t,k,F(k,k+1),'yes' if F(k,k+1)>=F(3,4) else 'no') for t,k in [(1,4),(2,2)]])
    assert 4**.5==2 and F(2,3)<F(3,4)<F(4,5)

    p=F(3,5)
    row('self-consistency','Error structure|Single vote|Three-vote majority',
        [('Independent',p,p**3+3*p*p*(1-p)),('All copies',p,p)])
    assert p**3+3*p*p*(1-p)==F(81,125)
    assert len(rows)==18
    return rows

if __name__=='__main__':
    examples=evaluate()
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('note',nargs='?',choices=sorted(examples))
    args=parser.parse_args()
    print(json.dumps({args.note:examples[args.note]} if args.note else examples,ensure_ascii=False,indent=2))

