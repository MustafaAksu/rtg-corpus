// [SESSION] Post-hoc integer budget audit of the accepted 55-row K5 ledger.
// Usage: node audit_k5_radius_budget.mjs <path-to-rtg-corpus>
// This reads only the two exact pinned objects. No map evaluation or exclusion.
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
const base="261592ef04d13fa2c48a87ce37eeedb3fab2b457";
const ledgerPath="evidence/dyad/open20-an/cpp-review/jet2-k5-sample-v1/owner-run-cld/sample_ledger.tsv";
const selectionPath="evidence/dyad/open20-an/cpp-review/jet2-k5-sample-v1/selection.tsv";
const pins={"ledger":"1d5a2edb0d6d86524dee4f838486f562ca11bc05093a027447da3921abfdf998","selection":"146b2f1611b9aed80d81fac0564b7af031d87f075c1664aa5b91cf99b6dde9ad"};
function audit(ledger, selection) {
 const need=(x,msg)=>{if(!x)throw Error(msg)};
 const S=1n<<256n, cd=(a,b)=>{need(a>=0n&&b>0n,"ceiling domain");return (a+b-1n)/b}, min=(a,b)=>a<b?a:b;
 const read=(raw,head,sep)=>{const a=raw.split("\n");need(a.pop()===""&&a.shift()===head,"header or newline");const h=head.split(sep);return a.map(l=>{const t=l.split(sep);need(t.length===h.length,"row grammar");return Object.fromEntries(h.map((k,i)=>[k,t[i]]))})};
 const rows=read(ledger,"box source_id k status r D_old delta H D_jet D_used M lb err R_old R_new H_re_lo H_re_hi H_im_lo H_im_hi old_high new_high"," ");
 const sel=read(selection,"sample_index\tfrontier_index\tsource_id\tlabels","\t");
 need(rows.length===55&&sel.length===55&&new Set(rows.map(r=>r.source_id)).size===55,"coverage");
 const fr=(n,d)=>({n,d}),cmp=(a,b)=>a.n*b.d<b.n*a.d?-1:a.n*b.d>b.n*a.d?1:0;
 const calc=rows.map((r,i)=>{
  need(r.box===String(i)&&r.k==="5"&&r.status==="JET_VALID"&&sel[i].sample_index===String(i)&&sel[i].source_id===r.source_id,"row identity "+i);
  const v=k=>{need(/^\d+$/.test(r[k]),"integer "+k);return BigInt(r[k])};
  let rad=v("r"),D=v("D_used"),H=v("H"),delta=v("delta"),M=v("M"),lb=v("lb"),err=v("err"),R=v("R_new"),old=v("D_old");
  need(rad>0n&&M>0n&&lb>0n&&R>0n,"positive contract");
  need(v("D_jet")===delta+cd(rad*H,S)&&D===min(old,v("D_jet")),"jet identity "+i);
  const Dr=cd(D*rad,S),Drold=cd(old*rad,S);
  need(R===err+cd((M+Dr)*S,lb)&&v("R_old")===err+cd((M+Drold)*S,lb),"radius identity "+i);
  need(r.old_high==="1"&&r.new_high==="0"&&2n*Drold>M&&2n*Dr<=M,"dominance "+i);
  const floor=err+cd(M*S,lb),E=cd(delta*rad,S)+cd(H*rad*rad,2n*S*S),rt=err+cd((M+min(Dr,E))*S,lb);
  need(floor<=rt&&rt<=R,"monotone budget "+i);
  return {i,id:r.source_id,core:sel[i].labels.split(",").some(s=>s.startsWith("R")),stress:sel[i].labels.split(",").some(s=>s.startsWith("STRESS_")),Dr_over_M:fr(Dr,M),max_D_only_gain:fr(R-floor,R),taylor_half_gain:fr(R-rt,R),floor_radius:fr(floor,S),tube_M:fr(M,S),slope_Linf_lower:fr(lb,S),radius_over_box:fr(R,rad)};
 });
 const core=calc.filter(r=>r.core),stress=calc.filter(r=>r.stress);need(core.length===48&&stress.length===7&&calc.every(r=>r.core!==r.stress),"group partition");
 function range(rr,k){const s=rr.slice().sort((a,b)=>cmp(a[k],b[k])||a.i-b.i);const end=r=>({row:r.i,source_id:r.id,num:String(r[k].n),den:String(r[k].d),decimal_display:Number(r[k].n)/Number(r[k].d)});return {min:end(s[0]),max:end(s.at(-1))}}
 const groups={};for(const [g,rr] of Object.entries({all:calc,core48:core,stress7:stress})){groups[g]={n:rr.length};for(const k of ["Dr_over_M","max_D_only_gain","taylor_half_gain","floor_radius","tube_M","slope_Linf_lower","radius_over_box"])groups[g][k]=range(rr,k)}
 const gates={all55_D_only_gain_strictly_below_one_percent:calc.every(r=>100n*r.max_D_only_gain.n<r.max_D_only_gain.d),all55_taylor_half_gain_strictly_below_half_percent:calc.every(r=>200n*r.taylor_half_gain.n<r.taylor_half_gain.d)};
 need(Object.values(gates).every(Boolean),"budget gate");return {scope:"SESSION_ONLY_POSTHOC_INTEGER_BUDGET_NO_DYNAMICS_NO_EXCLUSIONS",validated_rows:55,gates,groups};
}
if (process.argv.length!==3) throw Error('usage: node audit_k5_radius_budget.mjs REPO');
const repo=process.argv[2];
const get=(p,h)=>{const b=execFileSync('git',['-C',repo,'show',base+':'+p]);if(createHash('sha256').update(b).digest('hex')!==h)throw Error('input hash '+p);return b.toString('ascii')};
console.log(JSON.stringify(audit(get(ledgerPath,pins.ledger),get(selectionPath,pins.selection)),null,2));
