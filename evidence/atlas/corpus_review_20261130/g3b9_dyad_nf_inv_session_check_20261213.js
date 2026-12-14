// SESSION G3-B9.11b.21. Run with Node beside the pinned NF6 reconstruction.
const fs=require("node:fs"), crypto=require("node:crypto");
const bytes=fs.readFileSync(__dirname+"/g3b9_dyad_nf6_session_check_20261212.js");
if(crypto.createHash("sha1").update("blob "+bytes.length+"\0").update(bytes).digest("hex")!=="8e9766fea1c48ad15e35da5527421646b3b3353d") throw Error("NF6 input");
const nf=JSON.parse(require("node:child_process").execFileSync(process.execPath,[__dirname+"/g3b9_dyad_nf6_session_check_20261212.js"],{encoding:"utf8"}));
function check(nf){
const checks={nf6:nf.pass,chart:Object.keys(nf.h).length===23&&nf.h["1,0"].join()==="1,0,1"};
const D=10n**18n,U=Array(7).fill(0n);
let quad=0n;
for(const [k,v] of Object.entries(nf.h)){
 const n=k.split(",").map(Number).reduce((a,b)=>a+b),[a,b,d]=v.map(BigInt);
 if(n===1)continue;
 const x=a*a+3n*b*b;
 let lo=0n,hi=D;
 if(d<=0n||x>d*d)throw Error(k);
 while(hi-lo>1n){let m=(hi+lo)/2n;if(m*m*d*d>=x*D*D)hi=m;else lo=m;}
 U[n]+=hi;
 if(n===2){let t=1n;while(t*t<x)t++;if(t*t!==x||12n*t%d)throw Error(k);quad+=12n*t/d;}
}
checks.quadratic=quad===7n;
const C=[0n,0n,1750n,234n,336n,132n,150n]; // denominator 3000
let M=0n,K=0n,B=0n;
for(let n=2;n<=6;n++){
 if(n>2)checks["degree"+n]=3000n*U[n]<=D*C[n];
 let v=C[n]*10n**BigInt(6-n);
 M+=v;K+=10n*BigInt(n)*v;B+=100n*BigInt(n*(n-1))*v;
}
const L=3000000000n;
Object.assign(checks,{slope:K===358439000n&&8n*K<L,curvature:B===3683810000n,
cover:100n*M<L,distortion:160n*M<L,inverse:7n*L<8n*(L-K),inverseDeviation:7n*K<L-K,
squares:15**2===225&&17**2===289&&16**2===256,
entry:225*625===140625&&256*400<140625,
cover094:1000n*M<6n*L,reject095ByThisTest:1000n*M>5n*L,rejectSmallerSlope:10n*K>L});
return {checks,pass:Object.values(checks).every(Boolean),upperScaled1e18Degrees3to6:U.slice(3).map(String),numeratorsOver3e9:[M,K,B].map(String)};
}
const out=check(nf);
console.log(JSON.stringify(out,null,2));
if(!out.pass) process.exitCode=1;
