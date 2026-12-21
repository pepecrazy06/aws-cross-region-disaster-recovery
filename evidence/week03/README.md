# Minh chứng Tuần 03

Ngày 21/12/2026 (UTC+7). Mốc CLI trong ảnh hiển thị theo UTC ngày 20/12/2026. Bản công khai che ID phiên đăng nhập, thông tin tài khoản cá nhân và IP công cộng không cần thiết. Bản gốc lưu riêng.

| ID | Minh chứng | Region |
|---|---|---|
| 01 | [Learner Lab và ngân sách](images/01-lab-budget.png) | Learner Lab |
| 02 | [Chi phí tháng tại Console Home](images/02-console-cost.png) | us-east-1 |
| 03 | [EC2 Primary Running](images/03-ec2-primary-running.png) | us-east-1 |
| 04 | [Danh mục Primary qua CLI](images/04-inventory-east.png) | us-east-1 |
| 05 | [Danh mục Recovery qua CLI](images/05-inventory-west.png) | us-west-2 |
| 06 | [Recovery points, S3, CRR và HTTP Primary](images/06-backup-s3-health.png) | us-east-1, us-west-2 |
| 07 | [DB Security Group và S3 Block Public Access](images/07-security-review.png) | us-east-1, us-west-2 |
| 08 | [Metric CloudWatch mặc định của EC2 và RDS Primary](images/08-cloudwatch-readonly.png) | us-east-1 |
| 09 | [Danh sách alarm và log group, kiểm tra trạng thái Flask](images/09-cloudwatch-baseline.png) | us-east-1, us-west-2 |
| 10 | [Rà soát EC2, RDS, EBS, NAT, Elastic IP và bản sao trước khi kết thúc Lab](images/10-final-resource-check.png) | us-east-1, us-west-2 |
| 11 | [Ngân sách Learner Lab kiểm tra lại](images/11-lab-budget-recheck.png) | Learner Lab |
| 12 | [Gửi yêu cầu dừng tạm RDS Primary](images/12-rds-primary-stopping.png) | us-east-1 |
| 13 | [Gửi yêu cầu dừng tạm RDS Recovery](images/13-rds-recovery-stopping.png) | us-west-2 |
| 14 | [EC2 Primary đã Stopped](images/14-ec2-primary-stopped.png) | us-east-1 |
| 15 | [EC2 Recovery đã Stopped](images/15-ec2-recovery-stopped.png) | us-west-2 |

Các ảnh 04–10 hiển thị Account ID và timestamp UTC trong đầu ra CLI. Ảnh 01–03 và 11–15 phản ánh trạng thái giao diện, không hiển thị giờ chụp. Ảnh 11 che nội dung terminal không dùng làm minh chứng. Xem [biên bản buổi 1](../../week03/docs/01-initial-review.md).
