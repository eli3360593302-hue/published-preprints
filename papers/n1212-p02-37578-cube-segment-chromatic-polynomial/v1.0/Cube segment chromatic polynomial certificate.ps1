$ErrorActionPreference = 'Stop'
$rawGraph = @'
from itertools import combinations, product
from math import comb
import json
from collections import Counter

vertices = list(product((0, 1), repeat=3))
segments = list(combinations(vertices, 2))

def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))

def det(a, b, c):
    x, y, z = a
    u, v, w = b
    p, q, r = c
    return x*(v*r-w*q) - y*(u*r-w*p) + z*(u*q-v*p)

def skew(e, f):
    a, b = e
    c, d = f
    return det(sub(b, a), sub(c, a), sub(d, a)) != 0

def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask -= bit

skew_masks = [sum(int(skew(e,f)) << j for j,f in enumerate(segments))
              for e in segments]
cliques = []
def add(mask, candidates):
    cliques.append(mask)
    for j in bits(candidates):
        candidates ^= 1 << j
        add(mask | (1 << j), candidates & skew_masks[j])

for i, options in enumerate(skew_masks):
    add(1 << i, options & ~((1 << (i+1))-1))
assert Counter(x.bit_count() for x in cliques) == {1:28, 2:174, 3:248, 4:62}
blocks = [[x for x in cliques if x >> i & 1] for i in range(28)]
loc = {e:i for i,e in enumerate(segments)}
perms = [
    [loc[tuple(sorted(tuple(u[i]^s for i,s in zip(p,w)) for u in e))]
     for e in segments]
    for p in [(0,1,2),(1,0,2)] for w in vertices
    if p != (0,1,2) or any(w)
]
for p in perms:
    assert sorted(p) == list(range(28))
    assert all(skew(segments[i],segments[j]) == skew(segments[p[i]],segments[p[j]])
               for i,j in combinations(range(28),2))
bell = [1]
for n in range(28):
    bell.append(sum(comb(n,k)*bell[k] for k in range(n+1)))
assert bell[-1] < (1 << 80)
print(json.dumps([blocks, perms]))
'@ | python -B -X utf8 -
if ($LASTEXITCODE -ne 0) { throw 'Cube geometry did not replay' }
$graph = ConvertFrom-Json -InputObject $rawGraph -NoEnumerate
[int[][]]$blocks = @($graph[0] | ForEach-Object { ,([int[]]$_) })
[int[][]]$perms = @($graph[1] | ForEach-Object { ,([int[]]$_) })

Add-Type -CompilerOptions '/optimize+' -TypeDefinition @'

using System;
using System.Numerics;
using System.Collections.Generic;
using System.Diagnostics;
public static class CubeColors {
 static int[][] blocks;
 static int[] skew;
 static Dictionary<int,BigInteger> mem;
 static Stopwatch sw;
 const int Width=80;
 static int[][] low, high;
 static int Canon(int mask) {
  int l=mask & 16383, h=mask>>14;
  int best=mask;
  for(int i=0;i<low.Length;i++) {
   int s=low[i][l]|high[i][h];
   if(s<best)best=s;
  }
  return best;
 }
 static BigInteger Rec (int mask) {
   if(mask==0)return 1;
   int isolates=0;
   for(int r=mask;r>0;r&=(r-1)){
    int u=BitOperations.TrailingZeroCount((uint)r);
    if((mask&skew[u])==0)isolates|=1<<u;
   }
   if(isolates!=0) return Rec(mask^isolates)<<(Width*BitOperations.PopCount((uint)isolates));
   mask=Canon(mask);
   BigInteger count;
   if(mem.TryGetValue(mask,out count))return count;
   if((mem.Count&8191)==0 && sw.Elapsed.TotalSeconds>90)throw new Exception("timeout "+mem.Count);
   int i=BitOperations.TrailingZeroCount((uint)mask);
   int best=i,d0=28;
   for(int r=mask;r>0;r&=(r-1)){
     i=BitOperations.TrailingZeroCount((uint)r);
     int deg=BitOperations.PopCount((uint)(mask&skew[i]));
     if(deg<d0){d0=deg;best=i;if(deg==0)break;}
   }
   count=0;
   foreach(int b in blocks[best])
    if((mask&b)==b)count+=Rec(mask^b);
   count <<= Width;
   mem.Add(mask,count);
   return count;
 }
 public static string Run(int[][] bs, int[][] perms) {
   low=new int[perms.Length][]; high=new int[perms.Length][];
   for(int i=0;i<perms.Length;i++) {
    low[i]=new int[16384]; high[i]=new int[16384];
    for(int j=1;j<16384;j++){
     int k=BitOperations.TrailingZeroCount((uint)j), rest=j&(j-1);
     low[i][j]=low[i][rest]|(1<<perms[i][k]);
     high[i][j]=high[i][rest]|(1<<perms[i][k+14]);
    }
   }
   blocks=bs; skew=new int[bs.Length];
   for(int i=0;i<bs.Length;i++)foreach(int b in bs[i])
    if(BitOperations.PopCount((uint)b)==2)skew[i]|=b^(1<<i);
   mem=new Dictionary<int,BigInteger>();
   sw=Stopwatch.StartNew();
   BigInteger a=Rec((1<<bs.Length)-1), mask=(BigInteger.One<<Width)-1;
   string[] ans=new string[bs.Length+1];
   for(int i=0;i<=bs.Length;i++){ans[i]=(a&mask).ToString(); a>>=Width;}
   return string.Join(",",ans)+ " states="+mem.Count+" time="+sw.Elapsed;
 }
}
'@
$result = [CubeColors]::Run($blocks, $perms)
$expected = '0,0,0,0,0,0,0,340,294274,88362168,6644764756,160249381460,1559886704382,7245055074956,18088700380926,26457206469756,24146412401606,14409527245416,5820993014172,1632524331746,323448986629,45746581048,4634778042,334943938,17024311,591426,13307,174,1'
if (($result -split ' states=')[0] -cne $expected) { throw "Coefficient mismatch. $result" }
Write-Output $result
