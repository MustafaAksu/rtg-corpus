"""OPEN 6 SESSION. Python 3, python-flint 0.9.0. All phase angles are radians."""
from flint import arb, ctx
from collections import Counter
import sys,json
alt='--alternate' in sys.argv
ctx.prec=192 if alt else 112
pi=arb.pi()
unit=arb(0,1)
def rat(n,d=1): return arb(n)/d
def require(ok,why):
    if not ok: raise ArithmeticError(why)

# Raw lift. Derivatives (a,b) in t, (c,d) in Q, (g,h) twice in t.
def jet(q,t):
    s,w=t.sin_cos()
    r=q.sqrt()
    y=2*r*s/arb(3).sqrt()
    x=r*w+y/2
    b=2*r*w/arb(3).sqrt()
    a=-r*s+b/2
    c,d=x/(2*q),y/(2*q)
    g,h=-x,-y
    out=[]
    for _ in range(6):
        sn,cs=y.sin_cos()
        e=x.exp()
        g,h=g-cs*h+sn*b*b,(1-cs)*h+sn*b*b+e*(a*a+g)
        a,b=a-cs*b,e*a+(1-cs)*b
        c,d=c-cs*d,e*c+(1-cs)*d
        x,y=x-sn,y+e-1-sn
        out.append((y,b,d,h))
    return out

def sign(x):
    return 1 if x>0 else (-1 if x<0 else 0)

# At most one seam candidate across all six steps in an accepted box.
def inspect(q,t,fold):
    hit=None
    for n,(y,b,d,h) in enumerate(jet(q,t),1):
        if not (-pi<y<15*pi): return False
        if n==6 and fold:
            if not (11*pi<y and d < -40 and h < -700):return False
            continue
        for k in range(1,14,2):
            if not sign(y-k*pi):
                if hit or not sign(b) or (n==6 and k==13):return False
                hit=(n,k)
    if fold and hit:return False
    return hit or ()

L,R=rat(595,1000),rat(63,100)
def cover():
    sizes=Counter()
    def visit(q,dq,t,dt,fold,depth):
        if inspect(q+unit*dq,t+unit*dt,fold) is not False:
            sizes[depth]+=1
            return
        require(depth<55,('cover',q,t))
        if float(dt)>float(dq):
            for j in (-1,1):visit(q,dq,t+j*dt/2,dt/2,fold,depth+1)
        else:
            for j in (-1,1):visit(q+j*dq/2,dq/2,t,dt,fold,depth+1)
    parts=7 if alt else 1
    for l,r,fold in [(-pi,L,False),(L,R,True),(R,pi,False)]:
        for i in range(parts):
            visit(arb(2),rat(1,1000),l+(r-l)*(2*i+1)/(2*parts),(r-l)/(2*parts),fold,0)
    require(sum(c*2**(55-i) for i,c in sizes.items())==3*parts*2**55,'coverage')
    return dict(leaves=sum(sizes.values()),max_depth=max(sizes))
def peak(q,t):
    y,b,d,h=jet(q,t)[-1]
    return y-13*pi,b,d,h

def fold_check():
    # Negative Q derivative across the strip gives edge values from the low end.
    for edge in [L,R]:
        require(peak(rat(1999,1000),edge)[0]<0,'strip edge')
    for i in range(256):
        q=rat(1999,1000)+(2*i+1+unit)/256000
        require(peak(q,L)[1]>0 and peak(q,R)[1]<0,'edge slopes')
    lo=rat(2000256998531401,10**15)
    hi=rat(2000256998531402,10**15)
    t0=rat(61331198679858,10**14)
    low=peak(lo,t0)[0]
    f,b,_,_=peak(hi,t0)
    high=f+b*b/1400
    require(low>0 and high<0,'peak bracket')
    q=(lo+hi)/2+unit*(hi-lo)/2
    eps=rat(1,10**10)
    require(peak(q,t0-eps)[1]>0 and peak(q,t0+eps)[1]<0,'angle bracket')
    _,_,d,h=peak(q,t0+unit*eps)
    coeff=2*(2*d/h).sqrt()
    require(rat(78673,100000)<coeff<rat(78674,100000),'width coefficient')
    s,w=(t0+unit*eps).sin_cos()
    y=2*q.sqrt()*s/arb(3).sqrt()
    x=q.sqrt()*w+y/2
    det=arb(1)
    for _ in range(6):
        det*=1+(x.exp()-1)*y.cos()
        x,y=x-y.sin(),y+x.exp()-1-y.sin()
    require(rat(37964,1000)<det<rat(37965,1000),'nonsingular primitive return')
    return dict(det=str(det),low_test=str(low),high_upper=str(high),dQ=str(d),dtt=str(h),width=str(coeff))

def partition(q):
    # Inspect the full circle at fixed Q, including the possible two fold roots.
    edges=[]
    def visit(l,r,depth):
        m=(l+r)/2
        candidate=None
        good=True
        for n,(y,b,_,_) in enumerate(jet(q,m+unit*(r-l)/2),1):
            if not (-pi<y<15*pi):
                good=False
                break
            for k in range(1,14,2):
                if not sign(y-k*pi):
                    if candidate or not sign(b):
                        good=False
                        break
                    candidate=(n,k)
            if not good:break
        if good and candidate is None:return
        if good:
            n,k=candidate
            sl=sign(jet(q,l)[n-1][0]-k*pi)
            sr=sign(jet(q,r)[n-1][0]-k*pi)
            require(sl and sr,'ambiguous subdivision edge')
            if sl==sr:return
            if r-l<rat(1,10**11):
                edges.append((l,r,n,k,sr))
                return
        require(depth<56,'root isolation')
        visit(l,m,depth+1)
        visit(m,r,depth+1)
    parts=23 if alt else 16
    for i in range(parts):
        visit(pi*(2*i-parts)/parts,pi*(2*i+2-parts)/parts,0)
    start=[]
    for y,*_ in jet(q,-pi):
        labels=[k for k in range(8) if abs(y-2*pi*k)<pi]
        require(len(labels)==1,'cut label')
        start.append(labels[0])
    word=start.copy()
    words=[word.copy()]
    rows=[]
    for l,r,n,k,orient in edges:
        require(word[n-1]==(k-orient)//2,'word consistency')
        word[n-1]+=orient
        words.append(word.copy())
        rows.append(dict(left=str(l),right=str(r),step=n,odd=k,direction=orient))
    require(word==start,'circle closure')
    require(all(u[1]<v[0] for u,v in zip(edges,edges[1:])),'separation')
    seventh=[(l,r) for l,r,n,k,_ in edges if n==6 and k==13]
    answer=dict(counts=[sum(v[2]==n for v in edges) for n in range(1,7)],
                arcs=len(edges),distinct_words=len(set(map(tuple,words))),
                first_word=start,labels6=sorted(set(v[5] for v in words)),edges=rows)
    if seventh:
        require(len(seventh)==2,'pair')
        width=seventh[1][0]-seventh[0][1]+unit*rat(2,10**11)
        answer['fraction7']=str(width/(2*pi))
    return answer

if __name__=='__main__':
    result=dict(bits=ctx.prec,cover=cover(),fold=fold_check())
    for value in [1999,2000,2001]:
        row=partition(rat(value,1000))
        require(row['counts']==[2,2,4,6,8,18 if value<=2000 else 16],'step counts')
        expect=27 if value<=2000 else 26
        require(row['distinct_words']==expect,'word count')
        require(row['labels6']==list(range(8 if value<=2000 else 7)),'final labels')
        result[str(value)]=row
    print(json.dumps(result,indent=2))
