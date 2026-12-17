# Sao chép AMI và snapshot RDS ngày 17/12/2026

Sau [kiểm thử Primary](07-ec2-flask-deployment.md), tạo AMI từ dr-primary-web bằng chế độ No reboot và snapshot thủ công từ dr-primary-db. Dùng AWS CLI trên EC2 với LabRole theo xác nhận của sinh viên. Chờ cả hai nguồn Available rồi sao chép sang Oregon. AI hỗ trợ chạy lệnh và kiểm tra Console.

| Tài nguyên | N. Virginia (us-east-1) | Oregon (us-west-2) |
|---|---|---|
| AMI | [ami-0a3d2435af8af5f92](../../evidence/week02/images/46-ami-primary-ready.png) | [ami-0049830209a8f98b8](../../evidence/week02/images/47-ami-recovery.png) |
| MySQL 8.4.13 | [dr-primary-db-20261217](../../evidence/week02/images/45-rds-primary-snapshot.png) | [dr-recovery-db-20261217](../../evidence/week02/images/48-rds-recovery-snapshot.png) |

Cả bốn tài nguyên đều Available. AMI đích ghi đúng Source AMI ID và vùng nguồn. Hai đĩa gốc gp3 8 GiB được mã hóa. Snapshot đích ghi nguồn us-east-1, dung lượng DB 20 GiB, kích thước snapshot đầy đủ 632,5 MB và có khóa KMS.

Console ghi giờ tạo AMI nguồn 04:30:31 UTC, bản sao 04:34:43 UTC. RDS hiển thị giờ tạo gốc 11:30 và bản sao 11:36 theo UTC+7. Đây là giờ tạo tài nguyên. Chưa đo thời gian khôi phục hay mức mất dữ liệu.

## Điều kiện kiểm thử khôi phục

AMI được tạo khi máy đang chạy. Cần kiểm tra dịch vụ sau khi khởi động từ AMI. Cấu hình tạm trong `/run` phải được nhập lại với endpoint và bucket Recovery. Đối chiếu UUID trong MySQL và SHA-256 của tệp S3 theo bài kiểm thử Primary. Tệp S3 cần sao chép riêng. Hai bản sao trên chưa chứng minh AWS Backup hoặc S3 CRR hoạt động.
