# Tuần 02 — Triển khai hệ thống DR (đang thực hiện)

**Sinh viên:** Thái Nhựt Huy — MSSV 24110227  
**GVHD:** Huỳnh Xuân Phụng  
**Nhóm:** Monitoring & Operations  
**Cập nhật:** 17/12/2026 — đợt 4

## Kết quả nền tảng
- Xác minh lại VPC Primary, hai S3 bucket và Key Pair Recovery từ tuần 1.
- Tạo mạng Recovery tại us-west-2: VPC, 4 subnet, 4 route table (kể cả main), 1 IGW; bật DNS.
- Tạo Web/DB Security Group Recovery; xác minh DB SG Primary.
- Tạo DB Subnet Group ở hai Region, mỗi nhóm gồm hai private subnet trên hai AZ.
- Kiểm tra tags đại diện; bổ sung tags cho Main Route Table Recovery và DB Subnet Group hai vùng.
- Resource Explorer từ chối quyền Search; chuyển sang kiểm tra thủ công.

## Hồ sơ
| Tài liệu | Nội dung |
|---|---|
| [Kiểm tra nền tảng](docs/01-foundation-verification.md) | Tài nguyên giữ lại |
| [Mạng Recovery](docs/02-recovery-network.md) | VPC, subnet, định tuyến, tags |
| [Security Groups](docs/03-security-groups.md) | Kiểm soát truy cập |
| [DB Subnet Groups](docs/04-db-subnet-groups.md) | Mạng cơ sở dữ liệu |
| [Giới hạn Lab](docs/05-lab-limitations.md) | IAM, chi phí, giới hạn minh chứng |
| [RDS Primary](docs/06-rds-deployment.md) | Cấu hình MySQL và minh chứng |
| [EC2 và Flask](docs/07-ec2-flask-deployment.md) | Kiểm thử ứng dụng với MySQL và S3 |
| [AMI và snapshot RDS](docs/08-cross-region-copies.md) | Bốn bản nguồn và đích, ảnh 45–48 |
| [S3 CRR](docs/10-s3-replication.md) | SHA-256 và xử lý tệp cũ, ảnh 49–56 |
| [AWS Backup](docs/11-aws-backup.md) | Job ID, recovery point và lỗi Console, ảnh 57–63 |
| [Diễn tập sơ bộ](docs/12-failover.md) | Kiểm tra Primary, ảnh 64 và cách đo RTO/RPO |
| [Mã Flask](app/app.py) · [Kiểm thử](app/test_app.py) | [Hướng dẫn chạy](app/README.md) và [giao diện](app/templates/index.html) |
| [Cài đặt](scripts/install.sh) · [Khởi tạo](scripts/bootstrap.py) | [SQL](scripts/init-db.sql) và [kiểm thử HTTP](scripts/smoke-test.sh) |
| [Báo cáo tiến độ](../docs/Week02_Report.md) | Kết quả và công việc còn lại |
| [Worklog](../docs/Week02_Worklog.md) | Thời lượng chờ sinh viên xác nhận |
| [Danh mục minh chứng](../evidence/week02/README.md) | Ảnh Console và giới hạn đối chiếu thời gian |

## Triển khai và diễn tập
Đợt 2 đã tạo [RDS Primary](docs/06-rds-deployment.md). Ngày 17/12, [đã triển khai Flask, kiểm thử EC2–RDS–S3](docs/07-ec2-flask-deployment.md). Đợt 4 đã xác minh [AMI và snapshot RDS liên vùng](docs/08-cross-region-copies.md). Đã [kiểm thử S3 CRR](docs/10-s3-replication.md) thành công. [AWS Backup](docs/11-aws-backup.md) đã sao lưu EC2 và RDS, đã xác minh recovery point của cả hai tại Oregon.

[Kết quả diễn tập sơ bộ và số liệu thời gian khôi phục](docs/12-failover.md).

Theo phản hồi GVHD ngày 11/12, bổ sung failover sơ bộ và đo thời gian khôi phục ngay tuần 2. Tuần 4 vẫn thực hiện diễn tập tổng thể. Các số liệu Tuần 2 phản ánh lần diễn tập sơ bộ qua Session Manager.

AI hỗ trợ hướng dẫn cấu hình, phân tích ảnh và soạn/cập nhật Git. Đợt 2, AI hỗ trợ thao tác Console theo xác nhận của sinh viên, lưu ảnh và viết mã. Sinh viên tự nhập mật khẩu và chịu trách nhiệm kiểm chứng.
