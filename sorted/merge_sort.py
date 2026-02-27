def merge_list(a, b):
    c = []
    n, m = len(a), len(b)
    i, j = 0, 0
    while i < n and j < m:
        if a[i] <= b[j]:
            c.append(a[i])
            i += 1
        else:
            c.append(b[j])
            j += 1
    c += a[i:] + b[j:]
    return c

def split_and_merge_list(a):
    mid = len(a) // 2
    a1 = a[:mid]
    a2 = a[mid:]
    if len(a1) > 1:
        a1 = split_and_merge_list(a1)
    if len(a2) > 1:
        a2 = split_and_merge_list(a2)
    return merge_list(a1, a2)

a = [2,1,4,3]
a = split_and_merge_list(a)
print(a)