let l=read_lines()?
for i in range(1,parse_int(l[0])?+1){
var s=""
for r in slice(l,1){
let p=split(r," ")
if i%parse_int(p[0])?==0{s=s+p[1]}
}
print(if s==""{str(i)}else{s})
}
