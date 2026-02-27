def longest_consecutive_sequence(nums):
    sorted_nums = sorted(nums) #[1,1,2,3,4,6,7]
    last_nums = sorted_nums[0]
    sequence = [[last_nums]]
    for num in sorted_nums:
        if num == last_nums:
            continue
        match (num - last_nums):
            case 1:
                sequence[-1].append(num)
            case _:
                sequence.append([num])
        last_nums = num
    return len(max(sequence, key=len))

print(longest_consecutive_sequence([0,3,7,2,5,8,4,6,0,1]))