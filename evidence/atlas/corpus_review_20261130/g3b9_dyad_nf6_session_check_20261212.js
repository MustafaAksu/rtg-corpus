// New SESSION calculation: G3-B9.11b.17; exact Q(i sqrt(3)), degree <= 6.
const runNF6 = function runNF6(){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
  function c(a=0n,b=0n,d=1n){a=BigInt(a);b=BigInt(b);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){a=-a;b=-b;d=-d}const g=gcd(gcd(a,b),d);return [a/g,b/g,d/g]}
  const zero=c(),one=c(1),chi=c(0,1),lam=c(1,1,2),om=c(-1,1,2),is0=x=>x[0]===0n&&x[1]===0n;
  const plus=(x,y)=>c(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]),neg=x=>c(-x[0],-x[1],x[2]),minus=(x,y)=>plus(x,neg(y)),conj=x=>c(x[0],-x[1],x[2]),times=(x,y)=>c(x[0]*y[0]-3n*x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]),inv=x=>c(x[0]*x[2],-x[1]*x[2],x[0]**2n+3n*x[1]**2n),div=(x,y)=>times(x,inv(y)),eq=(x,y)=>is0(minus(x,y));
  function cpow(a,n){let r=one;for(let i=0;i<n;i++)r=times(r,a);return r}
  const D=6,z={"1,0":one},zb={"0,1":one};
  const ij=k=>k.split(",").map(Number),deg=k=>ij(k).reduce((a,b)=>a+b,0);
  function clean(p){return Object.fromEntries(Object.entries(p).filter(([,v])=>!is0(v)))}
  function add(...ps){let r={};for(const p of ps)for(const[k,v]of Object.entries(p))r[k]=plus(r[k]??zero,v);return clean(r)}
  const scale=(p,a)=>clean(Object.fromEntries(Object.entries(p).map(([k,v])=>[k,times(v,a)]))),sub=(p,q)=>add(p,scale(q,c(-1)));
  function mul(p,q,d=D){let r={};for(const[k,u]of Object.entries(p))for(const[l,v]of Object.entries(q)){const[a,b]=ij(k),[e,f]=ij(l);if(a+b+e+f<=d){const m=`${a+e},${b+f}`;r[m]=plus(r[m]??zero,times(u,v))}}return clean(r)}
  function ppow(p,n,d=D){let r={"0,0":one};for(let i=0;i<n;i++)r=mul(r,p,d);return r}
  const bar=p=>Object.fromEntries(Object.entries(p).map(([k,v])=>{const[a,b]=ij(k);return [`${b},${a}`,conj(v)]}));
  function compose(p,q,d=D){let r={};const powers=Array.from({length:d+1},(_,n)=>ppow(q,n,d)),bp=Array.from({length:d+1},(_,n)=>ppow(bar(q),n,d));for(const[k,v]of Object.entries(p)){const[a,b]=ij(k);if(a+b<=d)r=add(r,scale(mul(powers[a],bp[b],d),v))}return r}
  const homogeneous=(p,d)=>Object.fromEntries(Object.entries(p).filter(([k])=>deg(k)===d)), peq=(p,q)=>Object.keys(sub(p,q)).length===0;
  let eta=scale(sub(zb,z),c(0,1,3)),rho=scale(add(z,zb,eta),c(1,0,2)),sin={},ex={},fac=1n;
  for(let k=1;k<=D;k++){fac*=BigInt(k);ex=add(ex,scale(ppow(rho,k),c(1,0,fac)));if(k%2)sin=add(sin,scale(ppow(eta,k),c(k%4===1?1:-1,0,fac)))}
  const f=add(sub(rho,sin),scale(add(eta,ex,scale(sin,c(-1))),om));
  let h={...z},n=scale(z,lam);let perDegree=[];
  for(let d=2;d<=6;d++){
    const defect=homogeneous(sub(compose(f,h),compose(h,n)),d);
    for(let a=0;a<=d;a++){const b=d-a,key=`${a},${b}`,v=defect[key]??zero,delta=minus(lam,times(cpow(lam,a),cpow(conj(lam),b)));if(is0(delta)){if(!is0(v))n[key]=v}else if(!is0(v))h[key]=div(neg(v),delta)}
    const res=sub(compose(f,h),compose(h,n));perDegree.push({degree:d,zero:Object.keys(res).every(k=>deg(k)>d)});
  }
  let raw=z,J=z;for(let i=0;i<6;i++){raw=compose(f,raw);J=compose(n,J)}
  const h2={"2,0":c(-1,-1,12),"1,1":c(-1,0,3),"0,2":c(1,-1,24)},nExpected={"1,0":lam,"2,1":c(9,-7,72),"3,2":c(-45,23,3888),"0,5":c(387,-227,155520)},JExpected={"1,0":one,"2,1":c(-3,-4,6),"3,2":c(-291,788,1296),"0,5":c(-147,-307,25920)};
  const tr=p=>Object.fromEntries(Object.entries(p).map(([k,v])=>[k,v.map(String)]));
  const noResH=Object.keys(h).every(k=>{const[a,b]=ij(k);return deg(k)===1||(a-b-1)%6!==0}),onlyResN=Object.keys(n).every(k=>{const[a,b]=ij(k);return (a-b-1)%6===0});
  const h2map=add(z,h2),r3=add(z,homogeneous(raw,3));
  function quarticDefect(q){return homogeneous(sub(compose(raw,q,4),compose(q,r3,4)),4)}
  const baseline=quarticDefect(z);
  const cols=[];for(const k of ["2,0","1,1","0,2"])for(const unit of [one,chi]){
    const delta=sub(quarticDefect(add(z,{[k]:unit})),baseline),v=[];
    for(let a=0;a<=4;a++){const u=delta[`${a},${4-a}`]??zero;v.push(c(u[0],0,u[2]),c(u[1],0,u[2]))}cols.push(v)
  }
  const matrix=Array.from({length:10},(_,i)=>cols.map(v=>v[i]));let rank=0;
  for(let j=0;j<6;j++){const k=matrix.findIndex((r,i)=>i>=rank&&!is0(r[j]));if(k<0)continue;[matrix[k],matrix[rank]]=[matrix[rank],matrix[k]];const row=matrix[rank].map(v=>div(v,matrix[rank][j]));matrix[rank]=row;for(let i=rank+1;i<10;i++){const u=matrix[i][j];matrix[i]=matrix[i].map((v,t)=>minus(v,times(u,row[t])))}rank++}
  const tampered=add(h,{"2,0":c(1,0,100)});
  const checks={linear:peq(homogeneous(f,1),scale(z,lam)),stepwise:perDegree.every(x=>x.zero),h2:peq(homogeneous(h,2),h2),h3Support:Object.keys(homogeneous(h,3)).sort().join(";")==="0,3;1,2;3,0",hCount:Object.keys(h).length===23,zeroResonantH:noResH,resonantN:onlyResN,nTable:peq(n,nExpected),JTable:peq(J,JExpected),oneStep:peq(compose(f,h),compose(h,n)),sixStep:peq(compose(raw,h),compose(h,J)),quarticRemoved:Object.keys(quarticDefect(h2map)).length===0,quarticRank:rank===6,rawQuarticNonzero:Object.keys(homogeneous(raw,4)).length>0,transport:eq(plus(c(3n*n["3,2"][0],0,n["3,2"][2]),c(9n*n["3,2"][1],0,n["3,2"][2])),c(1,0,54)),negativeControl:!peq(compose(f,tampered),compose(tampered,n))};
  return {checks,pass:Object.values(checks).every(Boolean),perDegree,rank,representation:"triples [a,b,d] represent (a+b*i*sqrt(3))/d",h:tr(h),n:tr(n),J:tr(J),hCounts:Array.from({length:6},(_,i)=>Object.keys(homogeneous(h,i+1)).length),rawQuartic:tr(homogeneous(raw,4))};
};
const result = runNF6();
console.log(JSON.stringify(result,null,2));
if (!result.pass) process.exitCode = 1;
