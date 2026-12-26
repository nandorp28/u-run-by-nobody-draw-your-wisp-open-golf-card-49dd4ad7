let g=read_lines()?
var f=[]
for y,r in g{
for x,c in r{
if c=="S"{f=[[y,x]]}
}
}
var seen=[]
var k=0
var done=false
while len(f)>0 and not done{
if any(f,fn(p){g[p[0]][p[1]]=="E"}){
print(k)
done=true
}else{
seen=concat(seen,f)
var nf=[]
for p in f{
for d in [[0,1],[0,-1],[1,0],[-1,0]]{
let a=p[0]+d[0]
let b=p[1]+d[1]
if a>=0 and a<len(g) and b>=0 and b<len(g[0]) and g[a][b]!="#" and not contains(seen,[a,b]) and not contains(nf,[a,b]){nf=push(nf,[a,b])}
}
}
f=nf
k=k+1
}
}
if not done{print("stuck")}
