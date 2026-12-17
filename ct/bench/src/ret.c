// retention: fill, idle (no CPU load), verify. args: GiB sleep_s rounds
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <unistd.h>
#include <sys/mman.h>
int main(int c,char**v){size_t g=atol(v[1]);int s=atoi(v[2]),r=atoi(v[3]);
size_t n=g<<27;uint64_t*p=mmap(0,n*8,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS|MAP_POPULATE,-1,0);
if(p==MAP_FAILED){perror("mmap");return 1;}madvise(p,n*8,MADV_HUGEPAGE);long tot=0;
for(int k=0;k<r;k++){uint64_t m=(k&1)?~0ULL:0;
#pragma omp parallel for
for(size_t i=0;i<n;i++)p[i]=((i&1)?0xAAAAAAAAAAAAAAAAULL:0x5555555555555555ULL)^m^(i*0x9E3779B97F4A7C15ULL&0xFF00);
sleep(s);long e=0;
#pragma omp parallel for reduction(+:e)
for(size_t i=0;i<n;i++){uint64_t x=((i&1)?0xAAAAAAAAAAAAAAAAULL:0x5555555555555555ULL)^m^(i*0x9E3779B97F4A7C15ULL&0xFF00);if(p[i]!=x){e+=__builtin_popcountll(p[i]^x);if(e<20)fprintf(stderr,"off=%zx bits=%016lx\n",i*8,p[i]^x);}}
tot+=e;printf("round %d idle %ds: %ld bit errors\n",k,s,e);fflush(stdout);}
printf("TOTAL %ld\n",tot);return tot?2:0;}
