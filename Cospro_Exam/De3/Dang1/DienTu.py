# Câu 1
def solution(m):
    result = []
    for row in m:
        total = 0
    
        for x in row:    # Keyword đề bài : Tổng từng hàng
            total += x
            
        result.append(total)   # Đưa total đã tính vào trong result
    
    return result

print(solution([[1, 2], [3, 4]]))

# Câu 2
def solution(nums):
    return sorted(set(nums))    # set: Đưa ra các số khác nhau
                                # sorted: Sắp xếp (mặc định tăng dần)

print(solution([3, 1, 3, 2, 1]))

# Câu 3
# "" là chuỗi không được lưu trong biến -> dùng join
# product(p, repeat=q)  
from itertools import product
def solution(n):               
    return ["".join(p) for p in product("01", repeat=n)]

print(solution(2))

# Câu 4
def solution(n):
    dp = [0] * (n + 2)
    dp[1] = 1   # Số vị trí 1 là 1
    dp[2] = 1   # Số vị trí 2 là 1
    
    for i in range(3, n + 1):
        dp[i] = dp[i-1] + dp[i -2]  # Công thức Fibonacci
        
    return dp[n]

print(solution(4))