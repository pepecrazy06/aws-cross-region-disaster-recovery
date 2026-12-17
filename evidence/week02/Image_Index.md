# Đối chiếu minh chứng tuần 02

[Mở danh mục ảnh](README.md)

Các ảnh 01–31 không hiện đồng hồ chụp. Ngày tạo ở ảnh 20–21 thuộc về Key Pair và bucket. Không dùng tên tệp hoặc giờ lưu tệp để suy ra giờ thao tác AWS. Cần đối chiếu sự kiện CloudTrail cho các thao tác tạo tài nguyên.

| Ảnh | Phạm vi kiểm chứng | Giới hạn |
|---|---|---|
| 01 | Console Cost and usage | Không thể hiện số dư Lab |
| 02–08 | VPC hai vùng | 06 thiếu Account ID và Region. Đối chiếu VPC ID với 07–08 |
| 09–10, 23 | Inbound Security Groups | Chưa kiểm tra kết nối thực tế. 09 đã che nguồn SSH |
| 11–12, 22 | DB subnet groups | 11 chụp trước khi bổ sung tags ở 12 |
| 13 | Lỗi Search | Thanh điều hướng Global, view us-east-1 |
| 14–19 | Tags đại diện | Chưa bao phủ mọi subnet và route table |
| 20–21 | Key Pair và S3 | Chưa xác nhận CRR |
| 24–30 | Trước khi tạo RDS và các lựa chọn trên form | Chưa chứng minh cấu hình đã áp dụng |
| 31 | RDS Creating | Chưa chứng minh kết nối MySQL |
| 32, 35 | Sự kiện RDS ngày 16/12/2026, UTC+7 | Giờ sự kiện khác giờ chụp và không phải RTO |
| 33–34, 36–37 | Cấu hình và trạng thái | Không hiện đồng hồ chụp. 36 hiển thị ngày hết hạn chứng chỉ |
| 38–40 | Biểu mẫu, chi phí và ngân sách | Không có giờ chụp. 40 không có Region hoặc Account ID, Vocareum từng báo lỗi truy xuất chi phí |
| 41 | Instance, LabRole, subnet và thời gian launch | Giờ launch khác giờ chụp |
| 42–43 | Thay đổi SSH /32, đã che IP | Không có giờ chụp, không chứng minh đăng nhập |
| 44 | Trang Flask thực tế qua SSH tunnel | UTC do ứng dụng ghi khi phục vụ yêu cầu, Account ID từ STS. Đây là ảnh ứng dụng bổ sung cho Console |
| 45–48 | AMI và snapshot Available ở hai vùng | Giờ tạo trên Console (AMI UTC, RDS UTC+7), chưa có giờ chụp. Đã che danh tính phiên, tên quản trị và ID khóa RDS |
| 49–56 | CRR và bản chép riêng | 51, 52 và 56 ghi Last modified (UTC+7). Các ảnh còn lại không hiển thị giờ chụp |
| 57–60 | Timeout trên Console | Không có giờ chụp. Timeout chưa chứng minh thiếu quyền |
| 61–63 | Run Command từ us-east-1 | Giờ UTC trong kết quả. 63 hiển thị cả hai vùng và ID bản sao EC2 |
| 64 | Primary sau khi bật lại Lab | Giờ Run Command UTC, 06:17:42–06:17:50. Chưa bắt đầu diễn tập |
| 65–71 | Diễn tập và AWS Backup RDS | 65, 68–70 có giờ UTC và Account ID. 66–67 ghi trạng thái tại Oregon, 71 ghi ngân sách Learner Lab. Đã che danh tính và ID phiên trình duyệt |
| 72 | AWS Backup RDS hoàn tất | Hiện giờ UTC, Account ID, hai Region và Recovery Point ARN. Đã che ID phiên trình duyệt |
