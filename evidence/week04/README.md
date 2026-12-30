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

## Buổi 2 ngày 27/12/2026

| STT | Ảnh | Phạm vi | Kết quả thấy trên ảnh |
|---|---|---|---|
| 08 | [T0 và Primary mất kết nối](images/08-t0-primary-unavailable.png) | `us-east-1` | T0 lúc 07:40:07,546966 UTC. Primary từ chối kết nối. AWS tiếp nhận lệnh bật EC2 và restore RDS ở Oregon |
| 09 | [T1 và kết quả đo](images/09-t1-recovery-pass.png) | `us-west-2` | T1 lúc 08:03:46,171178 UTC. Recovery đọc và ghi MySQL, đối chiếu SHA-256 và hiển thị RTO/RPO |
| 10 | [Sau End Lab](images/10-buoi02-lab-terminated.png) | Learner Lab | Đèn AWS đỏ, bộ đếm 00:00 và mức sử dụng hiển thị 5,8/50 USD |

Ảnh công khai đã che định danh đăng nhập trong thanh Session Manager và định danh terminal Learner Lab. Mốc thời gian và kết quả kiểm thử vẫn đọc được.

- [Log Primary tại T0](logs/buoi02/incident-t0.log) và [manifest mốc UTC](logs/buoi02/primary-state.json)
- [Log kiểm thử Recovery](logs/buoi02/recovery-terminal.log) và [JSON số đo RTO/RPO](logs/buoi02/measurements.json)
- [Lịch sử alarm](logs/buoi02/cloudwatch-alarm.log), [lần mở lại Primary](logs/buoi02/primary-reopen.log), [kết quả Primary sẵn sàng](logs/buoi02/primary-ready.log) và [kiểm tra RDS đã dừng](logs/buoi02/rds-stop-verification.log)
- [Biên bản Buổi 2](../../week04/docs/02-failover-drill.md)

## Buổi 3 ngày 28/12/2026

| STT | Ảnh | Phạm vi | Kết quả thấy trên ảnh |
|---|---|---|---|
| 11 | [Kiểm kê tài nguyên hai vùng](images/11-buoi03-resource-review.png) | `us-east-1` và `us-west-2` | UTC và Account ID trong đầu ra AWS CLI. Trạng thái EC2, RDS, snapshot và AMI, stack Oregon và số đối tượng S3 dưới `dr/` |
| 12 | [Ngân sách sau khi mở lại Lab](images/12-buoi03-lab-budget.png) | Learner Lab | Đèn AWS xanh, bộ đếm đang chạy và mức hiển thị 6/50 USD. Ảnh không có Account ID hoặc dòng giờ UTC riêng |
| 13 | [Sau End Lab Buổi 3](images/13-buoi03-lab-terminated.png) | Learner Lab | Đèn AWS đỏ, bộ đếm 00:00 và mức hiển thị 6/50 USD. Trạng thái Terminated được xác nhận trên giao diện khoảng 11:43 UTC+7 |

Ảnh Buổi 3 đã che thông tin định danh phiên hoặc terminal. Ảnh 12 và 13 lần lượt ghi lúc Lab đang mở và sau khi kết thúc phiên ngày 28/12. [Báo cáo tổng kết](../../docs/Week04_Report.md).

## Lượt quay video-final-03 ngày 30/12/2026

| STT | Ảnh | Phạm vi | Kết quả thấy trên ảnh |
|---|---|---|---|
| 14 | [Sau End Lab của lượt quay](images/14-video-final-03-after-end-lab.png) | Learner Lab | Đèn AWS đỏ, bộ đếm 00:00, thông báo kết thúc thành công và mức sử dụng hiển thị 7,6/50 USD |

Kết quả của lượt quay và link video nằm trong [báo cáo tổng kết](../../docs/Week04_Report.md).
