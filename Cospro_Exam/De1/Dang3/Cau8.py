# from itertools import combinations 

# def solution(nums, target):
#     count = 0
    
#     for a, b in combinations(nums, 2):
#         if a + b == target:
#             count += 1
    
#     return count


def solution(nums, target):
    count = 0
    n = len(nums)
    
    for i in range(n):
        for j in range(i+1, n):
            if nums[i] + nums[j] == target:
                count += 1
    
    return count

print(solution([1, 2, 3, 4, 5], 6))