// Check small tree packings in the residual graphs of the 288-vertex core.
// Build with g++ -std=c++17 -O3 packing.cpp -o packing . Keep assertions enabled.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
#include <ctime>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif
namespace {
constexpr int V=372, M=700, INF=1000;
int G[M][3], degree[M], dist0[V][V], L, limit, budget, required, n;
vector<pair<int,int>> fixedEdges;
vector<int> terminals;
bool active[V];
uint64_t seen[M], stamp, trials;
void addEdge(int x,int y){
    assert(x!=y && x>=0 && y>=0 && x<M && y<M && degree[x]<3 && degree[y]<3);
    G[x][degree[x]++]=y;
    G[y][degree[y]++]=x;
}
bool allowed(int x,int y){
    if(x==y || degree[x]==3 || degree[y]==3)return false;
    if(!degree[x] || !degree[y])return true;
    // Breadth first from both endpoints, remembering which side discovered each vertex.
    int q[M],end=2,start=0;
    stamp+=2;assert(stamp!=0);
    q[0]=x;q[1]=y;seen[x]=stamp;seen[y]=stamp+1;
    for(int depth=0;depth<6;depth++){
        int stop=end;
        while(start<stop){
            int v=q[start++];
            for(int j=0;j<degree[v];j++){
                int w=G[v][j];
                if(seen[w]<stamp){seen[w]=seen[v];q[end++]=w;}
                else if(seen[w]!=seen[v])return false;
            }
        }
    }
    return true;
}
void initialize(const vector<int>& omit){
    fill(degree,degree+M,0);
    fill(active,active+V,false);
    for(auto [x,y]:fixedEdges){
        if(find(omit.begin(),omit.end(),x)!=omit.end() || find(omit.begin(),omit.end(),y)!=omit.end())continue;
        assert(allowed(x,y));addEdge(x,y);active[x]=active[y]=true;
    }
    // Isolated vertices may be dropped, which only weakens the constraint.
    n=L=0;terminals.clear();
    for(int x=0;x<V;x++)if(active[x]){
        n++;L+=3-degree[x];
        if(degree[x]<3)terminals.push_back(x);
    }
    for(int x:terminals){
        int* d=dist0[x];fill(d,d+V,INF);
        vector<int> q{x};d[x]=0;
        for(size_t i=0;i<q.size();i++){
            int v=q[i];
            for(int j=0;j<degree[v];j++){
                int u=G[v][j];
                if(d[u]==INF){d[u]=d[v]+1;q.push_back(u);}
            }
        }
    }
}
struct Branch{
    vector<pair<int,int>> leaves; // (label,depth), with multiplicities
    int a=-1,b=-1;
};
vector<Branch> branches;
vector<int> bySize[24];
bool fits(int a,int b){
    for(auto [x,h]:branches[a].leaves)
        for(auto [y,k]:branches[b].leaves)
            if(dist0[x][y]+h+k<12)return false;
    return true;
}
struct Tree{int r;vector<pair<int,int>> edges;};
vector<Tree> trees;
int attach(int node,Tree& t,int& next){
    const auto &b=branches[node];
    if(b.a<0)return b.leaves[0].first;
    int root=next++;
    for(int v:{b.a,b.b}){
        int child=attach(v,t,next);
        t.edges.emplace_back(root,child);
    }
    return root;
}
int shift(int x,int offset){return x<V?x:x+offset;}
void undo(const Tree& t,int offset,int count){
    while(count>0){
        auto [x,y]=t.edges[--count];
        x=shift(x,offset);y=shift(y,offset);
        assert(degree[x]&&degree[y]&&G[x][degree[x]-1]==y&&G[y][degree[y]-1]==x);
        degree[x]--;degree[y]--;
    }
}
bool install(const Tree& t,int offset){
    assert(V+offset+t.r<M);
    int used=0;
    for(auto [x,y]:t.edges){
        x=shift(x,offset);y=shift(y,offset);
        if(!allowed(x,y)){undo(t,offset,used);return false;}
        addEdge(x,y);used++;
    }
    return true;
}
bool enumerateTrees(){
    trees.clear();branches.clear();for(auto &list:bySize)list.clear();
    for(int x:terminals){
        bySize[1].push_back(branches.size());
        branches.push_back({{{x,0}}});
        for(int y:terminals)if(x<y && dist0[x][y]>=13)trees.push_back({2,{{x,y}}});
    }
    int cap=(limit-1)/2;
    for(int s=2;s<=cap;s++){
        for(int i=1;i*2<=s;i++)for(int a:bySize[i])for(int b:bySize[s-i]){
            if(a>b||!fits(a,b))continue;
            Branch c;c.a=a;c.b=b;
            for(int u:{a,b})for(auto [x,h]:branches[u].leaves)c.leaves.emplace_back(x,h+1);
            bySize[s].push_back(branches.size());
            branches.push_back(move(c));
            if(s>=3){
               Tree t{s,{}};
               int next=V;
               attach(bySize[s].back(),t,next);
               if(!install(t,0)){
                   bySize[s].pop_back();
                   branches.pop_back();
               }else undo(t,0,t.edges.size());
            }
        }
    }
    // Keep both descriptions of a tree with two centroids. This is safe
    // since every packing is checked by adding the actual edges.
    for(int i=1;i<=cap;i++)for(int j=i;j<=cap&&i+j+j<limit;j++){
        for(int a:bySize[i])for(int b:bySize[j]){
            if(a>b||!fits(a,b))continue;
            for(int k=j;k<=min({i+j,cap,limit-1-i-j});k++){
                for(int c:bySize[k]){
                    if(c<b||!fits(a,c)||!fits(b,c))continue;
                    Tree tree{i+j+k,{}};
                    int next=V+1;
                    for(int u:{a,b,c}){
                        int root=attach(u,tree,next);
                        tree.edges.emplace_back(V,root);
                    }
                    assert(next==V+tree.r-2);
                    if(install(tree,0)){
                        undo(tree,0,tree.edges.size());
                        trees.push_back(move(tree));
                    }
                }
            }
        }
    }
    stable_sort(trees.begin(),trees.end(),[](auto& a,auto& b){return a.r<b.r;});
    return true;
}
bool sufficient(const vector<int>& opts,int total,int offset){
    if(total>=required)return true;
    vector<int> valid;int ub=total;
    for(int index:opts){
        ++trials;
        auto &t=trees[index];
        if(install(t,offset)){
            ub+=limit-t.r;valid.push_back(index);
            undo(t,offset,t.edges.size());
        }
    }
    for(size_t i=0;i<valid.size()&&ub>=required;i++){
        auto &t=trees[valid[i]];
        bool success=install(t,offset);assert(success);
        bool found=sufficient(vector<int>(valid.begin()+i+1,valid.end()),total+limit-t.r,offset+t.r-2);
        undo(t,offset,t.edges.size());
        if(found)return true;
    }
    return false;
}
}
int main(){
    budget=370;
    ifstream edges("outer.txt");
    int x,y;
    while(edges>>x>>y)fixedEdges.emplace_back(x,y);
    assert(fixedEdges.size()==384);
    string line;
    while(getline(cin,line)){
        istringstream in(line);
        if(!(in>>limit)||limit<3||limit>35)return 2;
        vector<int> omit;
        while(in>>x)omit.push_back(x);
        initialize(omit);
        required=limit*((L+n-budget+1)/2)-L;
        trials=0;
        if(!enumerateTrees())return 3;
        vector<int> options(trees.size());iota(options.begin(),options.end(),0);
        if(sufficient(options,0,0)){
            cerr<<"Not excluded: "<<line<<endl;
            return 4;
        }
        cout<<line<<" verified "<<trees.size()<<" trees "<<trials<<" trials"<<endl;
    }
}
