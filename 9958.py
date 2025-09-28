n = int(input( ))
a = list(map(int, input( ).split( )))
b = [ ]
for i in a:
    if i < 0 and i%2 != 0:
        b.append(i)
if len(b) == 0:
    print("NO")
else:
    s = 0
    for m  in b:
        s += m
    print(s/ len(b))