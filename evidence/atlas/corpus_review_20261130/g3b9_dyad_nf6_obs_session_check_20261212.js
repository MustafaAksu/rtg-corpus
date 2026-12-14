// New SESSION calculation: G3-B9.11b.18; exact Q(i sqrt(3)), degree <= 5.
const runNF6OBS = function runNF6OBS(){
  function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
  function c(a=0n,b=0n,d=1n){a=BigInt(a);b=BigInt(b);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){a=-a;b=-b;d=-d}const g=gcd(gcd(a,b),d);return [a/g,b/g,d/g]}
  const zero=c(),one=c(1),chi=c(0,1),lam=c(1,1,2),om=c(-1,1,2),is0=x=>x[0]===0n&&x[1]===0n;
  const plus=(x,y)=>c(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]),neg=x=>c(-x[0],-x[1],x[2]),minus=(x,y)=>plus(x,neg(y)),conj=x=>c(x[0],-x[1],x[2]),times=(x,y)=>c(x[0]*y[0]-3n*x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]),inv=x=>c(x[0]*x[2],-x[1]*x[2],x[0]**2n+3n*x[1]**2n),div=(x,y)=>times(x,inv(y)),eq=(x,y)=>is0(minus(x,y));
  const D=5,z={"1,0":one},zb={"0,1":one};
  const ij=k=>k.split(",").map(Number),deg=k=>ij(k).reduce((a,b)=>a+b,0);
  const clean=p=>Object.fromEntries(Object.entries(p).filter(([,v])=>!is0(v)));
  function add(...ps){let r={};for(const p of ps)for(const[k,v]of Object.entries(p))r[k]=plus(r[k]??zero,v);return clean(r)}
  const scale=(p,a)=>clean(Object.fromEntries(Object.entries(p).map(([k,v])=>[k,times(v,a)]))),sub=(p,q)=>add(p,scale(q,c(-1)));
  function mul(p,q,d=D){let r={};for(const[k,u]of Object.entries(p))for(const[l,v]of Object.entries(q)){const[a,b]=ij(k),[e,f]=ij(l);if(a+b+e+f<=d){const m=`${a+e},${b+f}`;r[m]=plus(r[m]??zero,times(u,v))}}return clean(r)}
  function ppow(p,n,d=D){let r={"0,0":one};for(let i=0;i<n;i++)r=mul(r,p,d);return r}
  const bar=p=>Object.fromEntries(Object.entries(p).map(([k,v])=>{const[a,b]=ij(k);return [`${b},${a}`,conj(v)]}));
  function compose(p,q,d=D){let r={};const powers=Array.from({length:d+1},(_,n)=>ppow(q,n,d)),bp=Array.from({length:d+1},(_,n)=>ppow(bar(q),n,d));for(const[k,v]of Object.entries(p)){const[a,b]=ij(k);if(a+b<=d)r=add(r,scale(mul(powers[a],bp[b],d),v))}return r}
  const homogeneous=(p,d)=>Object.fromEntries(Object.entries(p).filter(([k])=>deg(k)===d)), peq=(p,q)=>Object.keys(sub(p,q)).length===0;
  function derivative(p,k){let r={};for(const[t,v]of Object.entries(p)){let a=ij(t);if(a[k]){const n=a[k]--;r[a.join(",")]=times(c(n),v)}}return clean(r)}
  const applyD=(p,q)=>add(mul(derivative(p,0),q),mul(derivative(p,1),bar(q)));
  const get=(p,k)=>p[k]??zero;
  const ser=p=>Object.fromEntries(Object.entries(p).map(([k,v])=>[k,v.map(String)]));
  // T in the declared p=6,K=1 W frame, degree <=5.
  let eta=scale(sub(zb,z),c(0,1,3)),rho=scale(add(z,zb,eta),c(1,0,2)),sin={},ex={},fac=1n;
  for(let k=1;k<=D;k++){fac*=BigInt(k);ex=add(ex,scale(ppow(rho,k),c(1,0,fac)));if(k%2)sin=add(sin,scale(ppow(eta,k),c(k%4===1?1:-1,0,fac)))}
  const f=add(sub(rho,sin),scale(add(eta,ex,negPoly(sin)),om));
  function negPoly(p){return scale(p,c(-1))}
  let F=z;for(let i=0;i<6;i++)F=compose(f,F);
  const C3=homogeneous(F,3),mu=c(-3,-4,6);
  const h2={"2,0":c(-1,-1,12),"1,1":c(-1,0,3),"0,2":c(1,-1,24)},H2=add(z,h2);
  // Solve the conjugated jet from H G = F H by homogeneous recursion.
  function conjugated(p,H){let G=z;const target=compose(p,H);for(let d=2;d<=D;d++)G=add(G,homogeneous(sub(target,compose(H,G)),d));return {G,zero:peq(compose(H,G),target)}}
  const {G,zero:postIdentity}=conjugated(F,H2);
  const raw05=get(F,"0,5"),post05=get(G,"0,5"),gap=minus(raw05,post05);
  // Rank of the real-linear map h2 -> degree-4 correction DC3 h2 - Dh2 C3.
  const cols=[];for(const k of ["2,0","1,1","0,2"])for(const unit of [one,chi]){const H={[k]:unit},delta=sub(applyD(C3,H),applyD(H,C3)),v=[];for(let a=0;a<=4;a++){const u=get(delta,`${a},${4-a}`);v.push(c(u[0],0,u[2]),c(u[1],0,u[2]))}cols.push(v)}
  const matrix=Array.from({length:10},(_,i)=>cols.map(v=>v[i]));let rank=0;
  for(let j=0;j<6;j++){const k=matrix.findIndex((r,i)=>i>=rank&&!is0(r[j]));if(k<0)continue;[matrix[k],matrix[rank]]=[matrix[rank],matrix[k]];const row=matrix[rank].map(v=>div(v,matrix[rank][j]));matrix[rank]=row;for(let i=rank+1;i<10;i++){const u=matrix[i][j];matrix[i]=matrix[i].map((v,t)=>minus(v,times(u,row[t])))}rank++}
  const directions=[];
  for(let a=0;a<=3;a++)for(const [unit,name]of [[one,"1"],[chi,"i*sqrt(3)"]]){const C={[`${a},${3-a}`]:unit},K=add(z,C),r=conjugated(G,K),bracket=sub(applyD(C3,C),applyD(C,C3));directions.push({a,b:3-a,unit:name,identity:r.zero,quinticBracket:peq(homogeneous(sub(r.G,G),5),bracket),quarticStillZero:Object.keys(homogeneous(r.G,4)).length===0,slotUnchanged:eq(get(r.G,"0,5"),post05),bracketSlotZero:is0(get(bracket,"0,5"))})}
  const mixed=add(z,{"3,0":c(2,1,3),"0,3":c(-1,4,7),"1,2":c(3,-2,5),"2,1":c(2,3,7),"0,4":c(1,1,2),"5,0":c(4,-3,11)}),mixedResult=conjugated(G,mixed);
  const changed=add(G,{"0,5":gap});
  const checks={linear:peq(homogeneous(f,1),scale(z,lam)),returnLinear:peq(homogeneous(F,1),z),quadraticZero:Object.keys(homogeneous(F,2)).length===0,cubic:peq(C3,{"2,1":mu}),rawQuarticNonzero:Object.keys(homogeneous(F,4)).length>0,raw05:eq(raw05,c(-183,-43,6480)),postIdentity,postQuarticZero:Object.keys(homogeneous(G,4)).length===0,quarticCorrection:peq(add(homogeneous(F,4),sub(applyD(C3,h2),applyD(h2,C3))),{}),quarticRank:rank===6,post05:eq(post05,c(-147,-307,25920)),gap:eq(gap,c(-13,3,576)),gapNonzero:!is0(gap),eightDirections:directions.length===8&&directions.every(x=>x.identity&&x.quinticBracket&&x.quarticStillZero&&x.slotUnchanged&&x.bracketSlotZero),mixedHigherControl:mixedResult.zero&&eq(get(mixedResult.G,"0,5"),post05),negativeControl:!peq(compose(H2,changed),compose(F,H2))};
  return {checks,pass:Object.values(checks).every(Boolean),rank,directions,representation:"[a,b,d] = (a+b*i*sqrt(3))/d",raw05:raw05.map(String),post05:post05.map(String),gap:gap.map(String),rawQuartic:ser(homogeneous(F,4)),postQuintic:ser(homogeneous(G,5)),postCubic:ser(homogeneous(G,3)),mixedControl:{slot:get(mixedResult.G,"0,5").map(String),identity:mixedResult.zero}};
};
const result = runNF6OBS();
console.log(JSON.stringify(result,null,2));
if (!result.pass) process.exitCode = 1;
