def is_isomorphic(a: str, b: str) -> bool:
    map_ab = {}
    map_ba = {}
    for i in range(len(a)):
        ch_a = a[i]
        ch_b = b[i]
        if ch_a in map_ab and map_ab[ch_a] != ch_b:
            return False
        if ch_b in map_ba and map_ba[ch_b] != ch_a:
            return False
        map_ab[ch_a] = ch_b
        map_ba[ch_b] = ch_a
            return True
a, b = input().split()
print(is_isomorphic(a, b))