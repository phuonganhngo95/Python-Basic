# Câu 9
def solution(intervals):
    count = 0
    
    # Lưu thời điểm kết thúc của cuộc họp gần nhất đã chọn (ban đầu đặt là âm vô cực -inf để cuộc họp đầu tiên luôn được chọn)
    last_end = float("-inf") 
    for start, end in sorted(intervals, key=lambda x: x[1]):
        if start >= last_end:
            count += 1
            last_end = end
    return count

print(solution([[1, 10], [2, 3], [4, 5], [6, 7]]))

# Cách 2: Làm tường minh hơn
def solution(intervals):
    # Bước 1: Tạo danh sách mới, đưa giờ kết thúc lên trước để dễ sắp xếp
    ds_moi = []
    for hop in intervals:
        bat_dau = hop[0]
        ket_thuc = hop[1]
        ds_moi.append([ket_thuc, bat_dau])
    
    # Bước 2: Sắp xếp tăng dần (Python tự sắp theo ket_thuc vì nó đứng đầu)
    ds_moi.sort()
    
    # Bước 3: Chọn cuộc họp đầu tiên (kết thúc sớm nhất)
    so_cuoc_hop = 1
    gio_ket_thuc_cuoi = ds_moi[0][0]
    
    # Bước 4: Duyệt từ cuộc họp thứ 2 trở đi
    for i in range(1, len(ds_moi)):
        ket_thuc = ds_moi[i][0]
        bat_dau = ds_moi[i][1]
        
        # Nếu giờ bắt đầu không trùng giờ kết thúc trước đó -> Chọn!
        if bat_dau >= gio_ket_thuc_cuoi:
            so_cuoc_hop += 1
            gio_ket_thuc_cuoi = ket_thuc
            
    return so_cuoc_hop
print(solution([[1, 10], [2, 3], [4, 5], [6, 7]]))