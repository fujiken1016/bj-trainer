// J829: インシュランス（保険）の損益をトゥルーカウント別に数える。6デッキ・ディーラーのアップカードA（条件付き）。
// 配られた分（m枚＋プレイヤー2枚）をランダムに抜き、残りの伏せ札が10である確率 p から 保険1あたりの期待値 3p-1 を数える。
// 使い方: ./ins_mc <trials> <seed> > out.json
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t s[2];
static inline uint64_t rnd(void){uint64_t x=s[0],y=s[1];s[0]=y;x^=x<<23;s[1]=x^y^(x>>17)^(y>>26);return s[1]+y;}
static inline uint32_t rint_(uint32_t n){return (uint32_t)(((rnd()>>32)*(uint64_t)n)>>32);}
#define OFF 10
#define K 24
int main(int argc,char**argv){
  long N=atol(argv[1]); uint64_t seed=strtoull(argv[2],0,10);
  s[0]=seed*0x9E3779B97F4A7C15ULL+1; s[1]=seed^0xD1B54A32D192ED03ULL; for(int i=0;i<20;i++)rnd();
  int shoe0[311]; int n=0;
  // 6デッキ: A..9 が各24枚、10が96枚。Aを1枚抜く（ディーラーのアップカード）
  for(int v=1;v<=9;v++){int c=(v==1)?23:24; for(int i=0;i<c;i++)shoe0[n++]=v;}
  for(int i=0;i<96;i++)shoe0[n++]=10;
  static const int tag[11]={0,-1,1,1,1,1,1,0,0,0,-1};
  double cnt[K]={0},sum[K]={0},sq[K]={0},pos[K]={0},tens[K]={0}; double tot=0,tot_pos=0;
  int sh[311]; for(int i=0;i<311;i++)sh[i]=shoe0[i];
  for(long t=0;t<N;t++){
    int m=rint_(234); // すでに出たカード枚数（75%で切り直し: 0〜233）
    int used=m+2;
    int rc=-1; int tn=0; // ディーラーのA = -1
    for(int i=0;i<used;i++){uint32_t j=i+rint_(311-i);int tmp=sh[i];sh[i]=sh[j];sh[j]=tmp; rc+=tag[sh[i]]; if(sh[i]==10)tn++;}
    int rem=311-used; int tr=96-tn;
    double p=(double)tr/rem; double ev=3*p-1;
    int tc=(int)floor((double)rc/(rem/52.0)+0.5);
    int b=tc<-OFF?-OFF:(tc>K-OFF-1?K-OFF-1:tc); b+=OFF;
    cnt[b]++;sum[b]+=ev;sq[b]+=ev*ev; if(ev>0)pos[b]++; tens[b]+=p;
    tot+=ev; if(ev>0)tot_pos++;
  }
  printf("{\"trials\":%ld,\"mean\":%.8f,\"pos_frac\":%.8f,\"buckets\":[",N,tot/N,tot_pos/N);
  int first=1;
  for(int k=0;k<K;k++) if(cnt[k]>0){ double mu=sum[k]/cnt[k]; double se=sqrt((sq[k]/cnt[k]-mu*mu)/cnt[k]);
    printf("%s{\"tc\":%d,\"n\":%.0f,\"mean\":%.8f,\"se\":%.8f,\"pos\":%.8f,\"p10\":%.8f}",first?"":",",k-OFF,cnt[k],mu,se,pos[k]/cnt[k],tens[k]/cnt[k]);first=0;}
  printf("]}\n"); return 0;
}
