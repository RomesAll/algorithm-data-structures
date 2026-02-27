def twoSum(nums, target):
    temp_value = {}
    for i,v in enumerate(nums):
        if target - v in temp_value:
            return [temp_value[target - v], i]
        temp_value[v] = i
        print(temp_value)
    return None

print(twoSum([1,2,3,4,5,6,7,8], 9))