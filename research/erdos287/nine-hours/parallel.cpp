// Single-command replay for the exact Erdős 287 certificate.
// g++ -O2 -std=c++17 -fopenmp src/parallel.cpp -lgmpxx -lgmp -o parallel
// OMP_NUM_THREADS=4 ./parallel data/final.txt EXPONENT NUMERATOR
// Verify through floor(NUMERATOR*2^EXPONENT/1000000).
#include <gmpxx.h>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Z = mpz_class;
using std::runtime_error;

void ensure(bool ok, const char* message) {
    if (!ok) throw runtime_error(message);
}

// All primality and endpoint comparisons use integers only.
bool by_division(unsigned n) {
    if (n < 2) return false;
    for (unsigned j=2; j<=n/j; ++j)
        if (n%j == 0) return false;
    return true;
}

struct Test { Z prime, base; };
bool modular_test(const Test& test) {
    const Z& n = test.prime;
    if (n<3 || n%2==0 || test.base<2 || test.base>=n) return false;
    Z exp=n-1;
    unsigned long s=mpz_scan1(exp.get_mpz_t(),0);
    Z least_divisor=(Z(1)<<s)+1;
    if (least_divisor*least_divisor<=n) return false;
    exp/=2;
    Z r;
    mpz_powm(r.get_mpz_t(),test.base.get_mpz_t(),exp.get_mpz_t(),n.get_mpz_t());
    return r==n-1;
}

// Compute C[j] = lcm(1,...,j) H_j using reduced rational harmonic numbers.
std::vector<Z> ceilings(int stop) {
    std::vector<Z> table(1,0);
    Z L=1;
    mpq_class H=0;
    for (int j=1; j<=stop; ++j) {
        mpz_lcm_ui(L.get_mpz_t(), L.get_mpz_t(), j);
        H+=mpq_class(1,j);
        ensure(L%H.get_den()==0,"harmonic denominator");
        table.push_back((L/H.get_den())*H.get_num());
    }
    return table;
}

// Explore all possible minima and gaps at most 2, through 37.
void walk(int last, const Z& left, const std::vector<Z>& unit) {
    Z balance=left-unit[last];
    ensure(balance!=0,"small counterexample");
    if (balance<0) return;
    if (last<37) walk(last+1,balance,unit);
    if (last<36) walk(last+2,balance,unit);
}

void small(const std::vector<Z>& C) {
    Z D=1;
    for (int i=2; i<=37; ++i) D*=i;
    std::vector<Z> unit(38);
    for (int i=2; i<=37; ++i) unit[i]=D/i;
    for (int i=2; i<=37; ++i) walk(i,D,unit);
    for (int n=38; n<=277; ++n) {
        std::vector<bool> gone(n+1);
        for (int p=2; p<=n; ++p)
            if (by_division(p) && C[n/p]<p)
                for (int j=p; j<=n; j+=p) gone[j]=true;
        int j=n;
        while (j-1>n/2 && !(gone[j] && gone[j-1])) --j;
        ensure(j-1>n/2,"small endpoint");
    }
}

// The optional endpoint test projects a possible positive multiple of p
// into residues at 38 large primes. Compute the least positive residue by
// sorting both halves and using a monotone pointer across the two lists.
Z positive_residue(const Z&p,unsigned K) {
    Z D=1,R=1;
    for(unsigned i=2;i<=K;i++)mpz_lcm_ui(D.get_mpz_t(),D.get_mpz_t(),i);
    std::vector<unsigned> primes;
    for(unsigned r=K;2*r>K&&primes.size()<38;--r) if(by_division(r)){
        primes.push_back(r);R*=r;
    }
    ensure(primes.size()==38 && D%R==0 && p>K,"projection parameters");
    std::vector<Z> halves[2];
    for(auto &v:halves){v.reserve(1<<19);v.push_back(0);}
    int count=0;
    for(unsigned r:primes){
        auto &v=halves[count++/19];
        Z f=R/r, m=r, inv,a=f*p;
        // Solve p*(R/r)*b = D/r mod r.
        ensure(mpz_invert(inv.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t())!=0,"CRT inverse");
        Z term=f*(((D/r)*inv)%r);
        ensure(term>0 && term<R,"degenerate contribution");
        const size_t size=v.size();
        for(size_t i=0;i<size;++i){
            Z x=v[i]+term;
            if(x>=R)x-=R;
            v.push_back(std::move(x));
        }
    }
    for(auto &v:halves)std::sort(v.begin(),v.end());
    const auto &A=halves[0],&B=halves[1];
    Z least=std::min(A[1],B[1]);
    size_t j=B.size();
    for(const Z& a:A){
        while(j && a+B[j-1]>R)--j;
        if(j<B.size()){
            Z u=a+B[j]-R;
            if(u<least)least=u;
        }
    }
    return least;
}

int main(int argc,char** argv) {
    unsigned i=0;
    try {
        ensure(argc==4,"usage: parallel data/final.txt EXPONENT NUMERATOR");
        const unsigned bits=std::stoul(argv[2]),num=std::stoul(argv[3]);
        ensure(bits>=9940 && bits<=16000 && num>=1000000 && num<=1360000,"arguments");
        const unsigned rows=bits-526;
        std::ifstream file(argv[1]);
        ensure(file.good(),"certificate missing");
        const auto C=ceilings(16000);
        small(C);
        const Z N=Z(1)<<bits;
        const Z U=num*N/1000000;
        Z covered=277;
        std::vector<Test> tests;
        std::string line;
        while (std::getline(file,line)) {
            ++i;
            ensure(i<=rows,"unexpected extra row");
            std::istringstream in(line);
            Z t,u,v,P,Q;
            unsigned m=0,c=2,b=1,h=0;
            if (i<=1676) {
                ensure(bool(in>>t>>m>>u>>v),"base syntax");
                ensure(t>0 && m<=3000,"base size");
                if (i<=19) {
                    ensure(m==0 && u==0 && v==0 && t<100000000,"trial parameters");
                    P=t;
                } else {
                    ensure(m>0,"wrong base exponent");
                    P=(t<<m)+1;
                }
                Q=2*P-1;
            } else {
                std::string tag;
                ensure(bool(in>>tag>>h>>t>>m>>c>>b>>u>>v),"extension syntax");
                ensure(tag=="E" && h==2202+(i-1677) && 0<m && m<h,"extension index");
                ensure(c>0 && c<12000 && b>0 && b<12000 && (c+1==b || b+1==c),
                       "bad multipliers");
                ensure(t>0 && t%b==0,"coefficient");
                P=(t<<m)+1;
                Q=((t/b*c)<<m)+1;
            }
            std::string garbage;
            ensure(!(in>>garbage),"trailing data");
            if (i<=19) {
                ensure(by_division(P.get_ui()) && by_division(Q.get_ui()),"trial prime");
            } else {
                tests.push_back({P,u});
                tests.push_back({Q,v});
            }
            Z x=c*P,y=b*Q;
            if (y<x) std::swap(x,y);
            Z end=27*x/10;
            if (h) end=(Z(2)<<h)-1;
            ensure(x+1==y && y<=covered+1 && covered<end && 10*end<=27*x,
                   "uncovered interval");
            if (i==rows) {
                // e > sum_{j=0}^10 1/j! > 2.718281.
                ensure(end==N-1 && 1000000*U<=2718281*x && U>=N,"extra interval");
                end=U;
            }
            for (const auto& p : {P,Q}) {
                Z k=end/p;
                ensure(k>=1 && k<C.size() && p>k,"cofactor index");
                if(C[k.get_ui()]>=p){
                    ensure(i==rows,"cofactor test");
                    ensure(C[Z((N-1)/p).get_ui()]<p,"original endpoint");
                    Z cap=C[k.get_ui()]/p;
                    Z first=positive_residue(p,k.get_ui());
                    std::cout<<"K "<<k<<" cap "<<cap<<" first "<<first<<"\n";
                    ensure(cap<first,"projection failed");
                }
            }
            covered=end;
        }
        ensure(file.eof() && i==rows && covered==U,"incomplete file");
        ensure(tests.size()==2*(rows-19),"test count");
        std::cout<<"Small cases, trial primes, coverage and cofactor tests passed.\n"
                 <<"Checking "<<tests.size()<<" modular witnesses.\n"<<std::flush;
        int errors=0;
        #pragma omp parallel for schedule(dynamic,1) reduction(+:errors)
        for (int j=int(tests.size())-1; j>=0; --j)
            if (!modular_test(tests[j])) ++errors;
        ensure(errors==0,"failed modular tests");
        std::cout<<"Verified "<<rows<<" rows including the strengthened endpoint.\n"
                 <<"Every B <= floor("<<num<<" * 2^"<<bits<<" / 1000000) is excluded.\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr<<"FAILED at or after row "<<i<<": "<<e.what()<<"\n";
        return 1;
    }
}
