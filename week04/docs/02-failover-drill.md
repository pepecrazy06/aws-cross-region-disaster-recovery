# Tuần 4 — Buổi 2, ngày 27/12/2026

Mã diễn tập `w04-20261227-073350`. Phạm vi là mô phỏng gián đoạn Flask tại Primary rồi phục vụ ở Oregon. EC2 Recovery được bật từ máy đã triển khai bằng AMI sao chép `ami-0049830209a8f98b8`. RDS Recovery được khôi phục mới từ bản sao snapshot của chính buổi diễn tập trong mạng Recovery đã có.

| Mốc UTC | Kết quả ghi nhận |
|---|---|
| 07:34:00,431843 | AWS tiếp nhận yêu cầu tạo snapshot `dr-primary-w04-20261227-073350`. Marker thứ nhất đã ghi trước yêu cầu |
| 07:36:42,931948 | Quan sát snapshot nguồn Available. Ghi marker thứ hai sau khi nguồn Available |
| 07:36:43,520801 | Bắt đầu sao chép snapshot mã hóa từ Virginia sang Oregon |
| 07:38:01,494797 | Xác nhận snapshot `dr-recovery-w04-20261227-073350` Available tại Oregon. Tệp thử S3 đã được đối chiếu SHA-256 ở Oregon trước T0 |
| 07:40:07,546966 | **T0**, bắt đầu dừng Flask Primary |
| 07:40:07,866483 | Xác nhận Primary từ chối kết nối. Gửi mẫu CloudWatch `AppReady=0` |
| 07:40:08,569842 | AWS nhận yêu cầu bật EC2 Recovery `i-0a60d13f56adec5cd` |
| 07:40:10,539294 | AWS nhận yêu cầu restore RDS private `dr-recovery-week04-073350` |
| 07:41:13,780 | CloudWatch Alarm chuyển từ OK sang ALARM |
| 08:03:46,171178 | **T1**, Flask Recovery tại Oregon thông qua kiểm tra HTTP, đọc/ghi MySQL và đối chiếu tệp S3 |

- [Ảnh T0](../../evidence/week04/images/08-t0-primary-unavailable.png)
- [Ảnh T1 và kết quả RTO/RPO](../../evidence/week04/images/09-t1-recovery-pass.png)
- [Log T0](../../evidence/week04/logs/buoi02/incident-t0.log) và [manifest mốc UTC](../../evidence/week04/logs/buoi02/primary-state.json)
- [Log terminal Recovery](../../evidence/week04/logs/buoi02/recovery-terminal.log) và [JSON kết quả đo](../../evidence/week04/logs/buoi02/measurements.json)

| Marker MySQL tại Primary | UTC | ID | Kết quả kiểm tra tại Recovery |
|---|---|---|---|
| Trước yêu cầu snapshot | 07:33:59,766154 | `035f9110-0f7a-4bef-b0ed-bf2212909c17` | Có. Dùng để tính RPO MySQL |
| Sau khi snapshot nguồn Available | 07:36:42,933959 | `aaae15f7-4c10-47bc-a244-7d3ea833a79c` | Thiếu. Marker được ghi sau thời điểm snapshot |

S3 đã xác nhận ghi tệp `dr/5ef02098-ff58-416e-8475-0fd0e210114c.bin` lúc `07:33:59,763028 UTC`. Lúc `07:38:01,879224 UTC` quan sát replica tại Oregon có dữ liệu trùng SHA-256 và trạng thái sao chép ở nguồn là `COMPLETED`. Khoảng từ lúc xác nhận ghi đến lúc kiểm tra replica là 242,116196 giây, một cận trên độ trễ sao chép của tệp thử.

Recovery đọc được 7 bản ghi trước khi ghi thử, so với 8 bản ghi ở Primary trước T0. Marker ghi thử tại Recovery `e817a8a0-5107-49b1-bfcb-bf55af0a6cea` đã được đọc lại và được loại khỏi phép tính RPO. Mã SHA-256 của tệp S3 được xác nhận lại tại T1.

| Chỉ số | Cách tính | Kết quả | Mục tiêu |
|---|---|---:|---|
| RTO | T1 trừ T0 | 1.418,624212 giây (23 phút 38,624 giây) | Đạt ≤ 60 phút |
| RPO MySQL | T0 trừ UTC của marker MySQL mới nhất có trong bản khôi phục | 367,780812 giây (6 phút 7,781 giây) | Đạt ≤ 30 phút |
| RPO S3 (tệp thử) | T0 trừ thời điểm S3 nguồn xác nhận ghi tệp còn nguyên vẹn ở Recovery | 367,783938 giây (6 phút 7,784 giây) | Đạt ≤ 30 phút trong phép thử |

RTO bao gồm thao tác thủ công và thời gian chờ xác thực ứng dụng tại Oregon. T1 xác nhận ứng dụng Recovery qua Session Manager. Kịch bản mô phỏng gián đoạn Flask và chuyển phục vụ sang Oregon qua thao tác thủ công.

## Kiểm tra khi mở lại Lab

- Nhật ký `systemd` của Primary ghi Flask dừng lúc `07:40:07 UTC` và bộ hẹn giờ dự phòng ngừng lúc `08:19:14 UTC`. Trong khoảng từ T0 đến sau T1, nhật ký không ghi sự kiện Flask Primary khởi động lại.
- Sau khi mở lại Lab, đã cấp lại cấu hình runtime ở Primary. Lúc `10:24:36 UTC`, dịch vụ `dr.service` ở trạng thái `active`, `/health` báo `ok` tại `us-east-1`, `/ready` xác nhận đọc MySQL và liệt kê S3. Đây là kiểm tra đưa Primary trở lại phục vụ sau phiên diễn tập.
- CloudWatch ghi `OK → ALARM` lúc `07:41:13,780 UTC` và `ALARM → INSUFFICIENT_DATA` lúc `07:47:13,781 UTC`. AWS chấp nhận mẫu `AppReady=1` ở phiên mở lại. Kiểm tra lịch sử lúc `10:30:07 UTC` ghi nhận hai chuyển trạng thái nêu trên.
- Lúc `10:29:26 UTC`, đã xác minh cả bốn RDS dừng, gồm `dr-primary-db`, `dr-recovery-db`, `dr-recovery-week03-db` và `dr-recovery-week04-073350`. Hai EC2 ở Oregon đã dừng. Lần làm mới Console sau khi gửi lệnh dừng Primary xác nhận EC2 thứ ba ở trạng thái `Stopped`.
- Đã End Lab. Learner Lab báo `Terminated`, đồng hồ `00:00` và mức sử dụng `5,8/50 USD` tại thời điểm kiểm tra cuối phiên. Giữ AMI, snapshot và dữ liệu S3 để đối chiếu ở Buổi 3.

- [Log mở lại Primary](../../evidence/week04/logs/buoi02/primary-reopen.log), [kiểm tra ứng dụng Primary](../../evidence/week04/logs/buoi02/primary-ready.log), [lịch sử alarm](../../evidence/week04/logs/buoi02/cloudwatch-alarm.log) và [log kiểm tra dừng RDS](../../evidence/week04/logs/buoi02/rds-stop-verification.log)
- [Ảnh minh chứng sau End Lab](../../evidence/week04/images/10-buoi02-lab-terminated.png)

AI hỗ trợ thực hiện các thao tác diễn tập được sinh viên cho phép, đối chiếu mốc đo, lưu minh chứng và soạn biên bản.
