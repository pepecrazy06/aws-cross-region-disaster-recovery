# 03 — Mẫu CloudFormation Recovery

Mục tiêu dựng một môi trường Recovery riêng tại Oregon từ AMI và snapshot đã sao chép, theo mô hình Backup & Restore. Tài nguyên Tuần 2 được giữ nguyên.

## 1. Nguồn phục hồi và mẫu

Kiểm tra lúc 11:46:33 UTC ngày 21/12/2026 xác nhận AMI `ami-0049830209a8f98b8` available, x86_64, root `/dev/xvda`, gp3 8 GiB. Key Pair `dr-recovery-key` còn tồn tại. Snapshot Tuần 2 `dr-recovery-db-20261217` available, MySQL, gp3 20 GiB, đã mã hóa. Danh sách stack chưa xóa tại Oregon rỗng. [Ảnh 28](../../evidence/week03/images/28-cloudformation-source-check.png).

Kiểm tra lại lúc 12:22:56 UTC hiển thị hai VPC hiện có (`172.31.0.0/16` và `10.20.0.0/16`). Chỉ một EC2 t3.micro và một RDS db.t3.micro của Tuần 2, đều stopped. CIDR 10.30.0.0/16 của stack thử không trùng với các VPC hiện có. [Ảnh 42](../../evidence/week03/images/42-recovery-capacity-precheck.png).

Mẫu [recovery.yaml](../cloudformation/recovery.yaml) gồm 17 tài nguyên logic, tham số AMI, snapshot, key pair, LabInstanceProfile, Project, Owner và tên RDS. Một VPC 10.30.0.0/16 riêng có public subnet dành cho EC2 và hai private subnet khác Availability Zone dành cho RDS. DB Security Group chỉ nhận TCP 3306 từ Web Security Group. Web Security Group không có inbound, EC2 dùng kết nối outbound và SSM. Không tạo NAT hoặc IAM mới. EC2 t3.micro, gp3 8 GiB, RDS db.t3.micro riêng khôi phục từ snapshot, không public. Thẻ Project và Owner được gắn vào các tài nguyên hỗ trợ tags, EC2 truyền tags sang root volume.

```mermaid
flowchart LR
    P[Primary us-east-1]
    AMI[AMI copy tại Oregon]
    SNAP[RDS snapshot copy tại Oregon]
    S3[S3 Recovery bucket có Versioning và CRR]
    subgraph VPC[Recovery VPC 10.30.0.0/16]
      IGW[Internet gateway]
      subgraph PUB[Public subnet 10.30.1.0/24]
        EC2[EC2 t3.micro với LabInstanceProfile]
      end
      subgraph PRIV[DB subnet group gồm hai private subnet]
        RDS[RDS db.t3.micro]
      end
      EC2 -->|TLS 3306 qua Web SG| RDS
      EC2 --> IGW
    end
    P --> AMI --> EC2
    P --> SNAP --> RDS
    P -->|CRR| S3
    EC2 -->|S3 API| S3
    SSM[Session Manager] --> EC2
```

Sơ đồ mô tả tài nguyên trong mẫu và các nguồn sẵn có; kết quả triển khai thực tế được ghi ở biên bản bên dưới.

## 2. Xác thực mẫu trên AWS

Đã đọc cấu trúc YAML cục bộ và kiểm tra 17 tài nguyên, không có IAM/NAT, DB private, EBS 8 GiB. Lúc 11:48:19 UTC, `aws cloudformation validate-template` ở us-west-2 trả về phần mô tả, bảy tham số và `Capabilities: null`. [Ảnh 30](../../evidence/week03/images/30-cloudformation-validate.png).

## 3. Change set và triển khai stack

Sau khi snapshot B `dr-recovery-week03-20261221-b` được sao chép và Available tại Oregon, lúc 12:29:55 UTC tạo change set `create-from-snapshot-b` cho stack `dr-recovery-week03`, với AMI `ami-0049830209a8f98b8` và snapshot B. [Ảnh 48](../../evidence/week03/images/48-cloudformation-change-set-created.png).

Lúc 12:30:10 UTC, `describe-change-set` trả về CREATE_COMPLETE, Execution AVAILABLE, gồm 17 thao tác Add cho các tài nguyên trong mẫu. [Ảnh 49](../../evidence/week03/images/49-cloudformation-change-set-review.png). Thực thi lúc 12:30:36 UTC, stack chuyển CREATE_IN_PROGRESS. [Ảnh 51](../../evidence/week03/images/51-cloudformation-executed.png).

| Mốc UTC | Trạng thái quan sát |
|---|---|
| 12:31:21.341 | RecoveryWeb CREATE_COMPLETE ([ảnh 52](../../evidence/week03/images/52-cloudwatch-alarm-and-cfn-events.png)) |
| 12:32:53 | EC2 `i-0a60d13f56adec5cd` chạy t3.micro, LabInstanceProfile, IMDSv2 required, SSM Online. RDS đang creating, db.t3.micro, private ([ảnh 55](../../evidence/week03/images/55-recovery-ec2-ssm-rds.png)) |
| 12:33:51 | Đã kết nối SSM vào EC2 mới và chuẩn bị [script resume Recovery](../scripts/resume_recovery.py), [script kiểm tra DR](../scripts/check_dr.py); runtime chưa được cấp lại ([ảnh 57](../../evidence/week03/images/57-recovery-runtime-precheck.png)) |
| 12:34:14 | Stack CREATE_IN_PROGRESS, RDS đang configuring-enhanced-monitoring, 20 GiB, mã hóa, private ([ảnh 59](../../evidence/week03/images/59-recovery-db-configuring.png)) |
| 12:36:51 | Stack CREATE_COMPLETE, RDS Available và private; Outputs trả về VPC, WebInstanceId, DatabaseIdentifier và DatabaseEndpoint ([ảnh 60](../../evidence/week03/images/60-cloudformation-create-complete.png)) |

[Console SSM Online](../../evidence/week03/images/56-recovery-ssm-console.png). Sinh viên nhập lại mật khẩu `drapp` trực tiếp trên EC2 Recovery mới. Lúc 12:38:44 UTC, `/health` trả ok, `/ready` đọc MySQL và liệt kê S3, đọc được 5 record và xác minh hash hai tệp. [Ảnh 61](../../evidence/week03/images/61-recovery-integration-and-markers.png).

Kiểm tra bảo mật lúc 12:41:27 UTC cho thấy Web SG không có inbound, DB SG chỉ có TCP 3306 từ Web SG, không có CIDR nguồn. RDS Available, Public=false, Encrypted=true, DB Subnet Group có hai subnet. [Ảnh 65](../../evidence/week03/images/65-recovery-security-verify.png).

Kết quả **triển khai và kiểm thử thực tế đạt**. Stack sử dụng snapshot B, IAM role/profile có sẵn. Mạng và tài nguyên Tuần 2 được giữ riêng.
