# Chi phí và quản lý tài nguyên

| Chỉ số | Kết quả quan sát | Ý nghĩa |
|---|---|---|
| Ngân sách Learner Lab | $0/$50 sau End Lab phiên đầu | Số liệu hiển thị, có thể cập nhật trễ |
| Cost and Usage | $0.00 tháng hiện tại khi mở lại | Không phải hóa đơn cuối dự án |
| Hạ tầng mạng | Còn tồn tại sau Start Lab | End Lab không xóa tài nguyên |
| Kết thúc phiên đầu | Đã End Lab, timer 00:00 | Chưa xác nhận cleanup đầy đủ |
| Phiên cuối ngày 11/12 | End Lab thành công, 00:00, $0/$50 | Đã xác nhận kết thúc phiên |

## Quản lý chi phí
Hạ tầng VPC, subnet, route table, IGW, SG không có phí duy trì riêng; lưu lượng, IPv4 công khai, NAT, endpoint, compute, storage và dịch vụ khác có thể tính phí. Không suy ra chi phí toàn tài khoản từ việc dự án chưa tạo EC2/RDS.

## Rà soát cuối phiên
Tại cả hai Region, kiểm tra EC2 (Instances, Volumes, Elastic IPs), RDS (Databases), VPC (NAT gateways, Endpoints) và các dịch vụ dự án đã sử dụng. Chỉ dừng/xóa tài nguyên thuộc dự án theo quy định; không xóa tài nguyên Lab hoặc dự án khác. Lưu minh chứng chi phí và trạng thái trước/sau. Kiểm tra với GVHD về việc giữ tài nguyên nền tảng giữa các phiên; End Lab không thay thế cleanup.

Chưa có kết quả rà soát đầy đủ hai Region, không ghi nhận đã hoàn tất.

## Rà soát ngày 11/12/2026
Ngày 11/12/2026, trước khi tạo S3: EC2 Dashboard tại cả hai Region hiển thị 0 instances, 0 running, 0 EBS volumes, 0 snapshots, 0 Elastic IPs, 0 load balancers, 0 Auto Scaling Groups và 0 dedicated hosts. Capacity Reservations bị Access denied tại cả hai vùng. EC2 cost Global hiển thị $0.00 (6 tháng gần nhất); Cost and Usage tháng hiện tại và dự báo cuối tháng $0.00; Learner Lab hiển thị Used $0 of $50. Chưa xác minh RDS/NAT/endpoints; kết quả cuối phiên ở phần dưới.

S3 đã tạo sau lần kiểm tra ngân sách; chưa có kết quả kiểm thử upload hay CRR. Không coi $0 hiển thị trước tạo S3 là chi phí cuối phiên.
## Kết quả cuối phiên
Sau khi tạo S3 và Key Pair, Console Cost and Usage hiển thị chi phí tháng hiện tại và dự báo cuối tháng $0.00; Learner Lab hiển thị Used $0 of $50. End Lab thành công, biểu tượng đỏ và timer 00:00. Số liệu có thể cập nhật trễ; End Lab không xác nhận xóa tài nguyên. RDS/NAT/endpoints chưa được rà soát đầy đủ.
