# BÁO CÁO TUẦN 01
## Nghiên cứu, thiết kế kiến trúc và thiết lập nền tảng

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy |
| GVHD | Huỳnh Xuân Phụng |
| Nhóm | Monitoring & Operations |
| Môn học | Điện toán đám mây – HK1 2026–2027, đợt 2 |
| Ngày cập nhật tài liệu | 11/12/2026 |
| Trạng thái | Báo cáo tiến độ – nền tảng mạng vùng chính, IAM, S3 hai vùng và Key Pair |

### 1. Mục tiêu tuần 1
Nghiên cứu các dịch vụ AWS và chiến lược DR; xây dựng kiến trúc hai vùng; chuẩn bị VPC, IAM, S3, cặp khóa và thẻ. Thu thập minh chứng thực tế và lập nhật ký công việc tối thiểu 8 giờ/sinh viên.

### 2. Phạm vi và yêu cầu
Hệ thống chính tại us-east-1, dự phòng tại us-west-2. Chỉ sử dụng LabRole/LabInstanceProfile, không tạo người dùng/vai trò IAM. EC2 nano–large, tối đa 9 instance và 32 vCPU chạy đồng thời mỗi vùng; EBS tối đa 100 GB, gp2/gp3. Gắn thẻ Project/Owner; dừng hoặc xóa tài nguyên theo quy định. Tuần 1 chưa triển khai EC2/RDS, sao lưu liên vùng, CloudFormation, failover hay diễn tập DR. DB Subnet Group được bố trí sang tuần 2.

### 3. Nghiên cứu dịch vụ

| Dịch vụ | Vai trò |
|---|---|
| EC2 | Máy chủ ứng dụng; AMI được sao chép sang vùng dự phòng. |
| RDS | MySQL lưu ghi chú; snapshot tạo điểm khôi phục và có thể sao chép liên vùng. |
| S3 | Lưu tệp đính kèm; Versioning quản lý phiên bản; CRR sao chép đối tượng bất đồng bộ. |
| AWS Backup | Quản lý kế hoạch, kho sao lưu và điểm khôi phục; kiểm tra quyền Learner Lab. |
| CloudFormation | Hạ tầng dưới dạng mã (IaC); mẫu và stack để tái tạo tài nguyên. |
| Route 53 | DNS, kiểm tra trạng thái và chuyển đổi dự phòng; vùng riêng tư hoặc mô phỏng tùy quyền. |
| CloudWatch | Chỉ số, nhật ký và cảnh báo. |
| VPC | CIDR, subnet, bảng định tuyến, IGW, Security Group; cô lập lớp web và cơ sở dữ liệu. |
| IAM | LabRole/LabInstanceProfile cung cấp quyền phù hợp; không tạo vai trò mới. |

### 4. Chiến lược DR
Backup & Restore sao lưu dữ liệu và tái tạo hệ thống khi cần; Pilot Light duy trì các thành phần cốt lõi và dữ liệu được cập nhật; Warm Standby duy trì hệ thống thu nhỏ đang hoạt động; Active/Active phục vụ đồng thời tại nhiều vùng.

Đề xuất Backup & Restore với hạ tầng mạng dự phòng chuẩn bị sẵn. Chưa gọi là Pilot Light đầy đủ vì chưa có cơ chế duy trì thành phần dữ liệu cốt lõi liên tục.

- RTO mục tiêu thử nghiệm: ≤ 60 phút.
- RPO mục tiêu thử nghiệm: ≤ 30 phút.
- RTO thực tế = thời điểm dịch vụ phục hồi và kiểm thử đạt − thời điểm gây sự cố.
- RPO thực tế = thời điểm sự cố − thời điểm dữ liệu mới nhất được khôi phục (đo riêng RDS/S3).
- Hai mục tiêu trên chưa được kiểm chứng, không phải cam kết của AWS; RPO phụ thuộc chu kỳ và độ trễ sao lưu/sao chép.

### 5. Kiến trúc mục tiêu
Ứng dụng đề xuất: website quản lý ghi chú, Flask, HTML/CSS, RDS MySQL và S3. EC2 nằm tại subnet công khai, RDS ở subnet riêng tư. Route 53 hoặc mô phỏng chuyển hướng sau khi hệ thống dự phòng sẵn sàng.

| Thông số quy hoạch | us-east-1 | us-west-2 |
|---|---|---|
| VPC | 10.10.0.0/16 | 10.20.0.0/16 |
| Subnet công khai | 10.10.1.0/24; 10.10.2.0/24 | 10.20.1.0/24; 10.20.2.0/24 |
| Subnet riêng tư | 10.10.11.0/24; 10.10.12.0/24 | 10.20.11.0/24; 10.20.12.0/24 |
| NAT Gateway / VPC endpoint | Không / Không | Không / Không |
| Thẻ bắt buộc | Project, Owner | Project, Owner |

CIDR tại us-east-1 đã được đối chiếu với Console; thông số us-west-2 thuộc thiết kế mục tiêu. Xem [sơ đồ kiến trúc](../architecture/README.md).

### 6. Kết quả triển khai và kiểm tra cấu hình

#### 6.1. Hạ tầng mạng tại us-east-1

| Hạng mục | Kết quả quan sát trên AWS Console |
|---|---|
| VPC | dr-primary-vpc, 10.10.0.0/16, Available; DNS hostnames và DNS resolution Enabled; tenancy default. |
| Public subnet 1 | us-east-1a, 10.10.1.0/24, Available. |
| Public subnet 2 | us-east-1b, 10.10.2.0/24, Available. |
| Private subnet 1 | us-east-1a, 10.10.11.0/24, Available. |
| Private subnet 2 | us-east-1b, 10.10.12.0/24, Available. |
| Internet Gateway | dr-primary-igw, Attached vào VPC dự án. |

#### 6.2. Kiểm tra định tuyến

| Bảng định tuyến | Destination | Target | Trạng thái | Liên kết subnet tường minh |
|---|---|---|---|---|
| dr-primary-rtb-public | 0.0.0.0/0; 10.10.0.0/16 | IGW; local | Active | 2 |
| dr-primary-rtb-private1-us-east-1a | 10.10.0.0/16 | local | Active | 1 |
| dr-primary-rtb-private2-us-east-1b | 10.10.0.0/16 | local | Active | 1 |
| dr-primary-rtb-main | 10.10.0.0/16 | local | Active | 0 |

Hai subnet công khai sử dụng bảng định tuyến có tuyến mặc định qua IGW. Hai subnet riêng tư chỉ có tuyến local. Chưa kiểm thử kết nối bằng EC2/RDS; kết quả hiện tại là kiểm tra cấu hình.

#### 6.3. Kiểm tra Security Group

| Security Group | Hướng | Giao thức/cổng | Nguồn hoặc đích |
|---|---|---|---|
| dr-primary-web-sg | Inbound | TCP 22 | IP quản trị /32 |
| dr-primary-web-sg | Inbound | TCP 80 | 0.0.0.0/0 |
| dr-primary-web-sg | Outbound | All traffic | 0.0.0.0/0 |
| dr-primary-db-sg | Inbound | TCP 3306 | dr-primary-web-sg |
| dr-primary-db-sg | Outbound | All traffic | 0.0.0.0/0 |

#### 6.4. Kiểm tra thẻ tài nguyên
Đã đối chiếu thẻ Name, Project=DisasterRecovery, Owner, Environment=Lab, Role=Primary trên 12 tài nguyên thuộc phạm vi kiểm tra (1 VPC, 4 subnet, 4 bảng định tuyến, 1 IGW, 2 Security Group). Không tính các tài nguyên mặc định tự sinh của VPC vào tổng số này.

#### 6.5. Kiểm tra IAM

| Thuộc tính | Kết quả |
|---|---|
| IAM Role | LabRole |
| Instance Profile | LabInstanceProfile, xác nhận qua ARN trong Summary |
| Chính sách gắn với role | 7 (4 AWS managed, 3 customer managed) |
| Maximum session duration | 1 giờ |
| Trusted entities quan sát được | Có EC2 và CloudFormation |
| Phạm vi IAM | Global |

Giữ nguyên các quyền do Learner Lab cấp. CloudTrail bổ sung xác nhận LabInstanceProfile gắn LabRole và trust của EC2, CloudFormation, S3, AWS Backup do Lab cấu hình tự động. Chưa kiểm chứng quyền thực thi CRR/AWS Backup.

#### 6.6. Nền tảng S3 liên vùng
Hai General Purpose Bucket được tạo ngày 11/12/2026: vùng chính us-east-1 lúc 13:25:28 và vùng dự phòng us-west-2 lúc 13:28:21 (UTC+7 theo Console). Cả hai bật Versioning, SSE-S3, Block all public access, có đủ 5 thẻ Name, Project=DisasterRecovery, Owner=ThaiNhutHuy, Environment=Lab, Role tương ứng Primary/Recovery. Chưa cấu hình CRR hoặc kiểm thử phiên bản đối tượng.

Tổng cộng 14 tài nguyên dự án đã đối chiếu thẻ: 12 tài nguyên mạng và 2 S3 bucket. Xem [biên bản S3](../week01/docs/08-s3-foundation.md).

#### 6.7. Key Pair vùng dự phòng
Ngày 11/12/2026 lúc 13:38 GMT+7, tạo thành công RSA Key Pair dr-recovery-key tại us-west-2. Đã lưu đủ 5 thẻ Name, Project, Owner, Environment, Role theo xác nhận của sinh viên. Khóa riêng lưu trên máy sinh viên, không đưa vào Git hoặc báo cáo.

15 tài nguyên dự án được ghi nhận: 12 tài nguyên mạng, 2 bucket S3, 1 Key Pair. Tags đã đối chiếu trên 15 tài nguyên; sinh viên xác nhận đã lưu thẻ Key Pair.

### 7. Minh chứng và đánh giá
Hồ sơ có 56 ảnh: 37 ảnh mạng/IAM ban đầu, 18 ảnh bổ sung S3, Key Pair, EC2, chi phí và End Lab, cùng 1 ảnh CloudTrail; một số ảnh trùng nội dung. VPC và các tài nguyên mạng đã quan sát vẫn tồn tại sau khi khởi động lại Lab. Cấu hình kiểm tra phù hợp với quy hoạch mạng. Một số ảnh chưa thể hiện thời gian chụp hoặc đầy đủ thanh Region; cần bổ sung theo yêu cầu GVHD. Ảnh minh chứng có thể xem trực tiếp tại [thư mục ảnh](../evidence/week01/images) và [danh mục minh chứng](../evidence/week01/README.md).

CloudTrail xuất ngày 11/12/2026: JSON và CSV có cùng 118 Event ID. 32 sự kiện mạng liên quan dự án ngày 10/12/2026, gồm 31 API qua phiên sinh viên và 1 sự kiện AWS tự tạo tài nguyên mặc định, không có mã lỗi. Mốc tạo VPC 13:49:24 và quy tắc DB SG 14:46:08 (UTC+7). Xem [bảng sự kiện](../week01/docs/05-cloudtrail-review.md).

### 8. Chi phí và quản lý tài nguyên
Ngày 10/12/2026, ngân sách khi kết thúc phiên đầu hiển thị $0/$50. Sau khi mở lại Lab, mục Cost and Usage hiển thị chi phí tháng hiện tại $0.00. Các số liệu có thể cập nhật trễ và không chứng minh chi phí toàn dự án bằng 0. Chưa xác minh toàn bộ tài nguyên tính phí hai vùng; kết quả End Lab cuối phiên được ghi nhận bên dưới. Cần xác nhận quy định giữ hạ tầng nền tảng giữa các phiên với GVHD. End Lab không đồng nghĩa với xóa tài nguyên.

Ngày 11/12/2026, trước khi tạo S3: EC2 Dashboard tại cả hai Region hiển thị 0 instances, 0 running, 0 EBS volumes, 0 snapshots, 0 Elastic IPs, 0 load balancers, 0 Auto Scaling Groups và 0 dedicated hosts. Capacity Reservations bị Access denied tại cả hai vùng. EC2 cost Global hiển thị $0.00 (6 tháng gần nhất); Cost and Usage tháng hiện tại và dự báo cuối tháng $0.00; Learner Lab hiển thị Used $0 of $50. Chưa xác minh RDS/NAT/endpoints; kiểm tra chi phí và End Lab bổ sung bên dưới.

Sau khi tạo S3 và Key Pair, Console Cost and Usage hiển thị chi phí tháng hiện tại và dự báo cuối tháng $0.00; Learner Lab hiển thị Used $0 of $50. End Lab thành công, biểu tượng đỏ và timer 00:00. Số liệu có thể cập nhật trễ; End Lab không xác nhận xóa tài nguyên. RDS/NAT/endpoints chưa được rà soát đầy đủ.

### 9. Giới hạn đánh giá
Báo cáo xác nhận nền tảng mạng us-east-1, IAM, S3 hai vùng và Key Pair us-west-2. Mạng vùng đích, kiểm thử đối tượng S3, sao lưu, khôi phục và chuyển đổi dự phòng chưa được xác nhận. Cần kiểm tra quyền dịch vụ thực tế của Learner Lab; không tạo IAM role trái quy định. RTO/RPO chưa được đo.

### 10. Khai báo sử dụng AI
ChatGPT hỗ trợ tổng hợp kiến thức, đề xuất kiến trúc, quy hoạch CIDR, hướng dẫn thao tác, lập mẫu báo cáo/nhật ký, sơ đồ và cập nhật Git. Sinh viên trực tiếp triển khai AWS và chịu trách nhiệm kiểm chứng, giải thích mọi cấu hình. AI không trực tiếp triển khai tài nguyên AWS.

### 11. Kế hoạch tuần 2
Tuần 2: hoàn thiện mạng vùng dự phòng, DB Subnet Group, EC2, RDS, ứng dụng thử nghiệm, AMI Copy, RDS Snapshot Copy, S3 CRR, AWS Backup và kiểm thử từng thành phần.

### 12. Hồ sơ kỹ thuật bổ sung
- [Nghiên cứu dịch vụ](../week01/docs/01-service-research.md).
- [Chiến lược DR và phương pháp đo](../week01/docs/02-dr-strategy.md).
- [Biên bản triển khai](../week01/docs/03-deployment-record.md).
- [Bảng kiểm tra cấu hình](../week01/docs/04-validation-results.md): 14 kiểm tra cấu hình đạt, 1 kiểm tra một phần, 2 chưa xác nhận; không phải kiểm thử kết nối.
- [Đối chiếu CloudTrail](../week01/docs/05-cloudtrail-review.md): đã đối chiếu 32 sự kiện mạng dự án.
- [Chi phí và quản lý tài nguyên](../week01/docs/06-cost-and-cleanup.md).
- [Kế hoạch tuần 2](../week01/docs/07-week02-plan.md).

### 13. Tài liệu tham khảo
- [Các phương án DR trên AWS](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)
- [Điều kiện sao chép S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.html)
- [Tạo RDS instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CreateDBInstance.html)
- [Route 53 failover trong private hosted zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html)

[Danh mục minh chứng và log](../evidence/week01/README.md). Báo cáo tuần sử dụng Markdown và liên kết GitHub.
