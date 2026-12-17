# BÁO CÁO TUẦN 02
## Triển khai chức năng cốt lõi và diễn tập khôi phục liên vùng

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy |
| MSSV | 24110227 |
| GVHD | Huỳnh Xuân Phụng |
| Nhóm | Monitoring & Operations |
| Môn học | Điện toán đám mây – HK1 2026–2027, đợt 2 |
| Thời gian thực hành | 16–17/12/2026 |
| Ngày cập nhật tài liệu | 17/12/2026 |
| Trạng thái | Hoàn tất triển khai và kiểm thử sơ bộ trên AWS Learner Lab. Nhật ký ghi nhận 8 giờ theo bảng sinh viên cung cấp |

### 1. Mục tiêu tuần 2

Hoàn thiện hạ tầng Recovery tại `us-west-2`, triển khai ứng dụng Flask với RDS MySQL và S3 tại `us-east-1`, sau đó kiểm thử sao lưu và sao chép liên vùng. Theo phản hồi của GVHD ngày 11/12/2026, phạm vi Tuần 2 có thêm diễn tập failover sơ bộ, đo thời gian khôi phục và đối chiếu dữ liệu sau khôi phục. [Kế hoạch đã lập ở Tuần 1](../week01/docs/07-week02-plan.md).

### 2. Phạm vi và yêu cầu

Thực hành trên AWS Academy Learner Lab, tài khoản `156751526436`, trong hai vùng được phép. Nhóm sử dụng `LabRole` và `LabInstanceProfile` có sẵn. Cấu hình kiểm thử gồm một EC2 `t3.micro` với ổ gốc gp3 8 GiB và một RDS MySQL `db.t3.micro` ở mỗi vùng sau khi khôi phục. Các tài nguyên dự án sử dụng thẻ `Project=DisasterRecovery` và `Owner=ThaiNhutHuy`. Phạm vi đối chiếu thẻ được ghi riêng ở mục 5.

### 3. Vai trò dịch vụ trong triển khai

| Dịch vụ | Vai trò trong Tuần 2 |
|---|---|
| Amazon VPC | Tách lớp EC2 và RDS bằng public subnet, private subnet và Security Group ở cả hai vùng |
| Amazon EC2 | Chạy Flask và Gunicorn. AMI lưu môi trường ứng dụng để tái tạo EC2 tại Oregon |
| Amazon RDS | Lưu bản ghi kiểm thử trên MySQL. Snapshot thủ công được sao chép và dùng để khôi phục DB ở Oregon |
| Amazon S3 | Lưu tệp kiểm thử có SHA-256. Versioning và CRR hỗ trợ sao chép các đối tượng mới sang vùng dự phòng |
| AWS Backup | Tạo và sao chép recovery point theo yêu cầu của EC2 và RDS vào vault ở hai vùng |
| AWS Systems Manager | Chạy lệnh xác minh, cấu hình ứng dụng qua Session Manager và mô phỏng chuyển truy cập |
| AWS IAM | `LabInstanceProfile` cấp `LabRole` cho EC2. CRR và AWS Backup sử dụng role có sẵn |

### 4. Chiến lược DR và kiến trúc đã kiểm thử

Triển khai **Backup & Restore** với mạng Recovery chuẩn bị sẵn. Bản sao AMI, snapshot và dữ liệu S3 đã có trước khi ngắt dịch vụ. EC2 và RDS tại Oregon được tạo trong buổi diễn tập. Chuyển sang ứng dụng Recovery bằng Session Manager và kiểm tra HTTP tại máy chủ. Hai vault AWS Backup được xác minh riêng. Buổi diễn tập sử dụng AMI và snapshot thủ công.

```mermaid
flowchart LR
    U["Sinh viên kiểm thử qua Session Manager"]
    subgraph E["Primary · us-east-1"]
        subgraph EVPC["VPC 10.10.0.0/16"]
            PE["EC2 Flask · public subnet"]
            PD["RDS MySQL · private subnet"]
        end
        PS["S3 Primary"]
        PB["AWS Backup vault nguồn"]
    end
    subgraph W["Recovery · us-west-2"]
        subgraph WVPC["VPC 10.20.0.0/16"]
            WE["EC2 Flask · public subnet"]
            WD["RDS MySQL · private subnet"]
        end
        WS["S3 Recovery"]
        WB["AWS Backup vault đích"]
    end
    U -->|"Kiểm thử Primary"| PE
    U -->|"Kiểm thử Recovery"| WE
    PE -->|"TLS · TCP 3306"| PD
    WE -->|"TLS · TCP 3306"| WD
    PE --> PS
    WE --> WS
    PE -.->|"AMI Copy rồi launch"| WE
    PD -.->|"Snapshot Copy rồi restore"| WD
    PS -.->|"S3 CRR · dr/"| WS
    PE -.->|"Sao lưu theo yêu cầu"| PB
    PD -.->|"Sao lưu theo yêu cầu"| PB
    PB -.->|"Sao chép recovery point"| WB
```

Các đường nối với S3 và AWS Backup biểu diễn quan hệ dịch vụ. Xem thêm [sơ đồ mục tiêu và tệp Draw.io của dự án](../architecture/README.md).

### 5. Kết quả triển khai và kiểm tra cấu hình

#### 5.1. Mạng Recovery và kiểm soát truy cập

Ngày 16/12, giữ lại mạng Primary, hai bucket S3 và Key Pair từ Tuần 1. Tạo `dr-recovery-vpc` với hai public subnet, hai private subnet, bốn bảng định tuyến gồm main và một Internet Gateway. Public subnets có tuyến mặc định qua Internet Gateway. Private subnets chỉ có tuyến local theo Resource map. Mỗi DB Subnet Group gồm hai private subnet trên hai Availability Zone. [Mạng Recovery](../week02/docs/02-recovery-network.md) · [DB Subnet Groups](../week02/docs/04-db-subnet-groups.md).

| Lớp | Primary · us-east-1 | Recovery · us-west-2 |
|---|---|---|
| Public subnets | 10.10.1.0/24 và 10.10.2.0/24 | 10.20.1.0/24 và 10.20.2.0/24 |
| Private subnets | 10.10.11.0/24 và 10.10.12.0/24 | 10.20.11.0/24 và 10.20.12.0/24 |
| DB Security Group | TCP 3306 từ `dr-primary-web-sg` | TCP 3306 từ `dr-recovery-web-sg` |
| DB Subnet Group | `dr-primary-db-subnet-group` | `dr-recovery-db-subnet-group` |

Đã xác minh thẻ trên các tài nguyên đại diện, hai DB Subnet Group, hai Security Group Recovery và các máy trong phạm vi triển khai có minh chứng kèm theo. Resource Explorer từ chối quyền Search, nhóm chuyển sang đối chiếu thẻ thủ công. Một số subnet và bảng định tuyến private chưa có ảnh thẻ riêng. [Security Groups](../week02/docs/03-security-groups.md) · [Giới hạn Learner Lab](../week02/docs/05-lab-limitations.md).

#### 5.2. RDS MySQL, EC2 và Flask Primary

`dr-primary-db` chạy MySQL Community 8.4.13, Single-AZ tại `us-east-1b`, có 20 GiB gp3 mã hóa và Publicly accessible = No. EC2 `dr-primary-web` thuộc `us-east-1a`, chạy Amazon Linux 2023 với IMDSv2 bắt buộc. Flask chạy qua Gunicorn trên `127.0.0.1:8000`. Truy cập lần đầu qua SSH tunnel, sau đó dùng Session Manager cho diễn tập. Tài khoản ứng dụng `drapp` chỉ có quyền SELECT và INSERT trên bảng kiểm thử, kết nối MySQL qua TLS. Tệp cấu hình chạy nằm trên `/run` và được cấp lại sau khởi động hoặc phục hồi. [RDS Primary](../week02/docs/06-rds-deployment.md) · [EC2 và Flask](../week02/docs/07-ec2-flask-deployment.md).

Ngày 17/12 lúc 04:25 UTC, `/health` trả `ok`, `/ready` xác nhận đọc MySQL và liệt kê S3. Đã tạo và đọc lại một marker MySQL, tải lên một tệp S3 69 byte rồi tải xuống để kiểm tra SHA-256. Giao diện Flask hiển thị bản ghi và tệp lúc 04:26:02 UTC. [Minh chứng kiểm thử Primary](../evidence/week02/images/44-flask-primary.jpg).

#### 5.3. AMI và RDS Snapshot Copy

| Tài nguyên | Bản nguồn · us-east-1 | Bản sao · us-west-2 | Đối chiếu |
|---|---|---|---|
| EC2 AMI | `ami-0a3d2435af8af5f92` | `ami-0049830209a8f98b8` | Available ở hai vùng. AMI đích ghi đúng Source AMI ID |
| Snapshot RDS | `dr-primary-db-20261217` | `dr-recovery-db-20261217` | Available ở hai vùng. Snapshot đích ghi vùng nguồn và khóa mã hóa |

AMI nguồn tạo lúc 04:30:31 UTC, AMI đích lúc 04:34:43 UTC. RDS hiển thị thời điểm tạo gốc 11:30 và tạo bản sao 11:36 theo UTC+7. Chi tiết giờ trên Console là thời điểm tạo tài nguyên. [Biên bản và ảnh 45–48](../week02/docs/08-cross-region-copies.md).

#### 5.4. S3 Cross-Region Replication

Hai bucket bật Versioning. Quy tắc `dr-primary-to-oregon` sử dụng LabRole và lọc prefix `dr/`. Tệp SSE-S3 56 byte ghi sau khi bật CRR chuyển sang `COMPLETED` tại Primary và `REPLICA` tại Recovery, với SHA-256 khớp. Console ghi nhận `COMPLETED` khoảng 36 giây sau Last modified, bao gồm khoảng thời gian giữa các lần kiểm tra trạng thái. Tệp 69 byte từ kiểm thử ban đầu được chép riêng sang Oregon. [Kết quả kiểm thử CRR](../week02/docs/10-s3-replication.md) · [Ý nghĩa trạng thái replication theo AWS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-status.html).

#### 5.5. AWS Backup

Dùng `LabRole` để chạy một lượt backup theo yêu cầu vào vault `dr-primary-week02-20261217` và sao chép vào `dr-recovery-week02-20261217`. Vòng đời cấu hình một ngày cho bản nguồn và đích. Console từng hết thời gian chờ. Nhóm đã dùng AWS CLI qua Systems Manager để kiểm tra trạng thái job và recovery point.

| Tài nguyên | Backup hoàn tất tại us-east-1 (UTC) | Copy hoàn tất tại us-west-2 (UTC) |
|---|---:|---:|
| EC2 | 06:08:02 | 06:10:31 |
| RDS | 06:35:12.517 | 06:54:29.124 |

Đã xác minh cả hai recovery point tại Oregon. Việc tạo lịch backup định kỳ và restore từ recovery point của AWS Backup nằm ngoài lượt kiểm thử này. [Job, vault và minh chứng](../week02/docs/11-aws-backup.md) · [Sao chép backup liên vùng theo AWS](https://docs.aws.amazon.com/aws-backup/latest/devguide/cross-region-backup.html).

### 6. Diễn tập failover sơ bộ và đo RTO/RPO

#### 6.1. Kịch bản và thời điểm đo

| Mốc UTC ngày 17/12/2026 | Thao tác và kết quả |
|---|---|
| Trước 06:24:16.135 | Ghi marker `Week02Drill` vào MySQL sau khi đã tạo snapshot. Ghi thêm một tệp S3 qua Flask và xác minh bản sao tại Oregon |
| 06:24:16.135 | T0. Dừng dịch vụ Flask Primary và xác nhận HTTP gián đoạn. Gửi lệnh tạo EC2 và khôi phục DB từ các bản sao thủ công tại Oregon |
| Trước 06:49:56.546 | RDS Recovery Available, EC2 Running và đạt 3/3 kiểm tra. Sinh viên dùng Session Manager để cấp lại cấu hình ứng dụng |
| 06:49:56.546 | T1. Recovery trả HTTP OK và đọc được MySQL/S3. Xác minh UUID bản ghi khôi phục và SHA-256 nội dung hai tệp tải xuống |
| 06:51:41 | Kiểm tra Primary sau khi bật lại. `/health` và `/ready` thành công |

[Ảnh T0](../evidence/week02/images/65-drill-t0.png) · [Ảnh T1](../evidence/week02/images/68-drill-t1.png) · [Primary phục vụ lại](../evidence/week02/images/69-primary-restored.png).

#### 6.2. Kết quả đo và đối chiếu mục tiêu Tuần 1

Thời gian khôi phục đo từ T0 đến T1, gồm cả thời gian chờ thao tác và chạy kiểm thử. RPO quan sát của từng kho dữ liệu được tính bằng T0 trừ thời điểm ghi của mẫu mới nhất đã xác minh ở Recovery. [Biên bản diễn tập và dữ liệu đối chiếu](../week02/docs/12-failover.md) · [Định nghĩa mục tiêu RTO/RPO của AWS](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html).

| Chỉ số | Kết quả trong lần diễn tập | Mục tiêu Tuần 1 | Đánh giá |
|---|---:|---:|---|
| Thời gian khôi phục (T1 − T0) | **25 phút 40,411 giây** | ≤ 60 phút | Đạt trong lần thử sơ bộ |
| RPO MySQL theo marker | **1 giờ 58 phút 51,417 giây** | ≤ 30 phút | Vượt mục tiêu. Có bản ghi 04:25:24.717760, thiếu marker ghi sau snapshot |
| RPO S3 theo mẫu tệp | **24,726 giây** | ≤ 30 phút | Đạt với mẫu kiểm thử. Hai tệp .bin tải được và SHA-256 đều khớp |

MySQL khôi phục tới dữ liệu đã có trong snapshot được chọn. Để đánh giá khả năng đạt RPO 30 phút cho MySQL, lần kiểm thử sau cần ghi marker dày hơn và đối chiếu với các điểm khôi phục mới hơn. RPO S3 trong bảng dùng thời điểm ghi của tệp cuối được xác minh. Phép quan sát khoảng 36 giây ở mục 5.4 đo thời gian từ lúc ghi object thử đến lúc thấy `COMPLETED`, với một đối tượng và mục đích đo riêng.

### 7. Minh chứng và đánh giá theo yêu cầu GVHD

| Hạng mục Tuần 2 | Trạng thái | Minh chứng |
|---|---|---|
| Hạ tầng Recovery và DB Subnet Group hai vùng | Đã triển khai, xác minh cấu hình | 02–23 |
| RDS, EC2 và Flask Primary | Đã triển khai, chạy thực tế | 24–44 |
| EC2–RDS–S3 | Đã kiểm thử ghi, đọc và SHA-256 | 44, 64, 68–69 |
| AMI Copy và RDS Snapshot Copy | Đã xác minh Available, dùng để tạo Recovery | 45–48, 65–67 |
| S3 CRR | Đã kiểm thử đối tượng mới | 49–56, 65, 68 |
| AWS Backup | EC2 và RDS có recovery point ở hai vùng | 57–63, 69–70, 72 |
| Failover sơ bộ và RTO/RPO | Đã thực hiện, còn khoảng trống RPO MySQL | 64–69 |
| Quản lý tài nguyên cuối phiên | Sinh viên xác nhận đã dừng tài nguyên đang chạy và chọn End Lab | Xác nhận của sinh viên |
| Nhật ký và quản lý Git | Có nhật ký theo ngày, tổng 8 giờ theo bảng sinh viên cung cấp. Các commit kỹ thuật và ảnh đã lưu trên GitHub | [Worklog](Week02_Worklog.md) · [Mốc cập nhật Git](../week02/README.md#mốc-lưu-tài-liệu) |

Hồ sơ công khai gồm **72 ảnh**. Các ảnh chính của diễn tập có Account ID, Region và thời gian trên Console hoặc đầu ra lệnh. Một số ảnh cấu hình cũ thiếu thời gian chụp hoặc thanh Region. Danh mục ghi rõ trường nào lấy từ giờ sự kiện, giờ tạo tài nguyên hoặc giờ từ lệnh. Các ảnh công khai đã che thông tin đăng nhập, ID phiên và IP quản trị ở những vị trí có liên quan. [Ảnh đầy đủ](../evidence/week02/README.md) · [Giới hạn của từng nhóm ảnh](../evidence/week02/Image_Index.md).

### 8. Chi phí và quản lý tài nguyên

| Mốc | Số liệu quan sát |
|---|---|
| 16/12, trước triển khai | Console Cost and usage hiển thị 0,00 USD cho tháng hiện tại và dự báo |
| 17/12, trong phiên | Console hiển thị 0,06 USD cho tháng hiện tại và dự báo 0,07 USD |
| 17/12, sau diễn tập | Learner Lab hiển thị 0,10/50 USD |

Sau khi hoàn thành diễn tập, sinh viên xác nhận đã dừng các tài nguyên đang chạy phục vụ bài thực hành và chọn **End Lab**. Các bản sao cần cho lần diễn tập tiếp theo được giữ lại. Trạng thái từng EC2 và RDS sau khi kết thúc phiên chưa được đối chiếu qua ảnh Console.

Số 0,10/50 USD là số Learner Lab hiển thị sau diễn tập, trước khi kết thúc phiên. Chi phí cuối kỳ vẫn cần tổng hợp. [Ảnh ngân sách sau diễn tập](../evidence/week02/images/71-lab-budget-after-drill.png).

### 9. Giới hạn đánh giá

- Kết quả dựa trên một lần diễn tập qua Session Manager. T0 mô phỏng ngắt dịch vụ Flask. Route 53 failover và thời gian chuyển DNS chưa được kiểm thử trong Tuần 2.
- Hai tệp S3 và các marker MySQL là mẫu kiểm thử. RPO của MySQL chưa đạt mục tiêu thử nghiệm Tuần 1.
- Các mốc `COMPLETED` của AWS Backup xác nhận job và recovery point tại thời điểm kiểm tra. Nhóm đã khôi phục ứng dụng từ AMI và snapshot thủ công.
- Việc dừng tài nguyên và End Lab được ghi theo xác nhận của sinh viên. Chi phí cuối kỳ còn chờ tổng hợp.

### 10. Khai báo sử dụng AI

Sinh viên triển khai mạng Recovery, xác nhận cấu hình AWS và tham gia kiểm tra ứng dụng. AI hỗ trợ soạn mã, xử lý lỗi, thao tác AWS đã được sinh viên duyệt và tổng hợp minh chứng, báo cáo. Sinh viên chịu trách nhiệm kiểm chứng và giải thích kết quả.

### 11. Công việc theo kế hoạch sau Tuần 2

Các hạng mục tích hợp, CloudWatch, CloudFormation và Route 53 hoặc mô phỏng thuộc Tuần 3. Xem [kế hoạch Tuần 3](../week02/docs/13-week03-plan.md) để biết thứ tự và tiêu chí kiểm thử. Diễn tập tổng thể, tối ưu chi phí, dọn dẹp cuối dự án và video demo thuộc Tuần 4. Hồ sơ hiện tại chốt kết quả kỹ thuật của Tuần 2.

### 12. Hồ sơ kỹ thuật bổ sung

- [Hồ sơ Tuần 2](../week02/README.md) và [nhật ký công việc](Week02_Worklog.md).
- [Mã nguồn Flask và kiểm thử](../week02/app/) và [script cài đặt](../week02/scripts/).
- [Minh chứng AWS](../evidence/week02/README.md) và [biên bản đo RTO/RPO](../week02/docs/12-failover.md).
- [Báo cáo Tuần 1](Week01_Report.md) và [sơ đồ kiến trúc mục tiêu](../architecture/README.md).

### 13. Tài liệu tham khảo

- [AWS Well-Architected Framework về RTO và RPO](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html).
- [AWS S3 về trạng thái sao chép đối tượng](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-status.html).
- [AWS Backup về sao chép bản sao lưu liên vùng](https://docs.aws.amazon.com/aws-backup/latest/devguide/cross-region-backup.html).
