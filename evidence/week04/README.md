# Danh mục minh chứng Tuần 4

## Buổi 1 ngày 26/12/2026

| STT | Ảnh | Phạm vi | Kết quả thấy trên ảnh |
|---|---|---|---|
| 01 | [Snapshot Oregon](images/01-oregon-snapshots.png) | `us-west-2` | Ba RDS snapshot thủ công ở trạng thái Available |
| 02 | [RDS Primary trước khi bật](images/02-primary-rds-before-start.png) | `us-east-1` | `dr-primary-db` đang dừng ở đầu buổi |
| 03 | [Kiểm thử tích hợp](images/03-primary-smoke-test.png) | Primary và S3 hai vùng | Flask phục vụ, đọc được 6 bản ghi MySQL, SHA-256 của 2 tệp S3 khớp giữa hai vùng và CloudWatch chấp nhận mẫu `AppReady=1` |
| 04 | [CloudWatch OK và yêu cầu dừng RDS](images/04-cloudwatch-ok-rds-stopping.png) | `us-east-1` | Alarm ở trạng thái OK. RDS nhận yêu cầu dừng và chuyển sang Stopping |
| 05 | [EC2 Primary đã dừng](images/05-primary-ec2-stopped.png) | `us-east-1` | `dr-primary-web` ở trạng thái Stopped |
| 06 | [RDS Primary đã dừng](images/06-primary-rds-stopped.png) | `us-east-1` | `dr-primary-db` đã dừng tạm thời |
| 07 | [Sau End Lab](images/07-learner-lab-terminated.png) | Learner Lab | Đèn AWS đỏ, bộ đếm 00:00 và mức sử dụng hiển thị 5,4/50 USD |

Mốc kỹ thuật trong đầu ra terminal theo UTC. Ngày trong worklog theo giờ Việt Nam. [Biên bản Buổi 1](../../week04/docs/01-preflight.md).
