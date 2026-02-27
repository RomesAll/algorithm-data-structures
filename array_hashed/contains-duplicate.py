from collections import Counter
def check_duplicates_counter(nums):
    counter = Counter(nums)
    if counter.most_common(1)[-1][-1] > 1:
        return False
    return True

def check_duplicates(nums):
    unique = []
    for i in nums:
        if i in unique:
            return False
        unique.append(i)
    return True


print(check_duplicates([1,2,3,15,]))