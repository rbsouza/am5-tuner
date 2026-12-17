#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <stdint.h>
// pointer-chase latency in ns for a given working set (MiB)
int main(int c,char**v){
  size_t mb=atoi(v[1]); size_t n=mb*1024*1024/64; // one pointer per cache line
  size_t *a=aligned_alloc(4096,n*64); size_t *idx=malloc(n*sizeof(size_t));
  for(size_t i=0;i<n;i++)idx[i]=i; srand(1);
  for(size_t i=n-1;i>0;i--){size_t j=((size_t)rand()*65537+rand())%(i+1);size_t t=idx[i];idx[i]=idx[j];idx[j]=t;}
  for(size_t i=0;i<n;i++)a[idx[i]*8]=idx[(i+1)%n]*8;
  size_t p=idx[0]*8; for(size_t i=0;i<n;i++)p=a[p]; // warm
  struct timespec s,e; size_t steps=200000000>n*8?200000000:n*8; if(steps>400000000)steps=400000000;
  clock_gettime(CLOCK_MONOTONIC,&s); for(size_t i=0;i<steps;i++)p=a[p]; clock_gettime(CLOCK_MONOTONIC,&e);
  double ns=((e.tv_sec-s.tv_sec)*1e9+(e.tv_nsec-s.tv_nsec))/steps; printf("%zuMiB %.1f ns (%zu)\n",mb,ns,p&1); return 0;}
