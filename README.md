# 🚀 Giải Bài Toán Người Đi Du Lịch (TSP) Bằng Thuật Toán Greedy & Tối Ưu 2-Opt

Dự án này triển khai chương trình giải bài toán **Traveling Salesperson Problem (TSP)** bằng thuật toán **Greedy Search (Nearest Neighbor)** kết hợp hai nâng cấp quan trọng để tìm ra lộ trình tối ưu nhất.

## 🛠️ Các Tính Năng Nổi Bật Trong Code
* **Greedy (Nearest Neighbor):** Thuật toán tìm kiếm tham lam, luôn chọn thành phố gần nhất chưa ghé thăm từ điểm hiện tại.
* **Nâng cấp 1 (Tối ưu 2-Opt):** Thuật toán cải tiến giúp gỡ các đường đi bắt chéo nhau, giảm tổng chi phí lộ trình một cách hiệu quả.
* **Nâng cấp 2 (Multi-start Khảo sát đa điểm):** Chạy thử nghiệm thuật toán xuất phát từ **tất cả các thành phố** có trong danh sách để sàng lọc và đưa ra kết quả kết luận hoàn hảo nhất.

## 💻 Cách Chạy Chương Trình
Chương trình được viết hoàn toàn bằng ngôn ngữ **Python 3** và không cần cài đặt thêm thư viện ngoài (chỉ sử dụng logic thuần và kiểu dữ liệu cơ bản).

Để chạy thử nghiệm ma trận khoảng cách, bạn thực thi lệnh:
```bash
python main.py
