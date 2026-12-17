# AWS Backup theo yêu cầu ngày 17/12/2026

Console báo Timeout khi xem kế hoạch, danh sách vault cả hai vùng và khi thử tạo vault nguồn. Kiểm tra lại bằng AWS CLI qua Systems Manager Run Command trên dr-primary-web, dùng LabRole. Lúc 06:04:42 UTC, danh sách vault cả hai vùng và kế hoạch nguồn trả về rỗng. Không có căn cứ kết luận IAM chặn AWS Backup.

AI hỗ trợ thực hiện một lượt theo xác nhận của sinh viên. Tạo vault dr-primary-week02-20261217 với thẻ Project, Owner, Environment, Role và Name. Gửi hai job theo yêu cầu lúc 06:05:56–06:05:59 UTC. Giữ một ngày cho bản nguồn và bản sao. Không tạo lịch định kỳ, không thay đổi IAM hoặc SSH.

| Dịch vụ | Backup Job ID | Kết quả quan sát lúc 06:10:58 UTC |
|---|---|---|
| EC2 | `c438fcd7-c7ff-4092-973a-740af094c594` | COMPLETED cả hai vùng |
| RDS | `2360301e-0a5d-4697-84d2-c1072093c8ee` | CREATED, chưa có recovery point tại lần kiểm tra này |

[Ảnh 63](../../evidence/week02/images/63-ec2-job-copy.png) ghi nhận EC2 ở us-east-1 hoàn tất lúc 06:08:02 UTC với `ami-04878d9ca27357772`. Bản sao ở us-west-2 hoàn tất lúc 06:10:31 UTC với `ami-0f0a0d305368a8912`. Vault đích là dr-recovery-week02-20261217. Các AMI này do AWS Backup quản lý, tách biệt với [bản sao thủ công](08-cross-region-copies.md).

Run Command theo dõi từng job định kỳ 20 giây, tối đa 45 lần mỗi job và yêu cầu copy khi trạng thái nguồn COMPLETED. Phải đối chiếu kết quả thực tế trước khi kết luận. [Ảnh 57–63](../../evidence/week02/README.md) ghi nhận các lỗi và quá trình xác minh.
