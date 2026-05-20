# phân tích in và out
# input bài này em sẽ cho ng dùng nhập vaò doanh thu từng ngày em gán kiểu số nguyên
# output sẽ hiển thị tổng doanh thu cả tuần và doanh thu trung bình mỗi ngày và số ngày đạt mục tiêu doanh thu từ 5000000 trở lên
# giải pháp trong bài này em sẽ dùng dùng vòng lặp for chạy đúng 7 lần và mỗi lần lặp sẽ nhập doanh thu của 1 ngày 
# em sẽ tạo biến tích lũy để cộng doanh thu và dùng biến đếm để đếm số ngày đạt mục tiêu
# luồng code sẽ chạy 
# bắt đầu chương trình
# tạo biến tổng doanh thu bằng 0
# tạo biến đếm số ngày đạt mục tiêu bằng 0
# lặp từ ngày 1 đến ngày 7
# nhập doanh thu ngày hiện tại
# cộng doanh thu vào tổng
# nếu doanh thu >= 5000000
# tăng biến đếm lên 1
# tính doanh thu trung bình
# in báo cáo doanh thu
# kết thúc chương trình
# in tiêu đề chương trình
# tạo biến tổng doanh thu
total_revenue = 0
# tạo biến đếm số ngày đạt mục tiêu
target_days = 0
for day in range(1, 8, 1):
    # nhập doanh thu từng ngày
    daily_revenue = int(input(f"nhập doanh thu ngày {day}: "))
    # cộng doanh thu vào tổng
    total_revenue = total_revenue + daily_revenue
    # kiểm tra ngày đạt mục tiêu doanh thu
    if daily_revenue >= 5000000:
        # tăng biến đếm lên 1
        target_days = target_days + 1
# tính doanh thu trung bình mỗi ngày
average_revenue = total_revenue / 7
print(f"tổng doanh thu cả tuần: {int(total_revenue)} vnd")
print(f"doanh thu trung bình mỗi ngày: {int(average_revenue)} vnd")
print(f"số ngày đạt doanh thu mục tiêu từ 5000000 vnd: {target_days} ngày")