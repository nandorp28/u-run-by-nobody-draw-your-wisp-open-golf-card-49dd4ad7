var s=""
var i=0
fn t(){
if s[i]=="("{
i=i+1
let v=a()
i=i+1
v
}else{
var v=0
while i<len(s) and s[i]>="0" and s[i]<="9"{
v=v*10+parse_int(s[i])?
i=i+1
}
v
}
}
fn m(){
var v=t()
while i<len(s) and s[i]=="*"{
i=i+1
v=v*t()
}
v
}
fn a(){
var v=m()
while i<len(s) and (s[i]=="+" or s[i]=="-"){
let o=s[i]
i=i+1
let w=m()
v=if o=="+"{v+w}else{v-w}
}
v
}
for x in read_lines()?{
s=x
i=0
print(a())
}
