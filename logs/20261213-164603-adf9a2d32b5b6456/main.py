danh_sach = input().split()
dem = {}
for x in danh_sach:
    dem[x] = dem.get(x, 0) + 1
print(dem)