var m={}
for c in chars(lower(read_input()?)){
if c>="a" and c<="z"{m=update(m,c,0,fn(v){v+1})}
}
for k in sort_by(sort(keys(m)),fn(k){-m[k]}){print(k,m[k])}
