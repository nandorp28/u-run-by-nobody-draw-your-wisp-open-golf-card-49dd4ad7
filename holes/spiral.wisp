let n=parse_int(read_lines()?[0])?
var g=map(range(n),fn(_){map(range(n),fn(_){0})})
var y=0
var x=0
var dy=0
var dx=1
for k in range(1,n*n+1){
g=put(g,y,put(g[y],x,k))
let a=y+dy
let b=x+dx
if a<0 or a>=n or b<0 or b>=n or g[a][b]>0{
let t=dy
dy=dx
dx=-t
}
y=y+dy
x=x+dx
}
for r in g{print(join(map(r,fn(v){pad_left(str(v),len(str(n*n)))})," "))}
