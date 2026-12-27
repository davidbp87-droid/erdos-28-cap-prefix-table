#!/usr/bin/env python3
import json,sys
data=json.load(open("results.json"))
def rcounts(A,N):
 r=[0]*(N+1)
 for a in A:
  for b in A:
   if a+b<=N:r[a+b]+=1
 return r
for cap in range(2,8):
 d=data[str(cap)];A=d["A"];N=d["prefix"];r=rcounts(A,N)
 assert all(1<=x<=cap for x in r), (cap,r)
 # negative controls must fail
 assert not all(1<=x<=cap-1 for x in r) or cap==2, cap
 r2=rcounts(A,N+50)
 print(f"cap={cap} prefix={N} exact_max={d['exact_max']} |A|={len(A)} rmin={min(r)} rmax={max(r)} hist={[r.count(i) for i in range(1,cap+1)]}")
# perturbed witness control
A=data["7"]["A"][:-1];r=rcounts(A,data["7"]["prefix"])
assert not all(1<=x<=7 for x in r)
print("negative controls PASS")
print("ALL CHECKS PASS")
