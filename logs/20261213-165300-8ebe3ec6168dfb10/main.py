t = tupple(map(int, input().split()))
chan = []
le = []
for x in t:
    if x % 2 == 0:
       chan.append(x)
    else:
      le.append(x)
chan = tupple(chan)
le = tupple(le)
print(chan)
print(le)