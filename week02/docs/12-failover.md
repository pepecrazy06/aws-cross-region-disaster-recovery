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

Chưa có kết quả đo tại mốc này. Giờ chạy Run Command trong ảnh 64 chỉ phản ánh bước kiểm tra trước diễn tập.
