// XV: direct product of two closed regular octagon surfaces.
// g++ -O3 -std=c++17 checks/octagon-returns.cpp -o /tmp/oct && /tmp/oct
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
const double pi=acos(-1.), ch=1+sqrt(2.), sh=sqrt(ch*ch-1), th=sh/ch;
struct Pt {double t,x,y;};
Pt operator+(Pt a, Pt b){return {a.t+b.t,a.x+b.x,a.y+b.y};}
Pt operator*(double d,Pt a){return {d*a.t,d*a.x,d*a.y};}
double dot(Pt a,Pt b){return a.t*b.t-a.x*b.x-a.y*b.y;}
Pt boost(Pt a,double x,double y){ // boost taking origin to (sqrt(1+x^2+y^2),x,y)
 double c=sqrt(1+x*x+y*y), d=a.x*x+a.y*y, e=a.t+d/(c+1);
 return {c*a.t+d,a.x+e*x,a.y+e*y};
}
double ux[8],uy[8];
Pt side(Pt a,int k,int sign){return boost(a,sign*2*ch*sh*ux[k],sign*2*ch*sh*uy[k]);}
int outside(Pt a){
 double x=abs(a.x),y=abs(a.y), z=th*a.t;
 if(max(x,y)>z) return x>=y ? (a.x>0?0:4) : (a.y>0?2:6);
 if((x+y)/sqrt(2.)>z) return a.x>0?(a.y>0?1:7):(a.y>0?3:5);
 return -1;
}
const Pt base{sqrt(1+.137*.137+.081*.081),.137,.081};
struct Frame {Pt p,v;};
struct Cut {double t;int k;};
struct Draw {
 mt19937_64 gen;
 double U(){return (gen()>>11)*0x1p-53;}
 double bump(double q){return q>=1?0:exp(-.15*q/(1-q));}
 Frame ball(double radius,double angle,bool local){
  while(true){
   double t=1+U()*(cosh(radius)-1), a=2*pi*U(), b=(2*U()-1)*angle;
   if(local && U()>bump((t-1)/(cosh(radius)-1))*bump(b*b/(angle*angle))) continue;
   double r=sqrt(t*t-1),x=r*cos(a),y=r*sin(a);
   Frame f{{t,x,y},boost({0,cos(b),sin(b)},x,y)};
   if(local) return {boost(f.p,base.x,base.y),boost(f.v,base.x,base.y)};
   return f;
  }
 }
 bool accept(Frame f,double R,double B){
  Pt p=boost(f.p,-base.x,-base.y);
  if(p.t>cosh(R))return false;
  Pt v=boost(boost(f.v,-base.x,-base.y),-p.x,-p.y);
  double a=atan2(v.y,v.x);
  return U()<bump((p.t-1)/(cosh(R)-1))*bump(a*a/(B*B));
 }
};
void advanceFrame(Frame &f,double dt,vector<Cut>* word=nullptr,double time=0){
 double c=cosh(dt),s=sinh(dt);
 Pt p=c*f.p+s*f.v, v=s*f.p+c*f.v;
 for(int k;(k=outside(p))>=0;){
  p=side(p,k,-1);v=side(v,k,-1);
  if(word) word->push_back({time,k});
 }
 p.t=sqrt(1+p.x*p.x+p.y*p.y);
 v=v+(-dot(p,v))*p;
 f={p,(1/sqrt(-dot(v,v)))*v};
}
double obs(Pt p){
 for(int k;(k=outside(p))>=0;)p=side(p,k,-1);
 // Odd under reflection, supported strictly inside the polygon.
 double q=(p.t-1)/1.25;
 return q>=1?0:p.y*exp(-q/(1-q));
}
struct Scaled {Pt p;double logt;};
Scaled multiply(Scaled s,int k,int sign){
 Pt p=side(s.p,k,sign);
 return {(1/p.t)*p,s.logt+log(p.t)};
}
double separation(Scaled p,Pt q){
 double l=p.logt+log(dot(p.p,q));
 return l+log1p(sqrt(1-exp(-2*l)));
}
// In chart j, endpoints are (prefix_j)^(-1) base and suffix_j base.
// Each is scaled separately, so no subtraction of exponentially close rays.
struct Path {vector<double> raw,exact; int nletters; double replay;};
Path sample(Draw &d,int T,double R,double A,int parity,int &tries,int mesh){
 vector<Cut> word;
 Frame u,v;
 while(true){
  tries++;word.clear();u=v=d.ball(R,A,true);
  for(int j=1;j<=2*T;j++) advanceFrame(v,.5,&word,j*.5);
  if(!d.accept(v,R,A)) continue;
  int bit=0;for(auto a:word) bit^=(a.k%4==0);
  if(bit==parity)break;
 }
 int m=word.size();
 vector<Scaled> left(m+1),right(m+1);
 left[0]=right[m]={base,0};
 Scaled end{v.p,0}, start{u.p,0};
 for(int j=0;j<m;j++){
  int k=word[j].k;
  left[j+1]=multiply(left[j],k,-1);
  start=multiply(start,k,-1);
 }
 for(int j=m-1;j>=0;j--){
  int k=word[j].k;
  right[j]=multiply(right[j+1],k,1);
  end=multiply(end,k,1);
 }
 double L=separation(right[0],base);
 double err=max(abs(separation(end,u.p)-T),abs(separation(start,v.p)-T));
 // Outgoing and incoming tangents in the two local charts.
 auto direction=[](Pt x,Pt z){return (1/dot(x,z))*z+(-1)*x;};
 auto norm=[](Pt x){return max({abs(x.t),abs(x.x),abs(x.y)});};
 err=max({err,norm(direction(u.p,end.p)+(-1)*u.v),norm(direction(v.p,start.p)+v.v)});
 assert(err<1e-6 && abs(L-T)<2*R+1e-6);
 Path out{{},{},m,err};
 int j=0;
 for(int i=0;i<T*mesh;i++){
  double t=(i+.5)/mesh, s=t*L/T;
  while(j<m && word[j].t<=t)j++;
  auto at=[&](Scaled l,Scaled r,double D,double b){
   Pt x= (exp(l.logt-b)*(-expm1(-2*(D-b))))*l.p+
         (exp(r.logt-(D-b))*(-expm1(-2*b)))*r.p;
   x=(1/(-expm1(-2*D)))*x;
   assert(abs(dot(x,x)-1)<1e-6);
   return obs(x);
  };
  out.exact.push_back(at(left[j],right[j],L,s));
 }
 // Replay the free segment with the same cuts, using stable chart endpoints.
 left[0]={u.p,0};right[m]={v.p,0};
 for(int i=0;i<m;i++)left[i+1]=multiply(left[i],word[i].k,-1);
 for(int i=m;i>0;i--)right[i-1]=multiply(right[i],word[i-1].k,1);
 j=0;
 for(int i=0;i<T*mesh;i++){
  double t=(i+.5)/mesh;
  while(j<m && word[j].t<=t)j++;
  auto l=left[j],r=right[j];
  Pt x=(exp(l.logt-t)*(-expm1(-2*(T-t))))*l.p+
       (exp(r.logt-(T-t))*(-expm1(-2*t)))*r.p;
  out.raw.push_back(obs((1/(-expm1(-2*T)))*x));
 }
 return out;
}
struct Stats{
 double s=0,q=0;int n=0;
 void add(double a){s+=a;q+=a*a;n++;}
 double mean(){return s/n;}
 double se(){return sqrt(max(0.,q/n-mean()*mean())/(n-1));}
};
void run(int T,int n,double R,double A,int mesh){
 Draw d{mt19937_64(953+T+int(100*R))};
 Stats raw,pin,rms,letters,coarse;
 int tries=0;double replay=0;
 for(int j=0;j<n;j++){
  Path x=sample(d,T,R,A,0,tries,mesh),y=sample(d,T,R,A,1,tries,mesh);
  replay=max({replay,x.replay,y.replay});
  letters.add(x.nletters);letters.add(y.nletters);
  double a=0,b=0,e=0;
  for(int i=0;i<T*mesh;i++){
   int k=T*mesh-1-i;
   a+=x.raw[i]*(y.raw[i]+y.raw[k])*.5;
   double p=x.exact[i]*(y.exact[i]+y.exact[k])*.5;
   b+=p;
   if(i%3==1)e+=3*p;
  }
  a/=mesh*sqrt(T);b/=mesh*sqrt(T);e/=mesh*sqrt(T);
  raw.add(a*a);pin.add(b*b);rms.add((a-b)*(a-b));coarse.add((b-e)*(b-e));
 }
 printf("T=%3d R=%.2f angle=%.2f pairs=%d draws=%d letters=%.2f free=%.7f (se %.7f) pinned=%.7f (se %.7f) shiftRMS=%.6f quadratureRMS=%.6f replay=%.2g\n",T,R,A,n,tries,letters.mean(),raw.mean(),raw.se(),pin.mean(),pin.se(),sqrt(rms.mean()),sqrt(coarse.mean()),replay);
 fflush(stdout);
}
void baseline(int n){
 // Half the integral over R of C(t)^2. Sample independent half-batches
 // to avoid squaring Monte Carlo noise. Area of support disk / area = 1.25/2.
 const int mesh=12,steps=mesh*10;
 Stats S,L;
 for(int b=0;b<12;b++){
  Draw d{mt19937_64(1749+b)};
  double C[2][steps+1]={};
  for(int k=0;k<2;k++)for(int i=0;i<n;i++){
   Frame f=d.ball(acosh(2.25),pi,false);
   double w=.625*obs(f.p)/n;
   for(int j=0;j<=steps;j++){
    C[k][j]+=w*obs(f.p);
    advanceFrame(f,1./mesh);
   }
  }
  auto integral=[&](int t){
   double v=0;
   for(int j=0;j<=mesh*t;j++)v+=C[0][j]*C[1][j]*(j==0||j==mesh*t?.5:1.);
   return v/mesh;
  };
  S.add(integral(6));L.add(integral(10));
 }
 printf("Haar correlation, 12 batches of 2 x %d: cutoff6=%.7f cutoff10=%.7f (se %.7f)\n",n,S.mean(),L.mean(),L.se());
 fflush(stdout);
}
int main(int argc,char**argv){
 for(int k=0;k<8;k++){ux[k]=cos(pi*k/4);uy[k]=sin(pi*k/4);}
 int n=argc>1?atoi(argv[1]):4096;
 assert(n>=10);
 baseline(n*6);
 for(int T:{16,48,112})run(T,n,.62,1.2,12);
 run(112,n,.42,.9,12);
}
