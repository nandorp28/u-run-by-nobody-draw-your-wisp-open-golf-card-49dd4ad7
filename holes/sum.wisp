var t=0
var b=0
for x in read_lines()?{
t=t+unwrap_or(parse_int(x),0)
if is_err(parse_int(x)){b=b+1}
}
print(t,b)
