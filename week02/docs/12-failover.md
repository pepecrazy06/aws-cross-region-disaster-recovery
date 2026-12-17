# Diễn tập khôi phục sơ bộ Tuần 2

## Kiểm tra trước diễn tập ngày 17/12/2026

[Ảnh 64](../../evidence/week02/images/64-primary-ready.png) ghi kết quả kiểm tra từ 06:17:42 đến 06:17:50 UTC. Sau khi bật lại Lab, sinh viên nhập mật khẩu drapp qua Session Manager bằng chế độ resume. AI kiểm tra bằng Run Command. Giữ nguyên quy tắc SSH và IAM.

- Primary ở us-east-1 trả về status ok, mysql read và s3 list.
- MySQL có UUID `485d86c2-1fd9-446e-a3e5-75ba907afcf0` lúc 04:25:24.717760 UTC. S3 có tệp `dr/50e020ff-c277-4e03-92d5-8e08c1364943.bin` lúc 04:25:24.514429 UTC. Metadata khớp [kết quả ban đầu](07-ec2-flask-deployment.md).
- Oregon có dr-recovery-key. Danh sách EC2 và RDS trống. [Snapshot thủ công và AMI](08-cross-region-copies.md) đều available. Kiểm tra bổ sung qua CLI cho thấy cổng 3306 nhận kết nối từ dr-recovery-web-sg.
- Job AWS Backup RDS vẫn ở CREATED tại lần đọc này. Snapshot thủ công đã sao chép độc lập.

## Cách đo khi diễn tập

1. Ghi thêm một marker MySQL và một tệp qua Flask, kiểm tra CRR và lưu thời điểm UTC.
2. Tạm dừng riêng Flask Primary. Ghi thời điểm gián đoạn T0, xác minh HTTP không còn phục vụ.
3. Khôi phục dr-recovery-db từ snapshot thủ công và khởi chạy dr-recovery-web từ AMI ở us-west-2. Dùng subnet group riêng cho DB và LabInstanceProfile cho EC2.
4. Cấu hình lại ứng dụng bằng resume. Mô phỏng chuyển truy cập qua Session Manager đến Recovery. Kiểm tra HTTP, đối chiếu UUID và SHA-256 của nội dung tải xuống. Ghi T1 khi đủ các điều kiện.
5. Tính RTO bằng T1 trừ T0. Tính RPO riêng cho MySQL và S3 bằng T0 trừ thời điểm ghi mới nhất đã xác minh tại Recovery. Ghi rõ marker bị thiếu và số tệp mất nếu có. Bật lại Primary và kiểm tra dịch vụ.

## Kết quả diễn tập sơ bộ ngày 17/12/2026

Mô phỏng sự cố bằng cách dừng dịch vụ Flask ở Primary. Dùng Session Manager để chuyển đầu kiểm thử sang Recovery. RDS private được khôi phục từ snapshot `dr-recovery-db-20261217`. EC2 `i-0ef99c61d1a74e7cb` được khởi chạy từ AMI `ami-0049830209a8f98b8` với LabInstanceProfile.

| Mốc UTC | Kết quả và minh chứng |
|---|---|
| 06:23:51.409271 | Ghi tệp S3 mới qua Flask. Kiểm tra COMPLETED tại nguồn và REPLICA tại đích trước T0 |
| 06:23:51.488055 | Ghi marker MySQL `Week02Drill`, ID `94b28487-0cfc-4309-88bb-253cedb48e25`, sau thời điểm tạo snapshot thủ công |
| 06:24:16.135 | [T0](../../evidence/week02/images/65-drill-t0.png). Primary ngừng phản hồi HTTP, gửi lệnh khôi phục RDS và khởi chạy EC2 tại Oregon |
| Trước T1 | [RDS Available](../../evidence/week02/images/66-recovery-rds.png), [EC2 Running, 3/3 kiểm tra đạt, SSM Online](../../evidence/week02/images/67-recovery-ec2.png). Sinh viên nhập lại drapp trực tiếp qua Session Manager |
| 06:49:56.546 | [T1](../../evidence/week02/images/68-drill-t1.png). Recovery trả HTTP OK, kiểm tra MySQL/S3 qua /ready, đọc bản ghi gốc và tải xuống hai tệp .bin có SHA-256 khớp |
| 06:51:41 | [Kiểm tra Primary sau khi bật lại](../../evidence/week02/images/69-primary-restored.png). /health và /ready thành công |

| Chỉ số đo trong diễn tập | Kết quả | Cách đối chiếu |
|---|---:|---|
| Thời gian phục hồi (T1 − T0) | **25 phút 40,411 giây** | Gồm thời gian khởi tạo tài nguyên, chờ thao tác nhập lại mật khẩu, gián đoạn phiên làm việc và kiểm thử tại Recovery |
| RPO quan sát từ marker MySQL | **1 giờ 58 phút 51,417 giây** | T0 trừ thời điểm 04:25:24.717760 của UUID `485d86c2-1fd9-446e-a3e5-75ba907afcf0`. Thiếu một marker ghi sau snapshot |
| RPO quan sát từ tệp S3 | **24,726 giây** | T0 trừ thời điểm ghi object mới nhất 06:23:51.409271. Đủ cả hai tệp .bin trong mẫu, đã tải và tính SHA-256 lại từ nội dung |

SHA-256 của tệp mới `dr/41ff169a-cdd4-4ad1-ab07-984427f96321.bin` là `a4210ff3ae16e1725dba4f15078d8ca465752b764b77868b3996d36590240132`. Tệp .bin cũ đã chép thủ công, giữ nguyên mã băm của lần kiểm thử Primary. Các mốc RPO dựa trên thời điểm ghi của mẫu được kiểm tra. Phần gián đoạn công việc được tính trong thời gian từ T0 đến khi xác minh T1.

## Chi phí và tài nguyên sau diễn tập

Learner Lab hiển thị 0,10 USD trên 50 USD sau diễn tập. Sau mốc này, sinh viên xác nhận đã dừng các tài nguyên đang chạy phục vụ bài thực hành và chọn End Lab. Các bản sao cần thiết được giữ lại. Ảnh hiện có ghi ngân sách trước khi kết thúc phiên. [Ảnh ngân sách sau diễn tập](../../evidence/week02/images/71-lab-budget-after-drill.png).

AI hỗ trợ gửi lệnh diễn tập, kiểm tra HTTP/MySQL/S3, chụp minh chứng và tính chênh lệch thời gian. Sinh viên xác nhận thao tác và tự nhập mật khẩu trên Console.
