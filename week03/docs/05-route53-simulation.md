# 05 — Mô phỏng health check và chuyển hướng truy cập

Flask lắng nghe trên loopback `127.0.0.1:8000` trong từng EC2; máy kiểm thử truy cập ứng dụng thông qua Systems Manager Session Manager. Để đáp ứng phương án mô phỏng của đề tài, dùng `AppReady` và alarm CloudWatch làm tín hiệu trạng thái, chuyển đầu kiểm thử qua hai phiên SSM riêng. Không tạo hosted zone hay bản ghi DNS trong bài thử này.

| Mốc UTC ngày 21/12/2026 | Kết quả |
|---|---|
| 12:30:29.360006 | Primary ngừng phục vụ do tạm dừng Flask, signal readiness = 0 ([ảnh 50](../../evidence/week03/images/50-rpo-t0-and-flask-down.png)) |
| 12:31:22.374 | CloudWatch chuyển OK → ALARM ([ảnh 58](../../evidence/week03/images/58-cloudwatch-controlled-ok-alarm-ok.png)) |
| 12:32:16.279 | Chủ động bật lại Primary để giới hạn gián đoạn bài thử, probe ready = 1 ([ảnh 53](../../evidence/week03/images/53-primary-start-probe-restored.png)) |
| 12:36:51 | Stack Recovery ở Oregon CREATE_COMPLETE, RDS Available ([ảnh 60](../../evidence/week03/images/60-cloudformation-create-complete.png)) |
| 12:38:44.015116 | Chuyển đầu kiểm thử sang EC2 Recovery qua SSM. HTTP, MySQL, S3 đều thành công; dữ liệu marker được đối chiếu với snapshot B ([ảnh 61](../../evidence/week03/images/61-recovery-integration-and-markers.png)) |
| 12:41:39.457251 | Chuyển đầu kiểm thử trở về Primary qua SSM: HTTP health/ready thành công, MySQL 6 record, 2 tệp hash đúng, alarm OK ([ảnh 66](../../evidence/week03/images/66-simulated-return-primary.png)) |

Kết quả mô phỏng chuyển hướng kiểm thử qua Session Manager thành công. Thử nghiệm xác minh tín hiệu giám sát, khả năng phục vụ độc lập của Oregon và khả năng quay về Primary. Việc chuyển DNS tự động cần endpoint nội bộ có thể truy cập từ VPC và cấu hình Route 53 phù hợp. [AWS Route 53 private hosted zone failover](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html).
