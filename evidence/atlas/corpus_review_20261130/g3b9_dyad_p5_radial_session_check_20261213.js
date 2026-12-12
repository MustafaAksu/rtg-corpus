"use strict";
// ATLAS SESSION / NONCANONICAL: G3-B9.11b.19, GPTATLASOWN09, 2026-12-13.
// Run: node g3b9_dyad_p5_radial_session_check_20261213.js
function run() {
  const N=5, abs=a=>a<0n?-a:a;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a||1n}
  function frac(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]}
  const addq=(a,b)=>frac(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const mulq=(a,b)=>frac(a[0]*b[0],a[1]*b[1]);
  const key=(i,j)=>`${i},${j}`, idx=k=>k.split(",").map(Number);
  function put(p,k,c){const a=addq(p.get(k)||frac(0),c);if(a[0])p.set(k,a);else p.delete(k)}
  function mono(i,j,n=1,d=1){const p=new Map();if(i+j<=N)put(p,key(i,j),frac(n,d));return p}
  function sum(...ps){const a=new Map();for(const p of ps)for(const [k,c] of p)put(a,k,c);return a}
  function scale(p,n,d=1){const a=new Map();for(const [k,c] of p)put(a,k,mulq(c,frac(n,d)));return a}
  function prod(a,b){const p=new Map();for(const [ka,ca] of a)for(const [kb,cb] of b){const [i,j]=idx(ka),[u,v]=idx(kb);if(i+j+u+v<=N)put(p,key(i+u,j+v),mulq(ca,cb))}return p}
  function pow(a,n){let p=mono(0,0);for(let i=0;i<n;i++)p=prod(p,a);return p}
  const neg=p=>scale(p,-1), sub=(a,b)=>sum(a,neg(b)), equal=(a,b)=>sub(a,b).size===0;
  const hom=(p,d)=>new Map([...p].filter(([k])=>idx(k).reduce((a,b)=>a+b,0)===d));
  const q=(r,e)=>sum(pow(r,2),neg(prod(r,e)),pow(e,2));
  function step(r,e){const sin=sum(e,scale(pow(e,3),-1,6),scale(pow(e,5),1,120));const expm1=sum(r,scale(pow(r,2),1,2),scale(pow(r,3),1,6),scale(pow(r,4),1,24),scale(pow(r,5),1,120));return [sub(r,sin),sum(e,expm1,neg(sin))]}
  const r=mono(1,0),e=mono(0,1),Q=q(r,e);
  let R=r,E=e;for(let i=0;i<6;i++)[R,E]=step(R,E);
  const delta=sub(q(R,E),Q);
  const cub=sum(mono(0,3,5),mono(1,2,-43),mono(2,1,4),mono(3,0,-5));
  const P5=scale(prod(Q,cub),1,24), P4=neg(pow(Q,2));
  const refR4=scale(sum(mono(0,4,25),mono(1,3,-48),mono(2,2,48),mono(3,1,-32),mono(4,0,15)),-1,24);
  const refE4=scale(sum(mono(0,4,10),mono(1,3,-20),mono(2,2,36),mono(3,1,-20),mono(4,0,25)),-1,24);
  // An additional identity: since the vector return starts at degree three,
  // radial degree five is exactly grad Q dot the quartic vector term.
  const gradR=sum(scale(r,2),neg(e)),gradE=sum(scale(e,2),neg(r));
  const gradP5=sum(prod(gradR,hom(R,4)),prod(gradE,hom(E,4)));
  const c=(p,i,j)=>p.get(key(i,j))||frac(0);
  const sameq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const gates={
    origin_fixed:hom(R,0).size===0&&hom(E,0).size===0,
    return_linear_identity:equal(hom(R,1),r)&&equal(hom(E,1),e),
    vector_quadratic_zero:hom(R,2).size===0&&hom(E,2).size===0,
    radial_degrees_0_to_3_zero:[0,1,2,3].every(d=>hom(delta,d).size===0),
    radial_degree4_exact:equal(hom(delta,4),P4),
    radial_degree5_exact:equal(hom(delta,5),P5),
    full_radial_jet_exact:equal(delta,sum(P4,P5)),
    numgen_quartic_vector_exact:equal(hom(R,4),refR4)&&equal(hom(E,4),refE4),
    grad_Q_quartic_identity:equal(gradP5,P5),
    positive_ray_coefficient:sameq(c(P5,5,0),frac(-5,24)),
    opposite_ray_sign:sameq(mulq(c(P5,5,0),frac(-1)),frac(5,24)),
    perturbed_reference_rejected:!equal(hom(delta,5),sum(P5,scale(prod(Q,mono(0,3)),1,24)))
  };
  const display=p=>[...p.entries()].sort((a,b)=>{const [i,j]=idx(a[0]),[u,v]=idx(b[0]);return i+j-u-v||u-i}).map(([k,c])=>({powers:idx(k),coefficient:`${c[0]}/${c[1]}`}));
  const result={engine:"ECMAScript BigInt exact rational, total degree <=5",gates,checks:Object.keys(gates).length,pass:Object.values(gates).filter(Boolean).length,radial4:display(hom(delta,4)),radial5:display(hom(delta,5)),vector4_rho:display(hom(R,4)),vector4_eta:display(hom(E,4)),scope:"finite Taylor jet of selected p=6 K=1 map; no numerical sampling, no analytic tail or contraction bound"};
  if(result.pass!==result.checks)throw Error(JSON.stringify(result));
  return result;
}
console.log(JSON.stringify(run(), null, 2));
