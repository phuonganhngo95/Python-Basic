# Câu 5
# Điều kiện trước đệ quy giới dừng nhân vô hạn
# Điều kiện trước đệ quy
def solution(n):
    if n <= 1:    
        return 1
    
    return n * solution(n - 1)

print(solution(5))

# Câu 6
def solution(nums):
    total = 0
    
    for x in nums:
        total += x
        
    return(total)   # Các lệnh PASS đề bài đều phải dùng return

print(solution([1, 2, 3]))
