# Tuần 03 — Tích hợp, bảo mật, giám sát và tự động hóa

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy — 24110227 |
| GVHD | Huỳnh Xuân Phụng |
| Nhóm | Monitoring & Operations |

## Tiến độ đợt đầu buổi 1 ngày 21/12/2026

| Hạng mục | Trạng thái |
|---|---|
| Rà soát hạ tầng và ngân sách | Đã kiểm tra EC2, RDS, AMI, snapshot, S3 và vault ở hai Region |
| Rà soát bảo mật | Đã kiểm tra RDS private, inbound TCP 3306 và S3 Block Public Access |
| Tích hợp ứng dụng | Đang chờ cấu hình lại Flask Primary và khởi động Recovery khi cần |
| CloudWatch | Đã đọc metric EC2 và RDS Primary, xác minh chưa có alarm hai vùng và rà soát log group. Còn giám sát Flask và thử alarm |
| CloudFormation | Theo kế hoạch buổi 2 |
| Route 53 hoặc mô phỏng và đo lại RPO MySQL | Chưa thực hiện |
| Quản lý tài nguyên | Hai EC2 Stopped, yêu cầu dừng hai RDS đã được chấp nhận. Sinh viên xác nhận đã End Lab |
| Nhật ký và minh chứng | 0,5 giờ thực tế theo xác nhận sinh viên, 15 ảnh |

[Lịch ba buổi](../week02/docs/13-week03-plan.md) · [Biên bản khảo sát buổi 1](docs/01-initial-review.md) · [Nhật ký công việc](../docs/Week03_Worklog.md) · [Minh chứng Tuần 3](../evidence/week03/README.md).
