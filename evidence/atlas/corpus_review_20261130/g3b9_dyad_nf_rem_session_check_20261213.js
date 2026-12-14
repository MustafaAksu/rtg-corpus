// ATLAS SESSION G3-B9.11b.22. Adapted from the PRIM-CTR BigInt script.
// Run with Node beside the pinned NF6 reconstruction.
const fs=require("node:fs"), crypto=require("node:crypto");
const bytes=fs.readFileSync(__dirname+"/g3b9_dyad_nf6_session_check_20261212.js");
if(crypto.createHash("sha1").update("blob "+bytes.length+"\0").update(bytes).digest("hex")!=="8e9766fea1c48ad15e35da5527421646b3b3353d") throw Error("NF6 input");
const nf=JSON.parse(require("node:child_process").execFileSync(process.execPath,[__dirname+"/g3b9_dyad_nf6_session_check_20261212.js"],{encoding:"utf8"}));

if(!nf.pass)throw Error('NF6');
function run(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t;}return a||1n;};
 const q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
 const Z=q(0),O=q(1);
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>{const d=a[0]*b[1]-b[0]*a[1];return d<0n?-1:d>0n?1:0;};
 const pow=(a,n)=>{let b=O;for(let i=0;i<n;i++)b=mul(b,a);return b;};
 const fac=n=>{let b=1n;for(let i=2;i<=n;i++)b*=BigInt(i);return b;};
 const str=a=>a[0]+"/"+a[1];
 const C=(a=Z,b=Z)=>[a,b],cz=C(),co=C(O);
 const ca=(a,b)=>C(add(a[0],b[0]),add(a[1],b[1])),cn=a=>C(neg(a[0]),neg(a[1])),cm=(a,b)=>C(sub(mul(a[0],b[0]),mul(q(3),mul(a[1],b[1]))),add(mul(a[0],b[1]),mul(a[1],b[0]))),cc=(a,b)=>cmp(a[0],b[0])===0&&cmp(a[1],b[1])===0;
 const cr=a=>C(a,Z),cj=a=>C(a[0],neg(a[1])),abs2=a=>add(mul(a[0],a[0]),mul(q(3),mul(a[1],a[1])));
 let N=12;const ky=(i,j)=>i*40+j,ij=k=>[Math.floor(k/40),k%40];
 const mon=(i,j,c=co)=>cc(c,cz)?new Map():new Map([[ky(i,j),c]]);
 const pc=c=>mon(0,0,c);
 function pa(a,b){const r=new Map(a);for(const [k,v] of b){const z=ca(r.get(k)||cz,v);if(cc(z,cz))r.delete(k);else r.set(k,z);}return r;}
 const pn=a=>new Map([...a].map(([k,v])=>[k,cn(v)]));
 const ps=(a,b)=>pa(a,pn(b));
 function pm(a,b){let r=new Map();for(const [k,v] of a)for(const [l,u] of b){const [i,j]=ij(k),[h,t]=ij(l);if(i+j+h+t>N)continue;const m=ky(i+h,j+t),z=ca(r.get(m)||cz,cm(v,u));if(cc(z,cz))r.delete(m);else r.set(m,z);}return r;}
 const sc=(a,c)=>pm(a,pc(c));
 const pp=(a,n)=>{let b=pc(co);for(let i=0;i<n;i++)b=pm(b,a);return b;};
 const homogeneous=(a,d)=>new Map([...a].filter(([k])=>ij(k).reduce((x,y)=>x+y,0)===d));
 const same=(a,b)=>ps(a,b).size===0;
 const at=(a,i,j)=>a.get(ky(i,j))||cz;
 const pdata=a=>[...a].sort((a,b)=>a[0]-b[0]).map(([k,v])=>({powers:ij(k),re:str(v[0]),im_sqrt3:str(v[1])}));
 const rho=mon(1,0),eta=mon(0,1),Q=pa(ps(pp(rho,2),pm(rho,eta)),pp(eta,2));
 function series(a,kind){let r=new Map();for(let n=1;n<=N;n++){if(kind==="sin"&&n%2===0)continue;const sign=kind==="sin"&&n%4===3?-1:1;r=pa(r,sc(pp(a,n),cr(q(sign,fac(n)))));}return r;}
 let R=rho,E=eta;for(let i=0;i<6;i++){const s=series(E,"sin");[R,E]=[ps(R,s),ps(pa(E,series(R,"exp")),s)];}
 // W=rho+(-1+i sqrt(3))*eta/2, invert over Q(i sqrt(3)).
 const w=mon(1,0),wb=mon(0,1),rW=pa(mon(1,0,C(q(1,2),q(-1,6))),mon(0,1,C(q(1,2),q(1,6)))),eW=pa(mon(1,0,C(Z,q(-1,3))),mon(0,1,C(Z,q(1,3))));
 function subst(a,x,y){let r=new Map();for(const[k,v]of a){const[i,j]=ij(k);r=pa(r,sc(pm(pp(x,i),pp(y,j)),v));}return r;}
 const D=10n**40n;
 const ceildiv=(n,d)=>{if(n<0n||d<=0n)throw Error("ceil domain");return(n+d-1n)/d;};
 function isqrt(n){if(n<0n)throw Error("sqrt domain");if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
 function sqrtUp(a){const n=ceildiv(a[0]*D*D,a[1]),v=isqrt(n);return q(v*v===n?v:v+1n,D);}
 const sumAbs=p=>[...p.values()].reduce((s,c)=>add(s,sqrtUp(abs2(c))),Z);
 const nmax=18,U0=()=>Array(nmax+1).fill(Z),uadd=(a,b)=>a.map((v,i)=>add(v,b[i]));
 function umul(a,b){const r=U0();for(let i=0;i<=nmax;i++)for(let j=0;i+j<=nmax;j++)r[i+j]=add(r[i+j],mul(a[i],b[j]));return r;}
 const uscale=(a,b)=>a.map(v=>mul(v,b)),upow=(a,n)=>{let r=U0();r[0]=O;for(let i=0;i<n;i++)r=umul(r,a);return r;};
 function upsi(s){let r=s.slice();for(let n=2;n<=nmax;n++)r=uadd(r,uscale(upow(s,n),mul(q(n%2?2:1,fac(n)),pow(q(7,6),n))));return r;}
 let S=U0();S[1]=O;for(let j=0;j<6;j++)S=upsi(S);
 // Directed fixed-point evaluation of Psi, 40 terms; remaining exp+sinh
 // coefficients <=2 x^n/n!, x<=1, ratio <=1/42 after n=41.
 // Tail <=4*x^41/41!, using upward-rounded t41.
 const fixedUp=a=>ceildiv(a[0]*D,a[1]);
 function psiUp(s){const x=ceildiv(7n*s,6n);if(x>D)throw Error("Psi tail ratio assumption x<=1 failed");let t=D,out=s;for(let n=1;n<=41;n++){t=ceildiv(t*x,D*BigInt(n));if(n>=2&&n<=40)out+=BigInt(n%2?2:1)*t;}return out+4n*t;}
 function iterUp(r,n){let s=fixedUp(r),vals=[q(s,D)];for(let j=0;j<n;j++){s=psiUp(s);vals.push(q(s,D));}return vals;}

 const F=subst(pa(R,sc(E,C(q(-1,2),q(1,2)))),rW,eW);
 const jet=o=>new Map(Object.entries(o).map(([k,[a,b,d]])=>[ky(...k.split(',').map(Number)),C(q(a,d),q(b,d))]));
 const bar=p=>new Map([...p].map(([k,v])=>[ky(...ij(k).reverse()),cj(v)]));
 const h=jet(nf.h),J=jet(nf.J),P=new Map([...F].filter(([k])=>ij(k).reduce((a,b)=>a+b)<=6));
 N=36;
 const defect=ps(subst(P,h,bar(h)),subst(h,J,bar(J)));
 const sums=p=>Array.from({length:37},(_,i)=>sumAbs(homogeneous(p,i)));
 const poly=sums(defect),vec=sums(F),rad=sums(pa(ps(pm(J,bar(J)),mon(1,1)),mon(2,2)));
 const evalAt=(a,x,start=0,der=0)=>a.reduce((t,v,n)=>n<start||n<der?t:add(t,mul(mul(v,q(der?n:1)),pow(x,n-der))),Z);
 const tail=(x,n)=>sub(iterUp(x,6)[6],evalAt(S.slice(0,n),x));
 const checks={},rows=[];
 function test(k,b){checks[k]=b;if(!b)console.error(k);}
 const lt=(a,b)=>cmp(a,b)<0,le=(a,b)=>cmp(a,b)<=0;
 const up=x=>String(ceildiv(x[0]*1000000000n,x[1]))+'e-9';
 test("finite through six",poly.slice(0,7).every(x=>!x[0]));
 test("nonzero defect",cc(at(defect,0,7),C(q(31,9720),q(-77,19440))));
 test("radial through five",rad.slice(0,6).every(x=>!x[0]));
 [2079,1154,1763].forEach((v,i)=>test("F"+(7+i),lt(vec[i+7],q(v,1000))));
 const b=q(1,16),k10=div(tail(b,10),pow(b,10)),k19=div(tail(b,19),pow(b,19));
 test("raw tail",lt(k10,q(332000)));
 const coarse=[...vec.slice(0,10),...S.slice(10),k19];
 const raw=[...vec.slice(0,13),...S.slice(13),k19];
 const M=[Z,O,q(7,12),q(39,500),q(14,125),q(11,250),q(1,20)],B=q(368381,300000),inv=q(8,7);
 const j=sums(J);
 test("NF6 majorant",sums(h).slice(1,7).every((v,i)=>i===1?cc(at(h,0,2),C(q(1,24),q(-1,24)))&&cc(at(h,1,1),C(q(-1,3)))&&cc(at(h,2,0),C(q(-1,12),q(-1,12))):le(v,M[i+1])));
 test("tail split",S.slice(10,13).every((v,i)=>lt(vec[10+i],v)));
 test("tube",iterUp(q(1,25),5).every(x=>lt(mul(q(16,15),x),q(1,20))));
 for(const [d,cp,c7,cd] of [[20,17,100,1000],[40,16,30,250]]){
 const r=q(1,d),x=evalAt(M,r),dx=evalAt(M,r,1,1),y=evalAt(j,r),dy=evalAt(j,r,1,1);
 test(d+" domains",lt(x,b)&&lt(iterUp(x,6)[6],q(653,10000))&&lt(y,q(1,10)));
 test(d+" derivative tail ratio",lt(mul(q(20),x),mul(q(19),b)));
 const p=evalAt(poly,r,7),dp=evalAt(poly,r,7,1),v=evalAt(raw,x,7),dv=mul(dx,evalAt(raw,x,7,1));
 const err=mul(inv,add(p,v)),derr=mul(inv,add(add(dp,dv),mul(B,mul(err,dy))));
 const Cpoly=div(p,pow(r,7)),C7=div(err,pow(r,7)),CD=div(derr,pow(r,6));
 test(d+" poly",lt(Cpoly,q(cp)));test(d+" value",lt(C7,q(c7)));test(d+" derivative",lt(CD,q(cd)));
 const e=mul(q(c7),pow(r,7)),margin=div(add(evalAt(rad,r,6),mul(e,add(mul(q(2),y),e))),pow(r,4));
 test(d+" contraction",lt(margin,q(1,2))&&lt(mul(q(3,2),pow(r,2)),O));
 const old=mul(inv,add(p,evalAt(coarse,x,7)));
 test(d+" degree12 improvement",lt(err,old));
 test(d+" proposed value",lt(C7,d===20?q(7133,1000):q(6234,1000)));
 test(d+" proposed derivative",lt(CD,d===20?q(54234,1000):q(44342,1000)));
 rows.push({d,degree9C7:up(div(old,pow(r,7))),Cpoly:up(Cpoly),C7:up(C7),CD:up(CD),radial:up(margin)});
 }
 const out={checks,k10:up(k10),rows,pass:Object.values(checks).every(Boolean)};
 console.log(JSON.stringify(out));if(!out.pass)process.exitCode=1;
}
run();
