import random

def quick_sort(a):
    if len(a) > 1:
        x = a[random.randint(0, len(a)-1)]
        low = [v for v in a if v < x]
        eq = x
        hi = [v for v in a if v > x]
        return quick_sort(low) + [eq] + quick_sort(hi)
    return a

a = [9,5,-3,4,7,8,-8]
a = quick_sort(a)
print(a)