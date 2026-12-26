let l=read_lines()?
var s=l[0]
for _ in range(parse_int(l[1])?){
print(s)
var t=""
var c=s[0]
var k=0
for d in chars(s+"x"){
if d==c{k=k+1}else{t=t+"{k}{c}";c=d;k=1}
}
s=t
}
