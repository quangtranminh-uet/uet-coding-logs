danh_sach = list(map(int, input().split()))
dao = []
for i in range(len(danh_sach) - 1, -1, -1):
  dao.append(danh_sach[i])
print(dao)