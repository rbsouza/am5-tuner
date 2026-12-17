#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <immintrin.h>
#include <omp.h>
#define N ((size_t)1<<29) /* 4 GiB em uint64 */
int main(){ uint64_t *a=aligned_alloc(64,N*8); double br=0,bw=0; uint64_t sink=0;
#pragma omp parallel for schedule(static)
 for(size_t i=0;i<N;i++)a[i]=i;
 for(int k=0;k<7;k++){ double t=omp_get_wtime();
#pragma omp parallel for schedule(static) reduction(^:sink)
  for(size_t i=0;i<N;i+=16){ __m256i x=_mm256_xor_si256(_mm256_load_si256((void*)&a[i]),_mm256_load_si256((void*)&a[i+4]));
   __m256i y=_mm256_xor_si256(_mm256_load_si256((void*)&a[i+8]),_mm256_load_si256((void*)&a[i+12]));
   x=_mm256_xor_si256(x,y); sink^=_mm256_extract_epi64(x,0); }
  double r=N*8/(omp_get_wtime()-t)/1e9; if(r>br)br=r;
  t=omp_get_wtime();
#pragma omp parallel for schedule(static)
  for(size_t i=0;i<N;i+=4)_mm256_stream_si256((void*)&a[i],_mm256_set1_epi64x(k));
  _mm_sfence(); double w=N*8/(omp_get_wtime()-t)/1e9; if(w>bw)bw=w; }
 printf("leitura %.1f escrita(NT) %.1f GB/s (%lu)\n",br,bw,sink&1); }
