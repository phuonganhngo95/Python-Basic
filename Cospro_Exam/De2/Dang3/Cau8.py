# Câu 8
def solution(nums, target):
    i, j = 0, len(nums) - 1
    while i < j:
        s = nums[i] + nums[j]
        if s == target:
            return [i, j]
        elif s < target:
            i += 1
        else:
            j -= 1
    return [-1, -1]

print(solution([1, 2, 3, 4], 9))