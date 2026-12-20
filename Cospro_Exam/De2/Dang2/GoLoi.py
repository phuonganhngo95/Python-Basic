# Câu 5
def solution(nums):
    total = sum(nums)
    return "Tong: " + str(total)  # total -> str(total)

print(solution([1, 2, 3]))

# Câu 6
def solution(n):
    if n % 2 == 0: # sai toán tử = -> ==
        return "chan"
    return "le"

print(solution(4))

# Câu 7
def solution(m):
    n = len(m)
    total = 0
    for i in range(n):
        total += m[i][n - 1 - i] # sai n-i -> n-1-i Vì i + 1 thì n-1 tương ứng độ đài
    return total

print(solution([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))