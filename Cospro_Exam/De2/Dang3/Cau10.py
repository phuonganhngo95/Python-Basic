# Thuật toán quay lui: Thử từng phương pháp một, nếu phương pháp
# không thỏa mãn với yêu cầu đề bài hoặc kết thúc thì sẽ quay về bước trước đó
# để thực hiện với phương án khác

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

# Ví dụ chạy: solution(3)
# Bắt đầu bt(""):
#     - Nhánh "0" -> "00" -> "000" (đủ 3 ký tự, lưu), quay lui thêm "1" -> "001" (lưu)
#     - Quay lại "0", thêm "1" -> "01" -> chỉ được thêm "0" -> "010" (lưu)
#     - Quay lại "", thêm "1" -> "1" -> chỉ được thêm "0" -> "10" -> thêm "0" thành "100" (lưu), quay lui thêm "1" thành "101" (lưu)
# Kết quả trả về: ['000', '001', '010', '100', '101']