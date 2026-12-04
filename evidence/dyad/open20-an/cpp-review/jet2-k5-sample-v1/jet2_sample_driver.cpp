// [SESSION] K5 sample diagnostic only. jet2_library.cpp is generated from
// the SHA-pinned four-box source by removing main and restricting its parser.
#include "jet2_library.cpp"

namespace k5sample {
using namespace jet2;
constexpr int K=5;
void prefix(size_t i,const Box&b,const char* status,const Disk&di){
    std::cout<<i<<' '<<b.id<<' '<<K<<' '<<status<<' '<<di.r;
}
void missing(size_t i,const Box&b,const Disk&di){
    prefix(i,b,"OLD_DOMAIN",di);
    for(int j=0;j<16;++j)std::cout<<" NA";
    std::cout<<'\n';
}
int measure(size_t i,const Box&b,const Data&data,const f1::ForwardTube&tube){
    const Disk di=ce::ball(b.box);
    try{
        const State old=old_iter(tube.at_start(),di,data.phi,K);
        const State point=old_iter(tube.at_start(),Disk(di.c,0),data.phi,K);
        const C slope=mid(point.b.d);
        const Z Dold=norm_upper(old.b.d-slope),delta=norm_upper(point.b.d-slope);
        const Z M=mv_M(tube,old,point,di),lb=norm_lower(slope);
        if(lb<=0)throw std::domain_error("unresolved slope");
        const C shift=di.c-point.b.v/slope;
        const Z err=norm_upper(shift-mid(shift));
        const Disk Rold=necessary_disk(di,point.b.v,old.b.d,slope,M);
        const Disk Rcopy=necessary_with_D(di,point.b.v,slope,M,Dold);
        if(!same(Rold,Rcopy))throw std::runtime_error("old radius identity failed");
        const bool high_old=2*cd(Dold*di.r,SCALE)>M;
        try{
            const Flow2 f=iter(tube.at_start(),di,data.phi,K);
            const State whole=ce::lifted_readout(f.f,data.phi);
            if(!same(whole.a.v,old.a.v)||!same(whole.a.d,old.a.d)||
               !same(whole.b.v,old.b.v)||!same(whole.b.d,old.b.d))
                throw std::runtime_error("old schedule mismatch");
            const C h=readout_second(f,data.phi);
            const Z H=ce::abs_upper(h),Djet=delta+cd(di.r*H,SCALE);
            const Z Dused=std::min(Dold,Djet);
            const Disk Rnew=necessary_with_D(di,point.b.v,slope,M,Dused);
            if(!same(Rold.c,Rnew.c)||Rnew.r>Rold.r)
                throw std::runtime_error("radius nesting failed");
            const bool high_new=2*cd(Dused*di.r,SCALE)>M;
            prefix(i,b,"JET_VALID",di);
            std::cout<<' '<<Dold<<' '<<delta<<' '<<H<<' '<<Djet<<' '<<Dused
                     <<' '<<M<<' '<<lb<<' '<<err<<' '<<Rold.r<<' '<<Rnew.r<<' ';
            print_box(std::cout,h);
            std::cout<<' '<<int(high_old)<<' '<<int(high_new)<<'\n';
            return 0;
        }catch(const std::domain_error&e){
            // Optional second jet failed; never discard or narrow this box.
            std::cerr<<"JET_DOMAIN_FALLBACK: "<<e.what()<<'\n';
            prefix(i,b,"JET_DOMAIN_FALLBACK",di);
            std::cout<<' '<<Dold<<' '<<delta<<" NA NA "<<Dold<<' '<<M<<' '<<lb
                     <<' '<<err<<' '<<Rold.r<<' '<<Rold.r<<" NA NA NA NA "
                     <<int(high_old)<<' '<<int(high_old)<<'\n';
            return 2;
        }
    }catch(const std::domain_error&e){
        std::cerr<<"OLD_DOMAIN: "<<e.what()<<'\n';
        missing(i,b,di);return 2;
    }
}
}
int main(int argc,char**argv){
    using namespace jet2;
    try{
        if(argc==2&&std::string(argv[1])=="selftest"){
            selftest();std::cout<<"JET2_SAMPLE_UNIT_PASS\n";return 0;
        }
        if(argc!=4){std::cerr<<"Usage: jet2_sample TRANSFER SAMPLE55 INDEX\n";return 64;}
        size_t used=0;const std::string arg=argv[3];
        const auto i=std::stoull(arg,&used);
        if(used!=arg.size()||arg!=std::to_string(i)||i>=55)
            throw std::invalid_argument("selector must be canonical 0..54");
        selftest();const auto boxes=read_boxes(argv[2]);
        const Data data=read_data(argv[1]);const f1::ForwardTube tube(data.c);
        const int rc=k5sample::measure(static_cast<size_t>(i),boxes[i],data,tube);
        if(!std::cout)throw std::runtime_error("output failure");
        return rc;
    }catch(const std::exception&e){std::cerr<<"INPUT_OR_CHECK_FAIL: "<<e.what()<<'\n';return 3;}
}
