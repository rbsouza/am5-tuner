#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
#include <time.h>
// STREAM-like: copy/scale/add/triad over 3 arrays of N doubles; reports best MB/s
#define N (160L*1024*1024)  // 1.25 GiB per array, 3.75 GiB total
int main(){
  double *a=aligned_alloc(64,N*8),*b=aligned_alloc(64,N*8),*c=aligned_alloc(64,N*8);
  #pragma omp parallel for
  for(long i=0;i<N;i++){a[i]=1.0;b[i]=2.0;c[i]=0.0;}
  double best[4]={0};
  for(int k=0;k<8;k++){
    double t;
    t=omp_get_wtime(); 
    #pragma omp parallel for
    for(long i=0;i<N;i++)c[i]=a[i]; t=omp_get_wtime()-t; if(k&&16.0*N/t/1e6>best[0])best[0]=16.0*N/t/1e6;
    t=omp_get_wtime();
    #pragma omp parallel for
    for(long i=0;i<N;i++)b[i]=3.0*c[i]; t=omp_get_wtime()-t; if(k&&16.0*N/t/1e6>best[1])best[1]=16.0*N/t/1e6;
    t=omp_get_wtime();
    #pragma omp parallel for
    for(long i=0;i<N;i++)c[i]=a[i]+b[i]; t=omp_get_wtime()-t; if(k&&24.0*N/t/1e6>best[2])best[2]=24.0*N/t/1e6;
    t=omp_get_wtime();
    #pragma omp parallel for
    for(long i=0;i<N;i++)a[i]=b[i]+3.0*c[i]; t=omp_get_wtime()-t; if(k&&24.0*N/t/1e6>best[3])best[3]=24.0*N/t/1e6;
  }
  printf("copy %.0f  scale %.0f  add %.0f  triad %.0f MB/s (chk %.1f)\n",best[0],best[1],best[2],best[3],a[N/2]);
}
