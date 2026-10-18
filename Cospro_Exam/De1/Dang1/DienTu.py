# Câu 1
def solution(a, b):
    q = a // b
    r = a % b
    return f"{q} {r}"

# Câu 2
def solution(n):
    total = 0
    for i in range(2, n + 1, 2):
        total += i
    return total

# Câu 3
def solution(s):
    cnt = {}
    for ch in s:
        cnt[ch] = cnt.get(ch, 0) + 1
    return cnt

# Câu 4
def solution(nums): 
    prefix = [0] 
    for x in nums: 
        prefix.append(prefix[-1] + x) 
    return prefix