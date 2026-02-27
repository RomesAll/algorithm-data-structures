a = [1,4,10,11]
b = [2,3,3,4,8]
c = []
n, m = len(a), len(b)
i, j = 0, 0
while i < n and j < m:
    if a[i] < b[j]:
        c.append(a[i])
        i += 1
    else:
        c.append(b[j])
        j += 1
c += a[i:] + b[j:]
print(c)
