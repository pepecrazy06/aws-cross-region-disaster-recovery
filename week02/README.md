# Tuần 02 — Triển khai hệ thống DR và diễn tập sơ bộ

**Sinh viên:** Thái Nhựt Huy — MSSV 24110227  
**GVHD:** Huỳnh Xuân Phụng  
**Nhóm:** Monitoring & Operations  
**Cập nhật:** 17/12/2026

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
| [AWS Backup](docs/11-aws-backup.md) | Job ID, recovery point ở hai vùng và lỗi Console, ảnh 57–63, 69–70, 72 |
| [Diễn tập sơ bộ](docs/12-failover.md) | T0/T1, đối chiếu MySQL và SHA-256, ảnh 64–69 |
| [Kế hoạch Tuần 3](docs/13-week03-plan.md) | Thứ tự, tiêu chí kiểm thử và điều kiện chuyển tiếp |
| [Mã Flask](app/app.py) · [Kiểm thử](app/test_app.py) | [Hướng dẫn chạy](app/README.md) và [giao diện](app/templates/index.html) |
| [Cài đặt](scripts/install.sh) · [Khởi tạo](scripts/bootstrap.py) | [SQL](scripts/init-db.sql) và [kiểm thử HTTP](scripts/smoke-test.sh) |
| [Báo cáo Tuần 2](../docs/Week02_Report.md) | Kiến trúc, triển khai, kết quả đo và đối chiếu yêu cầu GVHD |
| [Worklog](../docs/Week02_Worklog.md) | Tổng 8 giờ, theo bảng sinh viên cung cấp theo ngày |
| [Danh mục minh chứng](../evidence/week02/README.md) | Ảnh Console và giới hạn đối chiếu thời gian |

## Triển khai và diễn tập
Đợt 2 đã tạo [RDS Primary](docs/06-rds-deployment.md). Ngày 17/12, [đã triển khai Flask, kiểm thử EC2–RDS–S3](docs/07-ec2-flask-deployment.md). Đợt 4 đã xác minh [AMI và snapshot RDS liên vùng](docs/08-cross-region-copies.md). Đã [kiểm thử S3 CRR](docs/10-s3-replication.md) thành công. [AWS Backup](docs/11-aws-backup.md) đã sao lưu EC2 và RDS, đã xác minh recovery point của cả hai tại Oregon.

Ứng dụng Recovery được xác minh sau 25 phút 40,411 giây kể từ T0. RPO theo mẫu MySQL là 1 giờ 58 phút 51,417 giây, vượt ngưỡng 30 phút của Tuần 1. RPO theo mẫu S3 là 24,726 giây. [Kết quả diễn tập sơ bộ](docs/12-failover.md).

Theo phản hồi GVHD ngày 11/12, bổ sung failover sơ bộ và đo thời gian khôi phục ngay tuần 2. Tuần 4 vẫn thực hiện diễn tập tổng thể. Các số liệu Tuần 2 phản ánh lần diễn tập sơ bộ qua Session Manager.

AI hỗ trợ hướng dẫn cấu hình, phân tích ảnh và soạn/cập nhật Git. Đợt 2, AI hỗ trợ thao tác Console theo xác nhận của sinh viên, lưu ảnh và viết mã. Sinh viên tự nhập mật khẩu và chịu trách nhiệm kiểm chứng.

## Mốc lưu tài liệu

- [9cac70c](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/9cac70c) · Hạ tầng Recovery, RDS Primary và 37 ảnh đầu.
- [74372b7](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/74372b7) · Kiểm thử Flask, EC2, RDS và S3.
- [52e7eb9](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/52e7eb9) · AMI và snapshot RDS liên vùng.
- [f3731fe](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/f3731fe) · Kiểm thử CRR và SHA-256.
- [982abbb](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/982abbb) · AWS Backup EC2 hai vùng.
- [cfa940c](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/cfa940c) · Diễn tập sơ bộ, số liệu đo và xác nhận AWS Backup RDS tại Oregon.

Các mốc commit ghi nhận thời điểm lưu và cập nhật hồ sơ. Thời điểm thao tác AWS được đối chiếu theo từng minh chứng.
