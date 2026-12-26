let l=read_lines()?
var g=slice(l,1)
fn n(y,x){
var k=0
for a in range(y-1,y+2){
for b in range(x-1,x+2){
if (a!=y or b!=x) and a>=0 and a<len(g) and b>=0 and b<len(g[0]) and g[a][b]=="#"{k=k+1}
}
}
k
}
for _ in range(parse_int(l[0])?){
g=map(range(len(g)),fn(y){join(map(range(len(g[0])),fn(x){let k=n(y,x)
if k==3 or (k==2 and g[y][x]=="#"){"#"}else{"."}}),"")})
}
print(join(g,"\n"))
