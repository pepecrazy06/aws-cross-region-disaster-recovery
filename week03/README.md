# Tuần 03 — Tích hợp, bảo mật, giám sát và tự động hóa

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy — 24110227 |
| GVHD | Huỳnh Xuân Phụng |
| Nhóm | Monitoring & Operations |

## Kết quả kỹ thuật ngày 21/12/2026 và rà soát hồ sơ ngày 22/12/2026

| Hạng mục | Trạng thái |
|---|---|
| Rà soát hạ tầng và ngân sách | Đã kiểm tra EC2, RDS, AMI, snapshot, S3 và vault ở hai Region |
| Rà soát bảo mật | Đã kiểm tra RDS private, inbound TCP 3306 và S3 Block Public Access |
| Tích hợp ứng dụng | Primary `/health`, `/ready` và kiểm tra hash hai tệp S3 thành công, đã bật lại Flask sau bài thử |
| CloudWatch | Đã triển khai custom metric, log group, alarm và lấy mẫu định kỳ. Kiểm thử thực tế OK → ALARM → OK |
| CloudFormation | Mẫu 17 tài nguyên, validate và change set thành công. Stack CREATE_COMPLETE; EC2/RDS Recovery được kiểm thử thành công |
| Route 53 hoặc mô phỏng | Đã chuyển đầu kiểm thử qua SSM sang Recovery, kiểm thử HTTP/MySQL/S3, quay trở về Primary thành công |
| RPO MySQL | **5 phút 54,043 giây, đạt ≤ 30 phút, giảm khoảng 95,04% so với Tuần 2**; ba marker khôi phục và một marker sau snapshot vắng mặt |
| Quản lý tài nguyên | Xác minh 3 EC2 Stopped và 3 RDS Stopped temporarily, sinh viên xác nhận End Lab. Giữ bản sao và stack; ngân sách quan sát cuối phiên 4/50 USD |
| Nhật ký và minh chứng | 8,0 giờ theo xác nhận của sinh viên, 76 ảnh minh chứng cho phần thực hành AWS ngày 21/12 |

[Báo cáo Tuần 3](../docs/Week03_Report.md) · [Kế hoạch Tuần 3](../week02/docs/13-week03-plan.md) · [Biên bản khảo sát](docs/01-initial-review.md) · [Biên bản tích hợp và CloudWatch](docs/02-integration-cloudwatch.md) · [Biên bản CloudFormation](docs/03-cloudformation.md) · [Biên bản RPO](docs/04-rpo-mysql.md) · [Mô phỏng chuyển hướng](docs/05-route53-simulation.md) · [Quản lý chi phí](docs/06-cost-and-cleanup.md) · [Kế hoạch Tuần 4](docs/07-week04-plan.md) · [Nhật ký công việc](../docs/Week03_Worklog.md) · [Minh chứng Tuần 3](../evidence/week03/README.md).
