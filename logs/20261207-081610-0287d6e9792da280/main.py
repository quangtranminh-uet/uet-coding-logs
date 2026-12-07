def is_perfect_number(x:int) -> bool:
    if x <= 1:
        return False
    tong_uoc = 1
    i = 2
    while i * i <= x:
        if x % i == 0:
            tong_uoc += i
            uoc_doi = x // i
            if uoc_doi != i:
                tong_uoc += uoc_doi
            i += 1
    return tong_uoc == x
x = int(input())
print(is_perfect_number(x))