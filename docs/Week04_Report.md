# BÁO CÁO TỔNG KẾT TUẦN 04

Khôi phục sau thảm họa liên vùng giữa `us-east-1` và `us-west-2`

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy |
| MSSV | 24110227 |
| GVHD | Huỳnh Xuân Phụng |
| Nhóm | Monitoring & Operations |
| Môn học | Điện toán đám mây – HK1 2026–2027, đợt 2 |
| Thời gian | 26–30/12/2026 theo giờ Việt Nam (UTC+7) |
| Thời lượng ghi nhận | Khoảng 8 giờ, gồm 0,6 giờ đã xác nhận và 7,4 giờ ước tính. Phần chuẩn bị, quay và hoàn thiện video ngày 30/12 ghi 2,15 giờ ước tính |

## 1. Mục tiêu và tiến độ

Em xây dựng và kiểm thử phương án Backup & Restore giữa Virginia và Oregon trên AWS Academy Learner Lab. Mục tiêu của buổi diễn tập cuối là khôi phục ứng dụng trong tối đa 60 phút và giữ RPO MySQL trong 30 phút. Tính toàn vẹn dữ liệu S3 được đối chiếu bằng SHA-256 của tệp thử. [Kế hoạch Tuần 4](../week03/docs/07-week04-plan.md).

| Giai đoạn | Kết quả |
|---|---|
| Tuần 1 | Chuẩn bị mạng Primary, hai bucket S3, key pair Oregon và sơ đồ nền tảng. [Báo cáo Tuần 1](Week01_Report.md) |
| Tuần 2 | Dựng mạng Recovery, triển khai EC2–Flask–RDS–S3, kiểm thử AMI Copy, RDS Snapshot Copy, S3 CRR, AWS Backup và diễn tập sơ bộ. [Báo cáo Tuần 2](Week02_Report.md) |
| Tuần 3 | Kiểm thử CloudWatch `OK → ALARM → OK`, dựng stack Recovery gồm 17 tài nguyên, mô phỏng chuyển hướng qua SSM và đưa RPO MySQL về 5 phút 54,043 giây. [Báo cáo Tuần 3](Week03_Report.md) |
| Tuần 4 | Buổi 1 rà soát hệ thống. Buổi 2 thực hiện diễn tập có T0/T1. Buổi 3 đối chiếu minh chứng, kiểm kê và tổng hợp hồ sơ. Ngày 30/12 quay video demo với lượt đo riêng video-final-03. [Biên bản Buổi 1](../week04/docs/01-preflight.md) · [Biên bản Buổi 2](../week04/docs/02-failover-drill.md) |

## 2. Kiến trúc dùng trong diễn tập Tuần 4

Ứng dụng Flask/Gunicorn ở Primary đọc MySQL và làm việc với S3. Tại Oregon, em bật lại EC2 `dr-recovery-week03-web` đã tạo bằng CloudFormation từ AMI sao chép `ami-0049830209a8f98b8`. Em khôi phục một RDS private mới từ bản sao snapshot của buổi diễn tập và kết nối EC2 Recovery vào RDS đó. Tệp kiểm thử dưới prefix `dr/` được sao chép bằng S3 Cross-Region Replication. Tín hiệu CloudWatch theo dõi Flask Primary, còn việc chuyển điểm kiểm thử thực hiện thủ công qua Session Manager.

```mermaid
flowchart LR
    Op["Kiểm thử qua Session Manager"]
    subgraph E["Primary · us-east-1"]
        P["EC2 Flask"]
        D["RDS MySQL private"]
        S["S3 Primary · dr/"]
        C["CloudWatch AppReady"]
    end
    subgraph W["Recovery · us-west-2"]
        R["EC2 đã tạo từ AMI sao chép"]
        B["Snapshot trước T0"]
        Q["RDS Recovery private"]
        T["S3 Recovery · dr/"]
    end
    Op --> P
    Op --> R
    P --> D
    P --> S
    P --> C
    P -.->|AMI sao chép đã có| R
    D -.->|Snapshot copy| B
    B -->|Restore sau T0| Q
    S -->|CRR| T
    R --> Q
    R --> T
```

Xem thêm [sơ đồ thiết kế ban đầu](../architecture/README.md) và [mẫu CloudFormation đã kiểm thử ở Tuần 3](../week03/cloudformation/recovery.yaml).

## 3. Diễn tập khôi phục và kết quả đo

| Mốc ngày 27/12/2026 (UTC) | Kết quả |
|---|---|
| 07:33:59.766154 | Ghi marker MySQL trước snapshot |
| 07:36:42.933959 | Ghi marker MySQL thứ hai sau khi snapshot nguồn Available |
| 07:38:01.494797 | Snapshot mã hóa `dr-recovery-w04-20261227-073350` Available tại Oregon |
| 07:40:07.546966 | **T0**. Bắt đầu dừng Flask Primary, sau đó xác nhận HTTP bị từ chối kết nối |
| 07:40:08.569842 và 07:40:10.539294 | AWS nhận yêu cầu bật EC2 và restore RDS tại Oregon |
| 07:41:13.780 | CloudWatch chuyển `OK → ALARM` |
| 08:03:46.171178 | **T1**. Flask Recovery đạt kiểm tra HTTP, MySQL đọc và ghi được, tệp S3 khớp SHA-256 |
| 10:24:36 | Sau khi mở lại Lab, Primary báo `/health` OK và `/ready` đọc MySQL, liệt kê S3 thành công |

[Ảnh T0](../evidence/week04/images/08-t0-primary-unavailable.png) · [Ảnh T1](../evidence/week04/images/09-t1-recovery-pass.png) · [Log kiểm thử](../evidence/week04/logs/buoi02/recovery-terminal.log).

| Chỉ số | Kết quả tính lại từ log | Đánh giá |
|---|---:|---|
| RTO (T1 trừ T0) | **1.418,624212 giây**, tức **23 phút 38,624 giây** | Đạt ≤ 60 phút |
| RPO MySQL (T0 trừ giờ ghi marker mới nhất phục hồi được) | **367,780812 giây**, tức **6 phút 7,781 giây** | Đạt ≤ 30 phút |
| RPO S3 trên tệp thử (T0 trừ giờ ghi tệp còn nguyên vẹn ở Recovery) | **367,783938 giây**, tức **6 phút 7,784 giây** | Đạt ≤ 30 phút trong phép thử |

Marker `035f9110-0f7a-4bef-b0ed-bf2212909c17` được khôi phục và dùng để tính RPO. Marker `aaae15f7-4c10-47bc-a244-7d3ea833a79c` ghi sau snapshot nên thiếu ở Recovery. Kết quả là 7 bản ghi Recovery trước lần ghi thử, so với 8 bản ghi Primary trước T0. Marker mới dùng để kiểm tra quyền ghi ở Recovery được xác minh riêng. [JSON kết quả và đối chiếu marker](../evidence/week04/logs/buoi02/measurements.json).

RTO bao gồm thời gian chờ restore RDS, xác thực và kiểm thử thủ công. Tuần 2 đo RTO 25 phút 40,411 giây trong lượt tạo mới EC2 Recovery. Tuần 4 bật lại EC2 từ môi trường Recovery đã có và khôi phục RDS mới. RPO MySQL giảm từ 1 giờ 58 phút 51,417 giây ở Tuần 2 xuống dưới 7 phút ở các phép thử Tuần 3 và 4 với snapshot mới hơn. Đây là kết quả của các điểm khôi phục và mẫu dữ liệu đã chọn.

### Giới hạn của phép thử

- Gián đoạn được mô phỏng ở dịch vụ Flask. T1 đo khả năng phục vụ qua Session Manager trong môi trường Lab. Chuyển DNS tự động qua Route 53 chưa được triển khai.
- RPO S3 là tuổi của một tệp thử tính tại T0. Tệp được kiểm tra và thấy đã sao chép trong vòng 242,116196 giây kể từ khi S3 nguồn xác nhận ghi.
- RDS được khôi phục từ snapshot thủ công liên vùng. Kết quả sao lưu vào vault AWS Backup thuộc phép thử riêng ở Tuần 2.
- Lịch sử alarm của Buổi 2 ghi `OK → ALARM → INSUFFICIENT_DATA`. AWS chấp nhận mẫu `AppReady=1` khi kiểm tra lại Primary. [Lịch sử CloudWatch](../evidence/week04/logs/buoi02/cloudwatch-alarm.log).

### Lượt quay demo ngày 30/12/2026

Trong lượt video-final-03, em dùng EC2 Recovery đã bật sẵn và khôi phục một RDS private mới ở Oregon từ bản sao snapshot của lượt quay. T0 được ghi khi dừng Flask ở Virginia. T1 được ghi khi Flask ở Oregon đọc được marker trước snapshot, ghi được bản ghi mới và xác nhận mã SHA-256 của tệp thử S3 khớp với nguồn. Em kiểm thử qua Session Manager.

| Mốc UTC ngày 30/12/2026 | Thời gian |
|---|---|
| Marker MySQL được phục hồi | 09:29:44.237528 |
| S3 nguồn xác nhận ghi tệp thử | 09:29:45.814101 |
| T0 | 09:33:52.068837 |
| T1 | 09:45:34.176151 |

| Chỉ số của video-final-03 | Kết quả | Mục tiêu |
|---|---:|---|
| RTO | **11 phút 42,107 giây** | Đạt ≤ 60 phút |
| RPO MySQL | **4 phút 7,831 giây** | Đạt ≤ 30 phút |
| RPO S3 trên tệp thử | **4 phút 6,255 giây** | Đạt ≤ 30 phút trong phép thử |

Buổi 2 ngày 27/12 bật EC2 Recovery sau T0. Trong lượt quay ngày 30/12, EC2 Recovery đã chạy trước T0. Mỗi số RTO phản ánh thời gian khôi phục theo điều kiện của lượt đo tương ứng. Mỗi số RPO phản ánh mốc dữ liệu khôi phục được trong lượt đó. Hai lượt đo được đánh giá riêng theo mục tiêu RTO/RPO.

## 4. Tối ưu chi phí và dọn dẹp tài nguyên

Em kiểm kê tài nguyên ở Virginia và Oregon, chỉ bật EC2 và RDS cần cho kiểm thử, rồi dừng các máy đã sử dụng khi kết thúc buổi để hạn chế chi phí vận hành. Em giữ AMI, snapshot, stack CloudFormation và dữ liệu S3 phục vụ khôi phục và đối chiếu.

Cuối Buổi 2 ngày 27/12, đã xác minh 3 EC2 và 4 RDS ở trạng thái dừng trước khi End Lab. Hệ thống báo `Terminated`, đồng hồ `00:00`, mức đã dùng **5,8/50 USD**. [Ảnh sau End Lab](../evidence/week04/images/10-buoi02-lab-terminated.png) · [Log kiểm tra dừng RDS](../evidence/week04/logs/buoi02/rds-stop-verification.log).

| Phạm vi kiểm kê ngày 28/12, 04:26 UTC | Trạng thái sau khi mở lại Lab |
|---|---|
| Virginia · `us-east-1` | EC2 `dr-primary-web` Running. RDS `dr-primary-db` Stopped |
| Oregon · `us-west-2` | EC2 `dr-recovery-web` và `dr-recovery-week03-web` Stopped. RDS `dr-recovery-db` Available. RDS `dr-recovery-week03-db` và `dr-recovery-week04-073350` Stopped |
| Bản sao phục hồi | AMI Oregon Available. Hai snapshot Tuần 4 Available và mã hóa |
| Stack và S3 | Stack Oregon `dr-recovery-week03` còn `CREATE_COMPLETE`. Mỗi bucket có 4 đối tượng hiện hành dưới `dr/` tại lúc kiểm tra |
| Learner Lab | Ready, hiển thị **6,0/50 USD** tại khoảng 11:27 UTC+7 ngày 28/12 |

Các mốc ngân sách là số hệ thống hiển thị tại thời điểm quan sát. [Ảnh kiểm kê](../evidence/week04/images/11-buoi03-resource-review.png) · [Ảnh ngân sách lúc mở Lab](../evidence/week04/images/12-buoi03-lab-budget.png).

Cuối Buổi 3, đã dừng EC2 `dr-primary-web` và RDS `dr-recovery-db` theo yêu cầu của sinh viên. Đến 04:42:54 UTC ngày 28/12, Console đã báo EC2 `Stopped` và RDS `Stopped temporarily`. Sau đó đã End Lab và xác nhận `Terminated`, đồng hồ `00:00`, mức dùng **6,0/50 USD** lúc 04:43:22 UTC. AMI, snapshot, stack và dữ liệu S3 được giữ. [Ảnh sau End Lab Buổi 3](../evidence/week04/images/13-buoi03-lab-terminated.png).

Sau lượt quay ngày 30/12, Learner Lab báo kết thúc thành công, đèn AWS đỏ và đồng hồ về 00:00. Tại thời điểm chụp, mức sử dụng hiển thị **7,6/50 USD**. [Ảnh sau End Lab của lượt quay](../evidence/week04/images/14-video-final-03-after-end-lab.png).

## 5. Minh chứng, worklog và bàn giao

| Hạng mục theo góp ý GVHD | Đối chiếu |
|---|---|
| T0/T1, RTO và RPO | Có ảnh, log terminal và JSON đủ mốc UTC để tính lại |
| Kiểm nghiệm dữ liệu | Có đối chiếu 2 marker MySQL, lần ghi thử tại Recovery và SHA-256 của tệp S3 |
| Tối ưu chi phí và dọn dẹp tài nguyên | Có kết quả kiểm kê hai vùng, log xác minh dừng tài nguyên và ảnh End Lab, gồm ảnh ghi nhận mức dùng 7,6/50 USD sau lượt quay ngày 30/12 |
| Nhật ký ngày và Git | Có worklog 26–30/12, ghi rõ thời lượng đã xác nhận và thời lượng ước tính |
| Video demo tối đa 10 phút | Đã hoàn thành, dài **7 phút 31 giây**. [Xem video trên Google Drive](https://drive.google.com/file/d/1nDzNdN2-utvcuRKuT1X4HLNsYDFfJRKr/view?usp=drive_link) |

Danh mục có 13 ảnh từ ba buổi thực hành và một ảnh sau End Lab của lượt quay. Ảnh terminal Buổi 2 chứng minh mốc UTC và kết quả ứng dụng. Bảng cuối video hiển thị T0, T1 và ba chỉ số của lượt video-final-03. [Danh mục 14 ảnh và log](../evidence/week04/README.md) · [Worklog](Week04_Worklog.md) · [Commit hồ sơ Buổi 2](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/ca44e95b49fc4449f54bdf02df900986fcbbcc4f).

## 6. Kết luận và khai báo AI

Phương án Backup & Restore khôi phục thành công Flask ở Oregon trong **23 phút 38,624 giây**. Phép thử MySQL có **RPO 6 phút 7,781 giây**, đạt mục tiêu 30 phút. Kết quả nhất quán với dữ liệu phục hồi tới thời điểm snapshot, thể hiện qua marker có mặt và marker bị thiếu.

AI hỗ trợ thao tác AWS trong phạm vi được sinh viên cho phép, chuẩn bị script demo, đối chiếu kết quả đo và soạn hồ sơ. Em trực tiếp thao tác trong lượt quay video, kiểm tra kết quả và trình bày bài demo.
