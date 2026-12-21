# 04 — Kiểm thử RPO MySQL với snapshot mới

Mục tiêu theo nhận xét GVHD: cải thiện RPO quan sát của MySQL tại Tuần 2 (1 giờ 58 phút 51,417 giây) về ≤ 30 phút. Ghi marker gần nhau, tạo/copy snapshot mới, chọn bản sao đã Available tại T0 và đối chiếu bản ghi thực tế sau restore. Mọi mốc giờ bên dưới theo UTC ngày 21/12/2026.

## 1. Snapshot và chuỗi marker thực tế

Khi bắt đầu, Primary vượt qua kiểm thử tích hợp và SHA-256. [Script check_dr.py](../scripts/check_dr.py) ghi một marker mới khi được gọi với `--marker`, xác minh UUID và timestamp qua `/inventory`.

| Mốc UTC | Quan sát |
|---|---|
| 12:14:26.245745 | Marker 1 `9e9def41-31cf-4292-8a96-9f2e57328afb`, ghi và đọc lại thành công ([ảnh 34](../../evidence/week03/images/34-rpo-marker-1.png)) |
| 12:14:35 | Gửi yêu cầu tạo manual snapshot A `dr-primary-week03-20261221-a`, mã hóa, trạng thái creating ([ảnh 35](../../evidence/week03/images/35-rpo-snapshot-a-created.png)) |
| 12:17:17 | Snapshot A nguồn Available, Progress 100 ([ảnh 37](../../evidence/week03/images/37-rpo-snapshot-a-available.png)) |
| 12:17:28 | Yêu cầu copy sang `dr-recovery-week03-20261221-a`, us-west-2, mã hóa. Trạng thái creating, SourceRegion us-east-1 ([ảnh 38](../../evidence/week03/images/38-rpo-copy-a-start.png)) |
| 12:19:30.544449 | Marker 2 `f93ac516-e548-4a73-b85d-a1b51f36a693`, ghi và đọc lại thành công. Bản sao A tại Oregon đã Available, Progress 100 ([ảnh 41](../../evidence/week03/images/41-rpo-marker2-copy-a-available.png)) |
| 12:24:35.317391 | Marker 3 `6d0df367-42af-4e53-9eae-4453877716bc`, ghi và đọc lại thành công ([ảnh 43](../../evidence/week03/images/43-rpo-marker3.png)) |
| 12:24:45 | Gửi yêu cầu tạo manual snapshot B `dr-primary-week03-20261221-b`, mã hóa, creating ([ảnh 44](../../evidence/week03/images/44-rpo-snapshot-b-created.png)) |
| 12:27:40 | Snapshot B nguồn Available, Progress 100 ([ảnh 45](../../evidence/week03/images/45-rpo-snapshot-b-available.png)) |
| 12:27:50 | Yêu cầu copy sang `dr-recovery-week03-20261221-b`, us-west-2, mã hóa, creating ([ảnh 46](../../evidence/week03/images/46-rpo-copy-b-start.png)) |
| 12:29:43.085623 | Marker 4 `1fb4d1c7-9a50-43fe-b529-b300bb55064c`, ghi và đọc lại thành công. Bản sao B tại Oregon Available, Progress 100 ([ảnh 47](../../evidence/week03/images/47-rpo-marker4-copy-b-available.png)) |

Khoảng thời gian giữa hai yêu cầu tạo snapshot A và B là 10 phút 10 giây. Bốn marker có ba khoảng cách liên tiếp khoảng 5 phút 4 giây, 5 phút 5 giây và 5 phút 8 giây, theo timestamp ghi dữ liệu thực tế.

Learner Lab ở trạng thái Ready, ngân sách hiển thị 3,9/50 USD trước triển khai Recovery, còn 3 giờ 18 phút của phiên ([ảnh 36](../../evidence/week03/images/36-budget-before-recovery.png)).

## 2. Chốt thời điểm sự cố và chọn điểm phục hồi

Trước khi dừng Flask, AWS xác nhận cả snapshot A và B tại Oregon Available. Snapshot B là bản sao mới nhất ở thời điểm này. Mốc tạo bản sao B theo AWS là 12:29:15.820 UTC. [Ảnh 50](../../evidence/week03/images/50-rpo-t0-and-flask-down.png).

Đặt bộ hẹn giờ tự bật lại Flask sau 150 giây, rồi dừng `dr.service` trên Primary. Ghi **T0 = 12:30:29.360006505 UTC**, service inactive, `/health` bị từ chối kết nối và probe ghi `ready=0`. Thực thi change set dùng snapshot B lúc 12:30:36 UTC ([ảnh 51](../../evidence/week03/images/51-cloudformation-executed.png)).

Khởi động lại riêng Flask Primary sau khi CloudWatch ALARM. Probe xác nhận `ready=1` lúc 12:32:16.279036 UTC và script đọc lại 6 record, 2 tệp S3 có hash khớp lúc 12:32:26.112675 UTC. Bài thử Tuần 3 tập trung vào RPO MySQL, tín hiệu giám sát và chuyển đầu truy cập qua SSM. Phần RTO đầu cuối tiếp tục theo kế hoạch Tuần 4.

RDS Recovery từ snapshot B đã Available, stack CREATE_COMPLETE lúc 12:36:51 UTC ([ảnh 60](../../evidence/week03/images/60-cloudformation-create-complete.png)). Sinh viên nhập lại mật khẩu trực tiếp qua Session Manager. Kiểm tra lúc 12:38:44.015116 UTC xác nhận ứng dụng Oregon hoạt động, đọc được 5 record gồm 3 marker mới, tải lại 2 tệp S3 và cả 2 SHA-256 khớp metadata. [Ảnh 61](../../evidence/week03/images/61-recovery-integration-and-markers.png).

## 3. Kết quả RPO MySQL

Để đối chiếu chính xác UUID, dùng SSM Run Command đọc `/inventory` trên Primary vào lúc 12:40:06 UTC và tải kết quả JSON về EC2 Recovery. Primary trả 6 record. [Ảnh 62](../../evidence/week03/images/62-primary-inventory-read-via-ssm.png). [Script measure_rpo.py](../scripts/measure_rpo.py) lấy inventory Recovery và so sánh ID với inventory Primary, chỉ tính các marker đã ghi tại hoặc trước T0. Lần đối chiếu UUID nhập thủ công ban đầu có lỗi gõ, đã thay bằng đọc JSON trực tiếp.

| Marker | Thời điểm UTC | Kiểm tra tại Recovery |
|---|---|---|
| 1 | 12:14:26.245745 | PRESENT, có trong snapshot B |
| 2 | 12:19:30.544449 | PRESENT, có trong snapshot B |
| 3 | 12:24:35.317391 | PRESENT, bản ghi khôi phục mới nhất |
| 4 | 12:29:43.085623 | ABSENT, được ghi sau snapshot B |

RPO quan sát = T0 − timestamp marker khôi phục mới nhất = 12:30:29.360006 − 12:24:35.317391 = **354,042615 giây (5 phút 54,043 giây)**. Đạt mục tiêu ≤ 30 phút của GVHD. Script tính với độ phân giải microsecond. [Ảnh 63](../../evidence/week03/images/63-rpo-mysql-pass.png) · [Đối chiếu UUID chính xác](../../evidence/week03/images/64-primary-marker-uuid-review.png).

| Lần kiểm thử | RPO MySQL quan sát | Mục tiêu ≤ 30 phút |
|---|---:|---|
| Tuần 2, 17/12/2026 | 1 giờ 58 phút 51,417 giây | Chưa đạt |
| Tuần 3, 21/12/2026 | 5 phút 54,043 giây | Đạt |

RPO giảm khoảng **95,04%**, tính từ (7.131,417 − 354,042615) / 7.131,417 × 100%. Kết quả phản ánh lần thử tại T0 với hai snapshot mới và marker khoảng 5 phút/lần. RPO trong vận hành phụ thuộc vào nhịp tạo snapshot và thời gian sao chép liên vùng. Bài thử RTO đầu cuối được dành cho Tuần 4.
