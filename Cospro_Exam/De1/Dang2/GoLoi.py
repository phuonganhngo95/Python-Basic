# # Câu 5
def solution(n):
    count = 0
    while n > 0:
        count += 1
        n //= 10
    return count
print(solution(10))

# # Câu 6
def solution(score):
    if score >= 90:
        return "A"
    elif score >= 70:
        return "B"
    else:
        return "C"
print(solution(10))

# Câu 7
def solution(a):
    best = 0
    for i in range(len(a) - 1):
        best = max(best, abs(a[i] - a[i + 1]))
    return best
print(solution([1, 7]))