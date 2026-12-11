# Chi phí và quản lý tài nguyên

| Chỉ số | Kết quả quan sát | Ý nghĩa |
|---|---|---|
| Ngân sách Learner Lab | $0/$50 sau End Lab phiên đầu | Số liệu hiển thị, có thể cập nhật trễ |
| Cost and Usage | $0.00 tháng hiện tại khi mở lại | Không phải hóa đơn cuối dự án |
| Hạ tầng mạng | Còn tồn tại sau Start Lab | End Lab không xóa tài nguyên |
| Kết thúc phiên đầu | Đã End Lab, timer 00:00 | Chưa xác nhận cleanup đầy đủ |
| Phiên kiểm tra bổ sung | Chưa xác nhận trạng thái kết thúc | Cần kiểm tra lại |

## Quản lý chi phí
Hạ tầng VPC, subnet, route table, IGW, SG không có phí duy trì riêng; lưu lượng, IPv4 công khai, NAT, endpoint, compute, storage và dịch vụ khác có thể tính phí. Không suy ra chi phí toàn tài khoản từ việc dự án chưa tạo EC2/RDS.

## Rà soát cuối phiên
Tại cả hai Region, kiểm tra EC2 (Instances, Volumes, Elastic IPs), RDS (Databases), VPC (NAT gateways, Endpoints) và các dịch vụ dự án đã sử dụng. Chỉ dừng/xóa tài nguyên thuộc dự án theo quy định; không xóa tài nguyên Lab hoặc dự án khác. Lưu minh chứng chi phí và trạng thái trước/sau. Kiểm tra với GVHD về việc giữ tài nguyên nền tảng giữa các phiên; End Lab không thay thế cleanup.

Chưa có kết quả rà soát đầy đủ hai Region, không ghi nhận đã hoàn tất.
