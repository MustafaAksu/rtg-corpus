// ATLAS SESSION / NONCANONICAL: independent-in-method local arithmetic reconstruction
// (not independent receiving review, not original P2-A certificate replay).
// Run: node g3b9_dyad_prim_ctr_session_check_20261213.js
"use strict";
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
 const N=7,ky=(i,j)=>i*8+j,ij=k=>[Math.floor(k/8),k%8];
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
 const delta=ps(pa(ps(pp(R,2),pm(R,E)),pp(E,2)),Q);
 const p5Expected=sc(pm(Q,pa(pa(sc(pp(eta,3),cr(q(5))),sc(pm(pp(eta,2),rho),cr(q(-43)))),pa(sc(pm(eta,pp(rho,2)),cr(q(4))),sc(pp(rho,3),cr(q(-5)))))),cr(q(1,24)));
 // W=rho+(-1+i sqrt(3))*eta/2, invert over Q(i sqrt(3)).
 const w=mon(1,0),wb=mon(0,1),rW=pa(mon(1,0,C(q(1,2),q(-1,6))),mon(0,1,C(q(1,2),q(1,6)))),eW=pa(mon(1,0,C(Z,q(-1,3))),mon(0,1,C(Z,q(1,3))));
 function subst(a,x,y){let r=new Map();for(const[k,v]of a){const[i,j]=ij(k);r=pa(r,sc(pm(pp(x,i),pp(y,j)),v));}return r;}
 const deltaW=subst(delta,rW,eW),qW=subst(Q,rW,eW);
 const P=[null,null,null,null,homogeneous(deltaW,4),homogeneous(deltaW,5),homogeneous(deltaW,6),homogeneous(deltaW,7)];
 const D=10n**40n;
 const ceildiv=(n,d)=>{if(n<0n||d<=0n)throw Error("ceil domain");return(n+d-1n)/d;};
 function isqrt(n){if(n<0n)throw Error("sqrt domain");if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
 function sqrtUp(a){const n=ceildiv(a[0]*D*D,a[1]),v=isqrt(n);return q(v*v===n?v:v+1n,D);}
 const sumAbs=p=>[...p.values()].reduce((s,c)=>add(s,sqrtUp(abs2(c))),Z);
 const bounds=[q(16931,10000),q(6671,5000),q(3567,1000)],sums=P.slice(5).map(sumAbs);
 // Exact nonnegative power-series coefficients of S6=Psi^6 to degree seven.
 const nmax=7,U0=()=>Array(nmax+1).fill(Z),uadd=(a,b)=>a.map((v,i)=>add(v,b[i]));
 function umul(a,b){const r=U0();for(let i=0;i<=nmax;i++)for(let j=0;i+j<=nmax;j++)r[i+j]=add(r[i+j],mul(a[i],b[j]));return r;}
 const uscale=(a,b)=>a.map(v=>mul(v,b)),upow=(a,n)=>{let r=U0();r[0]=O;for(let i=0;i<n;i++)r=umul(r,a);return r;};
 function upsi(s){let r=s.slice();for(let n=2;n<=nmax;n++)r=uadd(r,uscale(upow(s,n),mul(q(n%2?2:1,fac(n)),pow(q(7,6),n))));return r;}
 let S=U0();S[1]=O;for(let j=0;j<6;j++)S=upsi(S);const H=umul(S,S);
 // Directed fixed-point evaluation of Psi, 40 terms; remaining exp+sinh
 // coefficients <=2 x^n/n!, x<=1, ratio <=1/42 after n=41.
 // Tail <=4*x^41/41!, using upward-rounded t41.
 const fixedUp=a=>ceildiv(a[0]*D,a[1]);
 function psiUp(s){const x=ceildiv(7n*s,6n);if(x>D)throw Error("Psi tail ratio assumption x<=1 failed");let t=D,out=s;for(let n=1;n<=41;n++){t=ceildiv(t*x,D*BigInt(n));if(n>=2&&n<=40)out+=BigInt(n%2?2:1)*t;}return out+4n*t;}
 function iterUp(r,n){let s=fixedUp(r),vals=[q(s,D)];for(let j=0;j<n;j++){s=psiUp(s);vals.push(q(s,D));}return vals;}
 const r=q(1,20),s6=iterUp(r,6)[6],low=H.reduce((t,v,n)=>add(t,mul(v,pow(r,n))),Z),K8=div(sub(mul(s6,s6),low),pow(r,8));
 const r0=q(1,25),tube=iterUp(r0,5),C6=add(add(bounds[1],mul(bounds[2],r)),mul(q(42355),pow(r,2)));
 const rawLhs=add(mul(bounds[0],r),mul(C6,pow(r,2))),roundedLhs=add(mul(bounds[0],r),mul(q(108),pow(r,2)));
 const seed=add(sub(pow(q(1,100),2),mul(q(1,100),q(1,250))),pow(q(1,250),2));
 const gates={};
 const check=(name,v)=>{gates[name]=!!v;};
 check("local_return_linear_identity",same(homogeneous(R,1),rho)&&same(homogeneous(E,1),eta));
 check("quadratic_vector_term_vanishes",homogeneous(R,2).size===0&&homogeneous(E,2).size===0);
 check("radial_degrees_0_to_3_zero",[0,1,2,3].every(d=>!homogeneous(delta,d).size));
 check("degree4_minus_Q_squared",same(homogeneous(delta,4),pn(pp(Q,2))));
 check("degree5_exact_owner_polynomial",same(homogeneous(delta,5),p5Expected));
 check("W_frame_Q_exact",same(qW,pm(w,wb)));
 check("degree4_W_minus_W2Wbar2",same(P[4],mon(2,2,cr(q(-1)))));
 check("degree6_angular_mean_47_over_54",cc(at(P[6],3,3),cr(q(47,54))));
 check("radial_coefficients_conjugate_symmetric",P.slice(4).every(p=>[...p].every(([k,v])=>{const[i,j]=ij(k);return cc(v,cj(at(p,j,i)));})));
 check("a_majorizes_coordinate_linear_coefficients",cmp(pow(q(7,6),2),q(4,3))>0);
 for(let i=0;i<3;i++)check("P"+(i+5)+"_modulus_sum_ceiling",cmp(sums[i],bounds[i])<0);
 check("majorant_coefficients_nonnegative",H.every(v=>cmp(v,Z)>=0)&&cmp(H[2],O)===0);
 check("directed_K8_less_than_42355",cmp(K8,Z)>0&&cmp(K8,q(42355))<0);
 check("C6_from_signed_jet_tail_equals_10740005_over_100000",cmp(C6,q(10740005,100000))===0&&cmp(C6,q(108))<0);
 check("exact_contraction_margin",cmp(rawLhs,q(2825241,8000000))===0&&cmp(rawLhs,q(1,2))<0);
 check("rounded_C6_contraction_margin",cmp(roundedLhs,q(1,2))<0);
 check("lower_bound_positive_on_punctured_domain",cmp(sub(O,mul(q(3,2),pow(r,2))),Z)>0);
 check("tube_five_intermediate_steps",tube.every(v=>cmp(v,q(47,1000))<0));
 check("tube_inside_ctr_radius",cmp(pow(q(47,1000),2),pow(r,2))<0);
 check("tube_Q_bound_exact",cmp(pow(q(47,1000),2),q(2209,1000000))===0);
 check("NUMGEN_seed_exact_and_admitted",cmp(seed,q(19,250000))===0&&cmp(seed,pow(r0,2))<0&&cmp(div(pow(r0,2),seed),q(400,19))===0);
 check("NUMGEN_tube_inside_P3_box",cmp(mul(q(2),q(2209,1000000)),pow(q(665,10000),2))<0&&cmp(q(665,10000),q(1,10))<0);
 check("negative_perturbed_P5_rejected",!same(homogeneous(delta,5),pa(p5Expected,mon(5,0,cr(q(1,24))))));
 check("negative_reduced_C6_107_rejected_by_ceiling",cmp(C6,q(107))>0);
 check("negative_overwide_base_at_ctr_radius_rejected_by_tube",iterUp(r,5).some(v=>cmp(v,q(47,1000))>=0));
 function dec(a,places=12){const f=10n**BigInt(places),n=ceildiv(a[0]*f,a[1]);return (n/f)+"."+(n%f).toString().padStart(places,"0");}
 const report={engine:"BigInt Q(i sqrt(3)) degree7; nonnegative exact series plus directed 40-decimal fixed-point Psi evaluation",scope:"selected p=6,K=1 primitive map; new local reconstruction, not historical replay, independent receiving review or an optimality claim",checks:Object.keys(gates).length,pass:Object.values(gates).filter(Boolean).length,gates,radial_W:P.slice(4).map(pdata),modulus_sums_up:sums.map(v=>({rational:str(v),decimal_up:dec(v)})),majorant_radial_degree_le7:H.map(str),K8_upper:{rational:str(K8),decimal_up:dec(K8)},C6_upper:str(C6),contraction_lhs:str(rawLhs),rounded_lhs:str(roundedLhs),tube_upper:tube.map(v=>({rational:str(v),decimal_up:dec(v)})),seed:str(seed)};
 if(report.pass!==report.checks)throw Error(JSON.stringify(report));
 return report;
}
console.log(JSON.stringify(run(),null,2));
