// Centres of a graph G: vertices v such that G-v has a cycle through at least three neighbours of v.
// usage: centres labelled N     all labelled graphs on N vertices (N <= 7)
//        centres stdin          graphs in graph6 format, one per line (at most 12 vertices)
// Checks, with c(h)=0 for h<=3 and c(h)=(h-2)(h-3)/2 for h>=3, h = number of centres of the graph:
//   (1) e <= 2n-3+c(h);   (2) if h>=5 and e = 2n-3+c(h) then the centres form a clique;
//   (3) the least number of centres among graphs with n vertices and m edges is 0 for m<=2n-3 and
//       otherwise the least h>=4 with 2n-3+c(h) >= m   (only meaningful when all graphs are read).
// Controls: the bound lowered by one must be violated for each h>=4 that occurs; (2) for h=4 must fail (n=6).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <string>
typedef unsigned int u;
static unsigned short ends[1<<12];
static int c(int h){return h<=3?0:(h-2)*(h-3)/2;}
static u centres(int n,const u*a){
  // ends[S] = set of possible last vertices of a path with vertex set S that starts at the least vertex of S
  u N=1u<<n,T=0;
  for(u S=1;S<N;S++){
    int r=__builtin_ctz(S); if(S==(1u<<r)){ends[S]=(unsigned short)S;continue;}
    u d=0; for(u R=S&(S-1);R;R&=R-1){int v=__builtin_ctz(R); if(ends[S&~(1u<<v)]&a[v]) d|=1u<<v;}
    ends[S]=(unsigned short)d;
    if((d&a[r])&&__builtin_popcount(S)>=3)
      for(u R=(N-1)&~S&~T;R;R&=R-1){int v=__builtin_ctz(R); if(__builtin_popcount(a[v]&S)>=3) T|=1u<<v;}
  }
  return T;
}
int main(int argc,char**argv){
  long total=0,bad1=0,bad2=0,bad3=0; std::map<std::pair<int,int>,int> mn; std::map<std::pair<int,int>,long> eq,noclique; int maxn=0;
  bool lab=argc==3&&!strcmp(argv[1],"labelled"); if(!lab&&!(argc==2&&!strcmp(argv[1],"stdin"))){fprintf(stderr,"usage\n");return 2;}
  int n0=lab?atoi(argv[2]):0; if(lab&&(n0<2||n0>7))return 2;
  unsigned long code=0,lim=lab?1ul<<(n0*(n0-1)/2):0; char buf[256];
  for(;;){
    int n,e=0; u a[12]={0};
    if(lab){ if(code==lim)break; n=n0; int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++) if(code>>k&1){a[i]|=1u<<j;a[j]|=1u<<i;e++;} code++; }
    else { if(!fgets(buf,256,stdin))break; n=buf[0]-63; if(n<2||n>12){fprintf(stderr,"bad input\n");return 2;}
      if((int)strcspn(buf,"\r\n")!=1+(n*(n-1)/2+5)/6){fprintf(stderr,"bad line\n");return 2;}
      int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++) if((buf[1+k/6]-63)>>(5-k%6)&1){a[i]|=1u<<j;a[j]|=1u<<i;e++;} }
    total++; if(n>maxn)maxn=n; u T=centres(n,a); int h=__builtin_popcount(T);
    if(e>2*n-3+c(h)) bad1++;
    if(e==2*n-3+c(h)&&h>=4){ eq[{n,h}]++; bool cl=true; for(u R=T;R;R&=R-1){int v=__builtin_ctz(R); if((a[v]&T)!=(T&~(1u<<v)))cl=false;}
      if(!cl){noclique[{n,h}]++; if(h>=5)bad2++;} }
    auto it=mn.find({n,e}); if(it==mn.end()||it->second>h) mn[{n,e}]=h;
  }
  for(auto&x:mn){int n=x.first.first,m=x.first.second,w=0; if(m>2*n-3){w=4; while(2*n-3+c(w)<m)w++;} if(w!=x.second){bad3++; printf("least number of centres: n=%d m=%d found %d, formula %d\n",n,m,x.second,w);} }
  printf("graphs %ld, violations: bound %ld, clique %ld, least number %ld\n",total,bad1,bad2,bad3);
  for(auto&x:eq) printf("  n=%d centres=%d graphs with equality %ld, of these with centres not a clique %ld\n",x.first.first,x.first.second,x.second,noclique.count(x.first)?noclique[x.first]:0l);
  bool controls=true;
  if(lab) for(int h=4;h<=maxn;h++) if(!eq.count({maxn,h})){controls=false;printf("CONTROL FAILED: no equality for h=%d\n",h);}
  if(lab&&maxn>=6&&!noclique.count({maxn,4})){controls=false;puts("CONTROL FAILED: h=4 clique");}
  if(total==0)controls=false;
  puts(controls?"controls behave as expected":"CONTROL PROBLEM");
  return (bad1||bad2||bad3||!controls)?1:0;
}
