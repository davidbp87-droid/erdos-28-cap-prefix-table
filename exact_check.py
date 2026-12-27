#!/usr/bin/env python3
"""Independent exhaustive DFS: no cap-C prefix of length N (caps 2..5, N=max+1).
Decides membership x=0..N in order. r[n] counts ordered pairs from decided
elements. Excluding x is allowed only if r[x]>=1 (final: later elements >x
cannot sum to x with a nonnegative partner except x itself). Including x is
allowed only if no sum <=N exceeds cap. Both branches explored: exhaustive."""
import sys
sys.setrecursionlimit(10000)
def exists(cap,N):
 r=[0]*(N+1);A=[]
 def dfs(x):
  if x>N:return True
  canout=r[x]>=1
  canin=r[x]+2<=cap and all(x+a>N or r[x+a]+2<=cap for a in A) and (2*x>N or r[2*x]+1<=cap)
  # try exclude first (opposite order to search.c heuristic)
  if canout and dfs(x+1):return True
  if canin:
   for a in A:
    if x+a<=N:r[x+a]+=2
   if 2*x<=N:r[2*x]+=1
   A.append(x)
   if dfs(x+1):return True
   A.pop()
   for a in A:
    if x+a<=N:r[x+a]-=2
   if 2*x<=N:r[2*x]-=1
  return False
 # 0,1 forced: r[0]>=1 needs 0 in A; r[1]>=1 then needs 1 in A
 r[0]=1;A.append(0)
 # include 1 manually via dfs from x=1 would allow exclude only if r[1]>=1 (false)
 return dfs(1)
for cap,N in [(2,6),(3,13),(4,56),(5,70)]:
 e=exists(cap,N);print(f"cap={cap} N={N} exists={e}");assert not e
for cap,N in [(2,5),(3,12),(4,55),(5,69)]:
 e=exists(cap,N);print(f"cap={cap} N={N} exists={e}");assert e
print("EXACT CHECK PASS")
