n = int(input())
a = list(map(int, input().split()))
b = []
for i in range(n):
    if a[i] % 5 == 0:
          b.append(a[i])
if len(b) == 0:
    print("NO")
else:
   print(len(b))
for i in range(len(b)-1, -1, -1):
     print(b[i], end=' ')