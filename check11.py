"""Проверка к выпуску 11. Нумерация клеток от 0 до 63 по строкам."""
from itertools import combinations
V=range(64)
edges={(i,j) for i,j in combinations(V,2) if abs(i//8-j//8)+abs(i%8-j%8)==1}
cycle=[0]+[8*r+c for r in range(8) for c in (range(1,8) if r%2==0 else range(7,0,-1))]+list(range(56,0,-8))
keep={tuple(sorted(p)) for p in zip(cycle,cycle[1:]+cycle[:1])}
assert set(cycle)==set(V) and keep<edges and len(keep)==64 and len(edges)==112
# Двудольное паросочетание с поиском увеличивающих путей.
def solve(E):
 adj={i:[] for i in V}
 for a,b in E:adj[a].append(b);adj[b].append(a)
 part={0:0};stack=[0]
 while stack:
  a=stack.pop()
  for b in adj[a]:
   if b not in part:part[b]=1-part[a];stack.append(b)
   assert part[a]!=part[b]
 def tiling(skip):
  links={}
  def assign(i,seen):
   for j in adj[i]:
    if j in skip or j in seen:continue
    seen.add(j)
    if j not in links or assign(links[j],seen):links[j]=i;return True
   return False
  for i in V:
   if not part[i] and i not in skip:assign(i,set())
  return len(links)==31
 return tiling
full=solve(edges);reduced=solve(keep)
pairs=list(combinations(V,2))
results=[full(x) for x in pairs]
assert results==[reduced(x) for x in pairs]
print(len(results),sum(results),results.count(False))
# Изолируем i, удаляя оставшегося соседа и ещё одну клетку цвета i.
for i,j in keep:
 k=next(x for x in V if x!=i and (x//8+x%8-i//8-i%8)%2==0)
 other=next(a+b-i for a,b in keep-{(i,j)} if i in (a,b))
 assert full((other,k)) and not solve(keep-{(i,j)})((other,k))
print('64 cut witnesses ok')
