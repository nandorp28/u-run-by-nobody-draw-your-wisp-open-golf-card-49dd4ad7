let m={I:1,V:5,X:10,L:50,C:100,D:500,M:1000}
var t=0
for x in read_lines()?{
for i,c in x{
let v=m[c]
t=t+if i+1<len(x) and m[x[i+1]]>v{-v}else{v}
}
}
var o=""
for p in [[1000,"M"],[900,"CM"],[500,"D"],[400,"CD"],[100,"C"],[90,"XC"],[50,"L"],[40,"XL"],[10,"X"],[9,"IX"],[5,"V"],[4,"IV"],[1,"I"]]{
while t>=p[0]{o=o+p[1];t=t-p[0]}
}
print(o)
