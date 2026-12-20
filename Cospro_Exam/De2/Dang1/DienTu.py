# Câu 1
def solution(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

print(solution("Never odd or even"))
print(solution("abc"))

# Câu 2
def solution(nums):
    squares = [x * x for x in nums if x % 2 == 0]
    return sum(squares)

print(solution([1, 2, 3, 4]))

# Câu 3
from itertools import permutations

def solution(s):
    return ["".join(p) for p in permutations(s)]

print(solution("abc"))

# Câu 4
def solution(nums, k):
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best

print(solution([1, 4, 2, 10, 2, 3, 1, 0, 20], 4))