# AWS Backup theo yêu cầu ngày 17/12/2026

Console báo Timeout khi xem kế hoạch, danh sách vault cả hai vùng và khi thử tạo vault nguồn. Kiểm tra lại bằng AWS CLI qua Systems Manager Run Command trên dr-primary-web, dùng LabRole. Lúc 06:04:42 UTC, danh sách vault cả hai vùng và kế hoạch nguồn trả về rỗng. Không có căn cứ kết luận IAM chặn AWS Backup.

AI hỗ trợ thực hiện một lượt theo xác nhận của sinh viên. Tạo vault dr-primary-week02-20261217 với thẻ Project, Owner, Environment, Role và Name. Gửi hai job theo yêu cầu lúc 06:05:56–06:05:59 UTC. Giữ một ngày cho bản nguồn và bản sao. Không tạo lịch định kỳ, không thay đổi IAM hoặc SSH.

| Dịch vụ | Backup Job ID | Kết quả quan sát lúc 06:10:58 UTC |
|---|---|---|
| EC2 | `c438fcd7-c7ff-4092-973a-740af094c594` | COMPLETED cả hai vùng |
| RDS | `2360301e-0a5d-4697-84d2-c1072093c8ee` | CREATED, chưa có recovery point tại lần kiểm tra này |

[Ảnh 63](../../evidence/week02/images/63-ec2-job-copy.png) ghi nhận EC2 ở us-east-1 hoàn tất lúc 06:08:02 UTC với `ami-04878d9ca27357772`. Bản sao ở us-west-2 hoàn tất lúc 06:10:31 UTC với `ami-0f0a0d305368a8912`. Vault đích là dr-recovery-week02-20261217. Các AMI này do AWS Backup quản lý, tách biệt với [bản sao thủ công](08-cross-region-copies.md).

Run Command theo dõi từng job định kỳ 20 giây, tối đa 45 lần mỗi job. RDS hoàn tất sau khi lệnh theo dõi đã kết thúc. Xem cập nhật bên dưới. [Ảnh 57–63](../../evidence/week02/README.md) ghi nhận các lỗi và quá trình xác minh.

## Cập nhật lúc 06:52 UTC

Backup RDS Primary chuyển COMPLETED lúc 06:35:12.517 UTC. Recovery point là `arn:aws:rds:us-east-1:156751526436:snapshot:awsbackup:job-2360301e-0a5d-4697-84d2-c1072093c8ee`. Đã yêu cầu copy sang vault Oregon lúc 06:52:04 UTC, thời hạn lưu một ngày. [Ảnh 70](../../evidence/week02/images/70-rds-backup-copy-created.png) ghi Copy Job ID `769c1105-11f7-47c0-bfb3-f97439c0742d` ở trạng thái CREATED.

## Kết quả bản sao RDS

Copy job chuyển COMPLETED lúc 06:54:29.124 UTC. Kiểm tra vault `dr-recovery-week02-20261217` trực tiếp tại us-west-2 bằng list-recovery-points-by-backup-vault trả về recovery point RDS ở trạng thái COMPLETED. [Ảnh 72](../../evidence/week02/images/72-rds-backup-copy-completed.png) hiển thị ARN của recovery point đích và giờ kiểm tra. Diễn tập dùng bản snapshot thủ công đã có ở Oregon.
