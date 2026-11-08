def solution(a, x):
    for i in range(len(a)):
        if a[i] == x:
            return i
        else:
            return -1

print(solution([1, 3, 5, 7, 9], 7))


def solution(a, x):
    lo = 0
    hi = len(a) - 1
    
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x:
            return mid
        elif a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
            
    return -1

print(solution([1, 3, 5, 7, 9], 4))