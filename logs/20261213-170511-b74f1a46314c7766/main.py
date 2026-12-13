danh_sach1 = list(map(int, input().split()))
danh_sach2 = list(map(int, input().split()))
danh_sach2 = []
chung = []
for x in danh_sach1:
    if x in danh_sach2 and x not in chung:
        chung.append(x)
print(chung)