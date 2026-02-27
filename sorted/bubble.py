a = [7,5,-8,0,10,11]
n = len(a)
for i in range(n-1):
    for j in range(0, n-1-i):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
print(a)