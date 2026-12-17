# Minh chứng tuần 02

Hồ sơ thực hành ngày 16–17/12/2026 gồm 72 ảnh. Ảnh 01–23 do sinh viên cung cấp. Từ ảnh 24, AI hỗ trợ thao tác và chụp Chrome trong Learner Lab. Bản công khai che dòng đăng nhập, thông tin phiên và IP quản trị ở các ảnh liên quan. Bản gốc lưu riêng. Xem [báo cáo Tuần 2](../../docs/Week02_Report.md).

## Ảnh xem trực tiếp

| ID | Nội dung | Region |
|---|---|---|
| 01 | [Chi phí tại Console Home](images/01-aws-console-start.png) | us-east-1 |
| 02 | [Resource map VPC Primary](images/02-primary-vpc-resource-map.png) | us-east-1 |
| 03 | [Danh sách VPC trước triển khai](images/03-recovery-vpc-before-setup.png) | us-west-2 |
| 04 | [Default VPC tại Oregon](images/04-recovery-default-vpc.png) | us-west-2 |
| 05 | [VPC Recovery mới ở trạng thái Available](images/05-recovery-vpc-created.png) | us-west-2 |
| 06 | [Create VPC workflow thành công](images/06-recovery-vpc-workflow-success.png) | Không hiển thị |
| 07 | [Resource map VPC Recovery](images/07-recovery-vpc-resource-map.png) | us-west-2 |
| 08 | [Tags VPC Recovery](images/08-recovery-vpc-tags.png) | us-west-2 |
| 09 | [Web SG Recovery, nguồn SSH đã che](images/09-recovery-web-sg-inbound.png) | us-west-2 |
| 10 | [DB SG Recovery, TCP 3306](images/10-recovery-db-sg-inbound.png) | us-west-2 |
| 11 | [Tạo DB subnet group Recovery, chưa có tags](images/11-recovery-db-subnet-group.png) | us-west-2 |
| 12 | [Bốn tags của DB subnet group Recovery](images/12-recovery-db-subnet-group-tags.png) | us-west-2 |
| 13 | [Resource Explorer từ chối Search](images/13-resource-explorer-access-denied.png) | Global |
| 14 | [Tags public subnet 1](images/14-recovery-subnet-tags.png) | us-west-2 |
| 15 | [Tags public route table](images/15-recovery-route-table-tags.png) | us-west-2 |
| 16 | [Tags Internet Gateway](images/16-recovery-igw-tags.png) | us-west-2 |
| 17 | [Tags Web SG](images/17-recovery-web-sg-tags.png) | us-west-2 |
| 18 | [Tags DB SG](images/18-recovery-db-sg-tags.png) | us-west-2 |
| 19 | [Tags main route table](images/19-recovery-main-route-table-tags.png) | us-west-2 |
| 20 | [Key Pair Recovery](images/20-recovery-key-pair.png) | us-west-2 |
| 21 | [Hai S3 bucket và Region](images/21-s3-buckets-verification.png) | us-east-1 và us-west-2 |
| 22 | [DB subnet group Primary và tags](images/22-primary-db-subnet-group.png) | us-east-1 |
| 23 | [DB SG Primary, TCP 3306](images/23-primary-db-sg-inbound.png) | us-east-1 |
| 24 | [Danh sách RDS trước khi tạo, 0 DB](images/24-rds-before.png) | us-east-1 |
| 25 | [Biểu mẫu RDS, cổng 3306 và 5 tags](images/25-rds-tags-form.png) | us-east-1 |
| 26 | [Biểu mẫu drdb, mã hóa và backup](images/26-rds-drdb-encryption-form.png) | us-east-1 |
| 27 | [Biểu mẫu mạng riêng và DB SG](images/27-rds-network-form.png) | us-east-1 |
| 28 | [Biểu mẫu VPC và subnet group](images/28-rds-storage-vpc-form.png) | us-east-1 |
| 29 | [Biểu mẫu db.t3.micro, gp3 20 GiB và autoscaling tắt](images/29-rds-instance-storage-form.png) | us-east-1 |
| 30 | [Biểu mẫu MySQL và định danh](images/30-rds-engine-identifier-form.png) | us-east-1 |
| 31 | [RDS đã nhận yêu cầu, trạng thái Creating](images/31-rds-primary-creating.png) | us-east-1 |
| 32 | [Sự kiện tạo RDS lúc 23:12 UTC+7](images/32-rds-log-view.png) | us-east-1 |
| 33 | [Năm thẻ thực tế trên RDS](images/33-rds-tags.png) | us-east-1 |
| 34 | [Cấu hình MySQL và mã hóa đã áp dụng](images/34-rds-configuration.png) | us-east-1 |
| 35 | [RDS Available và sự kiện backup hoàn tất lúc 23:16 UTC+7](images/35-rds-available-full.png) | us-east-1 |
| 36 | [RDS private, cổng 3306, DB SG Active](images/36-rds-network-active.png) | us-east-1 |
| 37 | [EC2 Dashboard trước khi launch](images/37-ec2-dashboard-before.png) | us-east-1 |
| 38 | [Biểu mẫu EC2 ngày 16/12, chưa chứng minh đã launch](images/38-ec2-network-form.png) | us-east-1 |
| 39 | [Cost and usage 17/12](images/39-cost-17.png) | us-east-1 |
| 40 | [Ngân sách Vocareum hiển thị 0,1/50 USD](images/40-lab-budget.png) | Learner Lab |
| 41 | [EC2 Running, launch time 11:01:59 GMT+7](images/41-ec2-summary.png) | us-east-1 |
| 42 | [SSH, lần cập nhật đầu chưa kết nối được](images/42-web-sg-update.png) | us-east-1 |
| 43 | [SSH sau khi xác minh nguồn /32](images/43-web-sg-current.png) | us-east-1 |
| 44 | [Flask đọc bản ghi MySQL và tệp S3, 04:26:02 UTC](images/44-flask-primary.jpg) | us-east-1 |
| 45 | [Snapshot MySQL nguồn](images/45-rds-primary-snapshot.png) | us-east-1 |
| 46 | [AMI Primary](images/46-ami-primary-ready.png) | us-east-1 |
| 47 | [AMI Recovery và Source AMI ID](images/47-ami-recovery.png) | us-west-2 |
| 48 | [Snapshot Recovery và vùng nguồn](images/48-rds-recovery-snapshot.png) | us-west-2 |
| 49 | [Quy tắc CRR Enabled, LabRole](images/49-s3-crr-enabled.png) | us-east-1 |
| 50 | [Upload thành công 56 B](images/50-s3-upload-success.png) | us-east-1 |
| 51 | [COMPLETED ở nguồn](images/51-s3-source.png) | us-east-1 |
| 52 | [REPLICA ở đích](images/52-s3-west.png) | us-west-2 |
| 53 | [SHA-256 nguồn](images/53-sha256-source.png) | us-east-1 |
| 54 | [SHA-256 bản sao](images/54-sha256-west.png) | us-west-2 |
| 55 | [Chép thủ công một tệp 69 B](images/55-copy-result.png) | us-east-1 |
| 56 | [Hai tệp trong dr/ ở Oregon](images/56-s3-west-files.png) | us-west-2 |
| 57 | [Timeout khi đọc Backup plans](images/57-plans-timeout.png) | us-east-1 |
| 58 | [Timeout khi đọc Vaults Oregon](images/58-vault-west-timeout.png) | us-west-2 |
| 59 | [Timeout khi chọn vault cho EC2](images/59-ondemand-timeout.png) | us-east-1 |
| 60 | [Timeout khi tạo vault trên Console](images/60-vault-timeout.png) | us-east-1 |
| 61 | [Kiểm tra bằng CLI qua Systems Manager](images/61-cli-backup.png) | us-east-1 |
| 62 | [Vault Primary và Job ID EC2](images/62-jobs-start.png) | us-east-1 |
| 63 | [EC2 hoàn tất hai vùng, RDS ở CREATED](images/63-ec2-job-copy.png) | us-east-1 |
| 64 | [Primary sau khi bật lại Lab, kiểm tra trước diễn tập](images/64-primary-ready.png) | us-east-1 |
| 65 | [T0, marker, tệp đã sao chép và yêu cầu tạo Recovery](images/65-drill-t0.png) | us-east-1 |
| 66 | [RDS Recovery Available](images/66-recovery-rds.png) | us-west-2 |
| 67 | [EC2 Recovery Running và SSM Online](images/67-recovery-ec2.png) | us-west-2 |
| 68 | [T1, HTTP, MySQL và SHA-256 tại Oregon](images/68-drill-t1.png) | us-west-2 |
| 69 | [Primary phục vụ lại, AWS Backup RDS nguồn COMPLETED](images/69-primary-restored.png) | us-east-1 |
| 70 | [AWS Backup RDS Copy Job CREATED](images/70-rds-backup-copy-created.png) | us-east-1 → us-west-2 |
| 71 | [Ngân sách Learner Lab sau diễn tập](images/71-lab-budget-after-drill.png) | Learner Lab |
| 72 | [AWS Backup RDS COMPLETED và có recovery point trong vault Oregon](images/72-rds-backup-copy-completed.png) | us-east-1 → us-west-2 |

Xem [giới hạn về thời gian, Account ID và Region](Image_Index.md) và [báo cáo](../../docs/Week02_Report.md).
