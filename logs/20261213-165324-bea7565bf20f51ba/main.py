t = tuple(map(int, input().split()))
chan = []
le = []
for x in t:
    if x % 2 == 0:
       chan.append(x)
    else:
      le.append(x)
chan = tuple(chan)
le = tuple(le)
print(chan)
print(le)