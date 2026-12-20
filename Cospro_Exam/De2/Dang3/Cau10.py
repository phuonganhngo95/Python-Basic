# Thuật toán quay lui: Thử từng phương pháp một, nếu phương pháp
# không thỏa mãn với yêu cầu đề bài thì sẽ quay về bước trước đó
# để thực hiện với phương án khác

# VD: 001(true) -> 010(true) -> 011(false: quay về 010 tìm cách khác) 

# Câu 10
def solution(n):
    res = []
    def bt(s):
        if len(s) == n:
            res.append(s)
            return
        bt(s + "0")
        
        # Số chuỗi null thì chọn 1
        # Số cuối là 0 thì thêm 1
        # Số cuối là 1 thì bỏ qua
        if not s or s[-1] != "1": 
            bt(s + "1")
    bt("")
    return res

print(solution(3))