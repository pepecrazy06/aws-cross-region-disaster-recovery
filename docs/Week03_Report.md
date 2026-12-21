# BÁO CÁO TUẦN 03
## Tích hợp, bảo mật, giám sát và tự động hóa hệ thống DR

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy |
| MSSV | 24110227 |
| GVHD | Huỳnh Xuân Phụng |
| Nhóm | Monitoring & Operations |
| Môn học | Điện toán đám mây – HK1 2026–2027, đợt 2 |
| Thời gian thực hành | 20–21/12/2026 theo UTC trên ảnh AWS (21/12/2026 theo giờ Việt Nam) |
| Ngày cập nhật tài liệu | 21/12/2026 |
| Thời lượng thực tế | 2,0 giờ đã xác nhận (20/12 UTC làm 0,5 giờ và 21/12 UTC làm 1,5 giờ) |
| Trạng thái | Hoàn thành các hạng mục kỹ thuật Tuần 3, còn 6,0 giờ cần thực hiện bổ sung theo yêu cầu môn học |

### 1. Mục tiêu Tuần 3

Kế thừa hệ thống Backup & Restore giữa `us-east-1` và `us-west-2` từ Tuần 2. Theo nhận xét của GVHD, tiếp tục tích hợp, rà soát bảo mật, giám sát CloudWatch, tái tạo môi trường Recovery bằng CloudFormation, mô phỏng chuyển hướng truy cập và đo lại RPO MySQL với mục tiêu ≤ 30 phút. [Kế hoạch Tuần 3](../week02/docs/13-week03-plan.md).

### 2. Phạm vi và phương pháp

Thực hành trên AWS Academy Learner Lab, Account ID `156751526436`. Dùng `LabRole` và `LabInstanceProfile` có sẵn. Duy trì hạ tầng Tuần 2 và dựng một môi trường Recovery thử nghiệm riêng từ mẫu IaC. Kiểm thử ứng dụng bằng SSM, MySQL qua TLS và dữ liệu S3 qua SDK của ứng dụng. Các mốc kỹ thuật được ghi ở UTC.

### 3. Vai trò các dịch vụ

| Dịch vụ | Vai trò trong Tuần 3 |
|---|---|
| EC2, RDS, S3 | Chạy Flask, lưu marker MySQL, sao chép và kiểm tra dữ liệu tệp |
| AWS Backup | Kiểm tra recovery point của Tuần 2, chọn AMI và snapshot thủ công còn sử dụng được cho lần thử mới |
| CloudWatch | Giám sát phản hồi `/ready` bằng custom metric, log và alarm |
| CloudFormation | Tạo mạng, EC2 và RDS Recovery từ mẫu và các bản sao sẵn có |
| Systems Manager | Truy cập hai EC2, chạy kiểm thử, đối chiếu inventory và mô phỏng chuyển hướng |
| IAM | Sử dụng LabRole và LabInstanceProfile có sẵn |

### 4. Kiến trúc và tự động hóa hạ tầng Recovery

Mẫu [CloudFormation recovery.yaml](../week03/cloudformation/recovery.yaml) tạo mạng riêng tại Oregon. Một VPC `10.30.0.0/16`, public subnet cho EC2 t3.micro, hai private subnet ở hai AZ cho RDS db.t3.micro. EC2 chạy từ AMI đã sao chép, root EBS gp3 8 GiB và IMDSv2 required. RDS 20 GiB, private, mã hóa, khôi phục từ snapshot B. Web SG không có inbound, DB SG chỉ nhận TCP 3306 từ Web SG. Mẫu khai báo Project và Owner trên tài nguyên có hỗ trợ tags. Xác minh cấu hình thực tế tại [ảnh 55](../evidence/week03/images/55-recovery-ec2-ssm-rds.png) và [ảnh 65](../evidence/week03/images/65-recovery-security-verify.png).

```mermaid
flowchart LR
    U[Sinh viên dùng SSM]
    subgraph E[Primary us-east-1]
      PE[EC2 Flask]
      PD[RDS MySQL private]
      PS[S3 Primary]
      CW[CloudWatch AppReady và alarm]
    end
    subgraph W[Recovery us-west-2]
      A[AMI copy]
      S[Snapshot B Available]
      WS[S3 Recovery]
      subgraph V[CloudFormation VPC 10.30.0.0/16]
        RE[EC2 t3.micro]
        RD[RDS private db.t3.micro]
      end
    end
    U --> PE
    U --> RE
    PE --> PD
    PE --> PS
    PE --> CW
    PE -.-> A --> RE
    PD -.-> S --> RD
    PS -->|CRR| WS
    RE -->|TLS 3306| RD
    RE --> WS
```

### 5. Kết quả triển khai và kiểm tra cấu hình

#### 5.1. Tích hợp và rà soát bảo mật

Kiểm tra đầu phiên cho thấy AMI và snapshot thủ công Tuần 2 vẫn Available. Hai recovery point EC2 trong vault AWS Backup đã hết hạn khi kiểm tra. S3 Versioning, CRR và Block Public Access được đối chiếu tại cả hai vùng. Các DB Security Group chỉ cho phép TCP 3306 từ Web Security Group tương ứng. [Biên bản khảo sát](../week03/docs/01-initial-review.md).

Sau khi sinh viên cấp lại cấu hình Flask qua SSM ở Primary, `/health` trả status ok, `/ready` đọc MySQL và liệt kê S3. Lần kiểm thử lúc 12:12:34 UTC đọc được hai bản ghi và kiểm chứng SHA-256 hai tệp tải từ S3. Khi khôi phục ứng dụng ở Recovery, cả hai endpoint và kiểm tra hash đều thành công. [Ảnh Primary](../evidence/week03/images/32-primary-integration-pass.png) · [Ảnh Recovery](../evidence/week03/images/61-recovery-integration-and-markers.png).

#### 5.2. CloudWatch

| Thông số CloudWatch | Giá trị |
|---|---|
| Namespace / metric | DisasterRecovery/Flask / AppReady |
| Dimension | InstanceId của EC2 Primary |
| Phản hồi | 1 khi `/ready` HTTP 200 và đúng MySQL/S3/Region, 0 khi lỗi |
| Alarm | `dr-primary-flask-ready`, Minimum, 60 giây, threshold < 1, 1/1 datapoint |
| Log group | `/dr-week03/flask`, lưu 1 ngày |
| Kiểm thử | OK → ALARM lúc 12:31:22.374 UTC; ALARM → OK lúc 12:33:22.375 UTC |

Tại T0, tạm dừng Flask và xác minh HTTP lỗi. Đặt bộ hẹn giờ khởi động lại để giới hạn gián đoạn. Sau khi phát hiện alarm ALARM, bật lại Flask Primary. CloudWatch nhận giá trị 1 từ probe khi ứng dụng phục vụ lại và alarm chuyển OK. Hai lần curl ngay sau khi start còn bị từ chối trong lúc Gunicorn khởi động; probe và kiểm tra tiếp theo thành công. [Datapoint và log retention](../evidence/week03/images/39-cloudwatch-metric-log-retention.png) · [Lịch sử chuyển trạng thái](../evidence/week03/images/58-cloudwatch-controlled-ok-alarm-ok.png).

#### 5.3. Tái tạo Recovery bằng CloudFormation

| Mốc UTC ngày 21/12/2026 | Kết quả |
|---|---|
| 11:48:19 | `validate-template` thành công, mẫu có 17 tài nguyên logic |
| 12:30:10 | Change set `create-from-snapshot-b` AVAILABLE, 17 thao tác Add |
| 12:30:36 | Thực thi change set cho stack `dr-recovery-week03` |
| 12:36:51 | Stack CREATE_COMPLETE, Outputs trả VPC, EC2, DB identifier và DB endpoint; RDS Available |
| 12:38:44 | Sau nhập mật khẩu trực tiếp qua SSM, ứng dụng ở Recovery trả HTTP, MySQL và S3 thành công |

EC2 Recovery được tạo từ AMI `ami-0049830209a8f98b8`. RDS `dr-recovery-week03-db` được khôi phục từ snapshot `dr-recovery-week03-20261221-b`. Mạng riêng của stack và mạng Tuần 2 cùng tồn tại. Các mốc này thể hiện kết quả IaC và kiểm thử ứng dụng. [Mẫu CloudFormation](../week03/cloudformation/recovery.yaml) · [Change set](../evidence/week03/images/49-cloudformation-change-set-review.png) · [Events](../evidence/week03/images/52-cloudwatch-alarm-and-cfn-events.png) · [Outputs](../evidence/week03/images/60-cloudformation-create-complete.png).

#### 5.4. Mô phỏng phương án Route 53

Phạm vi kiểm thử là chuyển thủ công đầu truy cập giữa hai EC2 bằng Session Manager, dùng tín hiệu `AppReady` và lịch sử CloudWatch alarm để theo dõi sự cố. Sau khi Primary phục vụ lại và stack ở Oregon sẵn sàng, chuyển đầu kiểm thử sang Recovery lúc 12:38:44 UTC, rồi quay về Primary lúc 12:41:39 UTC. Cả hai lần `/ready` đều thành công. Tuần 3 sử dụng phương án mô phỏng theo đề bài; hosted zone, DNS health check và DNS failover tự động chưa được triển khai. [Biên bản chuyển hướng](../week03/docs/05-route53-simulation.md).

### 6. Kết quả cải thiện RPO MySQL

| Mốc UTC ngày 21/12/2026 | Kết quả |
|---|---|
| 12:14:26, 12:19:30, 12:24:35, 12:29:43 | Ghi và xác minh bốn marker MySQL trên Primary |
| 12:14:35 và 12:24:45 | Gửi yêu cầu tạo hai snapshot, cách 10 phút 10 giây |
| 12:29:43 | Bản sao B đã Available tại Oregon. Bản sao A đã Available từ lần kiểm tra lúc 12:19:30 |
| 12:30:29.360006505 | T0, chọn snapshot B mới nhất đã Available |
| 12:38:44 | Recovery hoạt động từ snapshot B, 5 record trong DB và hai tệp S3 hash đúng |
| 12:40:32 | Script đối chiếu inventory hai vùng: marker 1–3 có trên Recovery, marker 4 vắng mặt |

Đối chiếu hai inventory bằng script, Primary có sáu bản ghi và Recovery có năm. Bốn marker thử của Tuần 3 cho kết quả sau.

| Marker (UUID) | Thời điểm ghi UTC | Recovery |
|---|---|---|
| `9e9def41-31cf-4292-8a96-9f2e57328afb` | 12:14:26.245745 | PRESENT |
| `f93ac516-e548-4a73-b85d-a1b51f36a693` | 12:19:30.544449 | PRESENT |
| `6d0df367-42af-4e53-9eae-4453877716bc` | 12:24:35.317391 | PRESENT, mới nhất đã khôi phục |
| `1fb4d1c7-9a50-43fe-b529-b300bb55064c` | 12:29:43.085623 | ABSENT, ghi sau snapshot B |

Marker thứ tư xuất hiện trên Primary trước T0 nhưng sau điểm snapshot được dùng để restore, vì vậy thiếu ở Recovery. Marker thứ ba được khôi phục và dùng để đo RPO. RPO quan sát = 12:30:29.360006 − 12:24:35.317391 = **354,042615 giây**.

| Phép đo | Kết quả | Mục tiêu | Đánh giá |
|---|---:|---:|---|
| RTO sơ bộ Tuần 2 | 25 phút 40,411 giây | ≤ 60 phút | Đạt |
| RPO MySQL Tuần 2 | 1 giờ 58 phút 51,417 giây | ≤ 30 phút | Chưa đạt |
| RPO S3 Tuần 2 | 24,726 giây | ≤ 30 phút | Đạt |
| **RPO MySQL Tuần 3** | **5 phút 54,043 giây** | ≤ 30 phút | **Đạt** |

Mức giảm RPO MySQL so với Tuần 2 = (7.131,417 − 354,042615) / 7.131,417 × 100% ≈ **95,04%**. Kết quả Tuần 3 đạt mục tiêu 30 phút trong phép thử với hai snapshot mới và marker cách khoảng 5 phút. [Biên bản RPO và công thức](../week03/docs/04-rpo-mysql.md) · [Script đo RPO](../week03/scripts/measure_rpo.py) · [Ảnh kết quả](../evidence/week03/images/63-rpo-mysql-pass.png) · [Đối chiếu UUID](../evidence/week03/images/64-primary-marker-uuid-review.png).

### 7. Minh chứng và đánh giá theo yêu cầu GVHD

| Hạng mục | Trạng thái | Minh chứng |
|---|---|---|
| Rà soát hạ tầng, bảo mật và sao lưu | Hoàn thành rà soát | 04–10, 17–22, 65 |
| Tích hợp EC2–RDS–S3 | Kiểm thử hai vùng thành công | 32, 54, 61, 66 |
| CloudWatch | Metric 0/1, log và lịch sử OK → ALARM → OK | 24–27, 31, 33, 39–40, 50, 52–53, 58 |
| CloudFormation | Mẫu 17 tài nguyên, stack CREATE_COMPLETE, Recovery hoạt động | 28, 30, 48–49, 51–52, 55–61 |
| Route 53 hoặc mô phỏng | Mô phỏng chuyển hướng qua SSM đạt | 50, 58, 61, 66 |
| RPO MySQL | 5 phút 54,043 giây, đạt trong lần thử | 34–47, 50, 63–64 |
| Chi phí và dừng tài nguyên | Đã dừng sáu EC2/RDS, sinh viên xác nhận End Lab | 68–76 và xác nhận của sinh viên |
| Worklog | 2,0/8,0 giờ thực tế, còn 6,0 giờ cần bổ sung | [Worklog](Week03_Worklog.md) |

Tổng cộng 76 ảnh minh chứng thực tế có danh mục. Giờ UTC, Account ID và phạm vi Region được đối chiếu theo [danh mục minh chứng](../evidence/week03/README.md). Các ảnh giao diện thiếu giờ chụp và các lệnh liên vùng được ghi giới hạn trong danh mục.

### 8. Chi phí và quản lý tài nguyên

| Mốc quan sát Learner Lab | Ngân sách đã sử dụng |
|---|---:|
| Kiểm tra đầu tiên (20/12 UTC) | 3,2/50 USD |
| Mở lại Lab (21/12 UTC) | 3,9/50 USD |
| Kiểm tra cuối phiên | **4/50 USD** |

Đã dừng tiến trình lấy mẫu CloudWatch, xác minh cả ba EC2 Stopped và ba RDS Stopped temporarily. Sinh viên xác nhận đã bấm End Lab sau khi kiểm tra trạng thái trên Console. Giữ AMI, S3, các snapshot thủ công và stack để phục vụ kiểm thử Tuần 4. Con số 4/50 USD là số liệu quan sát trên Learner Lab khi kiểm tra, có thể cập nhật trễ. Chi phí cuối dự án sẽ được tổng hợp ở Tuần 4. [Kiểm kê và ngân sách](../week03/docs/06-cost-and-cleanup.md).

### 9. Giới hạn đánh giá

- RPO mới đo cho một kịch bản MySQL và điểm phục hồi đã chọn. Kết quả S3 của Tuần 3 là xác minh hai tệp tải xuống có SHA-256 khớp. RTO đầu cuối sẽ được đo lại trong buổi diễn tập tổng thể Tuần 4, do Primary đã được bật lại trước khi Recovery hoàn tất trong lần thử này.
- Phạm vi chuyển hướng là mô phỏng thủ công qua SSM. Web App lắng nghe trên loopback, Health Check và DNS failover chính thức của Route 53 là phần có thể nghiên cứu thêm.
- Một số ảnh Console có Account ID và Region nhưng thiếu timestamp UTC. Ảnh Learner Lab thể hiện ngân sách và trạng thái phiên; ảnh 25 không có dòng Account ID. Xác nhận End Lab dựa trên thông tin của sinh viên, chưa có ảnh sau End Lab.
- Worklog đã xác nhận 2,0 giờ. Sinh viên dự kiến thực hiện 6,0 giờ tự nghiên cứu, kiểm tra mã nguồn và chuẩn bị vấn đáp trong ba buổi bổ sung. Thời lượng sẽ cập nhật theo công việc thực tế.

### 10. Khai báo sử dụng AI

AI hỗ trợ soạn và kiểm tra script/template, thao tác AWS theo yêu cầu của sinh viên, lưu minh chứng, tính RPO và tổng hợp báo cáo. Sinh viên xác nhận phạm vi triển khai, trực tiếp nhập thông tin xác thực, theo dõi và kiểm chứng kết quả; tự nghiên cứu cấu hình và chịu trách nhiệm giải thích khi vấn đáp.

### 11. Kết luận và công việc tiếp theo

Các hạng mục kỹ thuật Tuần 3 đã được kiểm thử thực tế. CloudWatch ghi chu trình OK → ALARM → OK, mẫu CloudFormation tạo thành công môi trường Recovery, RPO MySQL đạt 5 phút 54,043 giây, giảm khoảng 95,04% so với Tuần 2. Tiếp tục hoàn thành [ba buổi nghiên cứu và kiểm chứng bổ sung](Week03_Worklog.md#kế-hoạch-bổ-sung-thời-lượng), cập nhật worklog và Git theo ngày thực hiện. Tuần 4 tập trung diễn tập tổng thể, đánh giá RTO/RPO, chi phí, cleanup, báo cáo và video demo. [Kế hoạch Tuần 4](../week03/docs/07-week04-plan.md).

### 12. Hồ sơ kỹ thuật bổ sung

- [Hồ sơ Tuần 3](../week03/README.md), [mẫu CloudFormation](../week03/cloudformation/recovery.yaml) và [mã kiểm thử](../week03/scripts/).
- [Báo cáo Tuần 2](Week02_Report.md), [kế hoạch Tuần 3](../week02/docs/13-week03-plan.md) và [danh mục 76 ảnh](../evidence/week03/README.md).

### 13. Tài liệu tham khảo

- [Amazon CloudWatch custom metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html)
- [AWS CloudFormation change sets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html)
- [Amazon RDS copy DB snapshots](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CopySnapshot.html)
- [Route 53 failover with private hosted zones](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html)
