n = int(input( ))
a = list(map(int, input( ).split( )))
b = [ ]
for i in a:
    if i < 0:
        b.append(i)
if len(b) == 0:
    print("NO")
else:
    print(min(b))