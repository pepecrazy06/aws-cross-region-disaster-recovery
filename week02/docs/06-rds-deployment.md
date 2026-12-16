# 06 — MySQL Primary tại us-east-1

Ngày 16/12/2026, Console hiển thị [0 DB trước khi tạo](../../evidence/week02/images/24-rds-before.png). Sau khi sinh viên nhập mật khẩu và xác nhận, AI gửi yêu cầu tạo một DB instance trong Chrome. [Ảnh 31](../../evidence/week02/images/31-rds-primary-creating.png) ghi nhận Creating.

## Kết quả trên AWS

| Hạng mục | Giá trị đã quan sát |
|---|---|
| [Instance](../../evidence/week02/images/34-rds-configuration.png) | dr-primary-db, MySQL Community 8.4.13, drdb, Single-AZ us-east-1b, db.t3.micro |
| Storage | 20 GiB gp3, mã hóa aws/rds, autoscaling tắt |
| Monitoring | Database Insights Standard, Enhanced Monitoring tắt |
| [Mạng](../../evidence/week02/images/36-rds-network-active.png) | dr-primary-vpc, dr-primary-db-subnet-group, dr-primary-db-sg Active, TCP 3306, Publicly accessible No |
| [Tags](../../evidence/week02/images/33-rds-tags.png) | Project=DisasterRecovery, Owner=ThaiNhutHuy, Environment=Lab, Role=Primary, Name=dr-primary-db |

[Logs & events](../../evidence/week02/images/35-rds-available-full.png) ghi nhận DB instance created lúc 23:12, bắt đầu backup lúc 23:13 và hoàn tất lúc 23:16 (UTC+7). Summary hiển thị Available. Đây là backup tự động của RDS, chưa xác nhận manual snapshot, bản sao Oregon hoặc recovery point của AWS Backup. Các mốc này không dùng để tính RTO/RPO.

## Chuyển sang EC2

[Dashboard](../../evidence/week02/images/37-ec2-dashboard-before.png) cho thấy 0 instance và 0 volume trước triển khai. Có khóa vockey. Web SG cho phép HTTP 80 từ mọi IPv4, SSH 22 từ một /32 và outbound toàn bộ IPv4. IP hiện tại khác nguồn SSH lúc rà soát. Chưa xác minh kết nối SQL bằng ứng dụng. Chỉ đưa mật khẩu vào môi trường chạy riêng.
