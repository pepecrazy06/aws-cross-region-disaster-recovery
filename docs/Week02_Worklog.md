# NHẬT KÝ CÔNG VIỆC – TUẦN 02 (đang thực hiện)

**Sinh viên:** Thái Nhựt Huy — 24110227  
**Nhóm:** Monitoring & Operations

| Ngày | Vai trò | Nội dung công việc | Thời lượng (giờ) | Kết quả |
|---|---|---|---|---|
| 16/12/2026 | Triển khai và kiểm chứng | Rà soát Primary và Recovery, kiểm tra chi phí Console | Chờ xác nhận | Xác định hạ tầng cần bổ sung |
| 16/12/2026 | Triển khai | Tạo Recovery VPC, subnet, route table, IGW | Chờ xác nhận | Workflow Success; Resource map đúng thiết kế |
| 16/12/2026 | Triển khai bảo mật | Tạo Recovery Web/DB SG, kiểm tra Primary DB SG | Chờ xác nhận | Inbound rules đúng dự kiến |
| 16/12/2026 | Triển khai | Tạo DB Subnet Group hai vùng và tags | Chờ xác nhận | 2 private subnet/nhóm trên 2 AZ |
| 16/12/2026 | Kiểm chứng | Rà soát tags thủ công, ghi nhận giới hạn Resource Explorer, kiểm tra S3 và Key Pair | Chờ xác nhận | Các cấu hình đại diện được xác nhận |
| 16/12/2026 | Tài liệu | Tổng hợp kết quả, chuẩn bị minh chứng và cập nhật Git (AI hỗ trợ) | Chờ xác nhận | Hồ sơ đợt 1 |
| 16/12/2026 | Cấu hình và giám sát | Sinh viên xác nhận tạo RDS và tự nhập mật khẩu. AI thao tác Console, chụp ảnh và kiểm thử Flask cục bộ | Chờ xác nhận | [RDS Primary](../week02/docs/06-rds-deployment.md) và [ảnh](../evidence/week02/README.md) |
| 17/12/2026 | Triển khai và kiểm thử | Sinh viên xác nhận triển khai và nhập mật khẩu. AI hỗ trợ xử lý SSH, cài Flask, kiểm thử, chụp ảnh và quản lý Git | Chờ xác nhận | [Đọc và ghi MySQL, S3](../week02/docs/07-ec2-flask-deployment.md) |
| 17/12/2026 | Sao lưu liên vùng | Sinh viên duyệt tạo và copy. AI chạy CLI và xác minh Console | Chờ xác nhận | [AMI và RDS](../week02/docs/08-cross-region-copies.md) |
| 17/12/2026 | Kiểm thử S3 | AI cấu hình CRR, so sánh SHA-256 và chép riêng tệp cũ theo xác nhận của sinh viên | Chờ xác nhận | [S3 CRR](../week02/docs/10-s3-replication.md) |
| 17/12/2026 | AWS Backup | AI xử lý timeout qua Systems Manager, gửi job và kiểm tra kết quả theo xác nhận của sinh viên | Chờ xác nhận | [AWS Backup](../week02/docs/11-aws-backup.md) |
| 17/12/2026 | Chuẩn bị diễn tập | Sinh viên nhập lại drapp qua SSM. AI kiểm tra HTTP, MySQL, S3 và Oregon | Chờ xác nhận | [Ảnh 64](../evidence/week02/images/64-primary-ready.png) |
| 17/12/2026 | Diễn tập sơ bộ | Sinh viên duyệt diễn tập và nhập drapp. AI khôi phục EC2/RDS ở Oregon, đối chiếu UUID và SHA-256, ghi T0/T1 và kiểm tra Primary sau khi bật lại | Chờ xác nhận | [Kết quả diễn tập](../week02/docs/12-failover.md) |
| | | **Tổng giờ đã xác nhận** | **Chưa xác nhận** | Mục tiêu tối thiểu 8 giờ/tuần |

Không ghi khống thời lượng. Sinh viên bổ sung giờ làm thực tế theo từng ngày trước khi nộp; thời gian hỗ trợ tự động không tự động tính là thời gian làm việc của sinh viên.

Mốc cần chốt: sinh viên xác nhận số giờ thực tế theo từng ngày. Xem [hồ sơ](../week02/README.md).
