# Tuần 4 — Buổi 1, ngày 26/12/2026

## Ghi nhận đầu phiên

| Hạng mục | Quan sát |
|---|---|
| Learner Lab | AWS Status: Ready |
| Ngân sách hiển thị đầu phiên | 5,4 USD đã sử dụng trong tổng 50 USD cấp cho Lab |
| Account AWS | `156751526436`, xác minh từ EC2 Primary qua SSM lúc 14:15:01 UTC |
| Worklog | 0,6 giờ theo xác nhận của sinh viên. Xem [worklog](../../docs/Week04_Worklog.md) |

## Kiểm kê đã thực hiện

| Hạng mục | Kết quả ngày 26/12/2026 |
|---|---|
| EC2 Primary | `dr-primary-web` Running, 3/3 kiểm tra trạng thái đạt. Session Manager báo Online |
| RDS Primary | `dr-primary-db` ban đầu Stopped temporarily. Đã gửi yêu cầu Start để kiểm thử. AWS báo `backing-up` lúc 14:15:01 UTC. `PubliclyAccessible=False` |
| EC2 Recovery | `dr-recovery-web` và `dr-recovery-week03-web` đều Stopped |
| RDS Recovery | `dr-recovery-db` và `dr-recovery-week03-db` đều Stopped temporarily |
| AMI Recovery | `ami-0049830209a8f98b8` Available tại Oregon |
| Snapshot thủ công | Mỗi vùng có 3 snapshot Available, gồm bản Tuần 2 và các bản A, B Tuần 3. [Ảnh snapshot Oregon](../../evidence/week04/images/01-oregon-snapshots.png) |
| CloudFormation | `dr-recovery-week03` tại Oregon vẫn `CREATE_COMPLETE` |
| S3 | Versioning Enabled trên cả hai bucket. Quy tắc `dr-primary-to-oregon` Enabled. Ba tệp dưới `dr/` trùng tên và kích thước ở cả hai vùng tại 14:14:11 UTC |
| CloudWatch | Alarm `dr-primary-flask-ready` ở `INSUFFICIENT_DATA` lúc 14:13:19 UTC. Mẫu `AppReady=1` lúc 14:17:40 UTC được API chấp nhận với HTTP 200. Trạng thái alarm về `OK` lúc 14:18:22,377 UTC. [Ảnh trạng thái](../../evidence/week04/images/04-cloudwatch-ok-rds-stopping.png) |
| Flask | Lúc 14:13:04 UTC, runtime tạm bị thiếu và `/ready` không kết nối được. Sinh viên nhập trực tiếp mật khẩu `drapp` qua SSM, chế độ `resume` báo `Service started.`. Lúc 14:17:14 UTC, `/health` trả `ok`, `/ready` xác nhận MySQL đọc được và S3 liệt kê được. Inventory trả 6 bản ghi MySQL và 2 tệp S3 có metadata ứng dụng. [Ảnh kết quả kiểm thử](../../evidence/week04/images/03-primary-smoke-test.png) |
| Tính toàn vẹn S3 | Hai tệp mẫu có SHA-256 khớp với metadata ứng dụng và khớp nhau giữa hai vùng tại 14:17:40 UTC. Kết quả xác minh dữ liệu đã có, chưa dùng để tính RPO Tuần 4 |

[Ảnh RDS Primary trước khi bật](../../evidence/week04/images/02-primary-rds-before-start.png). Xem toàn bộ [7 ảnh minh chứng Buổi 1](../../evidence/week04/README.md).

## Trạng thái khi khép lại Buổi 1

- AWS nhận lệnh dừng tạm RDS Primary lúc 14:18:45 UTC. Đã xác nhận `Stopped temporarily` trên [Console](../../evidence/week04/images/06-primary-rds-stopped.png) ở lần kiểm tra cuối buổi.
- AWS nhận lệnh Stop EC2 Primary lúc 14:19:26 UTC. Đã xác nhận `Stopped` trên [Console](../../evidence/week04/images/05-primary-ec2-stopped.png).
- Các tài nguyên Oregon giữ nguyên trạng thái đã kiểm kê. AMI, snapshot, S3 và stack được giữ cho ngày diễn tập.
- Đã thực hiện End Lab theo yêu cầu của sinh viên. Giao diện báo `Ended AWS Lab Successfully`, trạng thái `Terminated` và bộ đếm `00:00`. Ngân sách hiển thị 5,4/50 USD khi chụp lúc khoảng 21:29 giờ Việt Nam ngày 26/12/2026. [Ảnh sau End Lab](../../evidence/week04/images/07-learner-lab-terminated.png).

Lần dừng này là thao tác cuối buổi. Phép đo RTO/RPO sẽ dùng cặp T0/T1 trong buổi diễn tập riêng.

## Mốc cần lưu minh chứng trong buổi diễn tập

- Chụp trạng thái Primary trước khi mô phỏng gián đoạn. Lưu ảnh và log có mốc UTC tại T0.
- Xác nhận snapshot mới đã Available tại Oregon trước T0. Đối chiếu thời điểm ghi marker trong MySQL với thời điểm snapshot.
- Chụp kết quả và ghi T1 khi Recovery vượt qua kiểm thử Flask, MySQL và S3. Tính RTO bằng T1 trừ T0 và tính RPO MySQL bằng T0 trừ thời điểm marker mới nhất được khôi phục.
- Lưu thêm ảnh Learner Lab sau khi bấm End Lab ở buổi cuối của dự án.

Buổi 1 chỉ kiểm kê và kiểm tra khả năng sẵn sàng. Lưu các mốc T0/T1, tạo và sao chép snapshot mới, phục hồi và đo RTO/RPO vào ngày diễn tập riêng.
