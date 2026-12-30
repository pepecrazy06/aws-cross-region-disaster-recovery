# Khôi phục sau thảm họa liên vùng trên AWS

**Sinh viên:** Thái Nhựt Huy  
**Giảng viên hướng dẫn:** Huỳnh Xuân Phụng  
**Nhóm:** Monitoring & Operations (Giám sát và vận hành)  
**Môn học:** Điện toán đám mây – HK1 2026–2027

## Mục tiêu
Thiết kế và kiểm thử chiến lược sao lưu và khôi phục (Backup & Restore) giữa us-east-1 và us-west-2 trên AWS Learner Lab; đo RTO và RPO thực tế trong buổi diễn tập cuối dự án.

## Tiến độ tuần 01 (10–11/12/2026)
- Thiết lập VPC tại us-east-1 với 4 subnet trên 2 Availability Zone, 4 bảng định tuyến, 1 Internet Gateway và 2 Security Group.
- Kiểm tra CIDR, định tuyến, quy tắc truy cập và thẻ của 12 tài nguyên nền tảng.
- Xác nhận LabRole, LabInstanceProfile và danh sách chính sách IAM có sẵn.
- Kiểm tra lại cấu hình sau khi khởi động Learner Lab. Ngân sách phiên đầu hiển thị $0/$50; chi phí tháng hiện tại trên Console hiển thị $0.00.
- Kết quả trên phản ánh phạm vi đã kiểm chứng tại thời điểm cập nhật, không phải toàn bộ hệ thống DR.

- Đối chiếu CloudTrail ngày 10/12: 32 sự kiện mạng liên quan dự án (31 API qua phiên sinh viên, 1 sự kiện tự động của AWS), không có mã lỗi trong nhóm này. [Biên bản CloudTrail](week01/docs/05-cloudtrail-review.md).

- Hai General Purpose Bucket được tạo ngày 11/12/2026: vùng chính us-east-1 lúc 13:25:28 và vùng dự phòng us-west-2 lúc 13:28:21 (UTC+7 theo Console). Cả hai bật Versioning, SSE-S3, Block all public access, có đủ 5 thẻ Name, Project=DisasterRecovery, Owner=ThaiNhutHuy, Environment=Lab, Role tương ứng Primary/Recovery. Chưa cấu hình CRR hoặc kiểm thử phiên bản đối tượng.
- Kiểm tra EC2 hai vùng trước khi tạo S3: không có instance, volume, snapshot, Elastic IP, load balancer hoặc Auto Scaling Group. Ngân sách hiển thị $0/$50.

- Ngày 11/12/2026 lúc 13:38 GMT+7, tạo thành công RSA Key Pair dr-recovery-key tại us-west-2. Đã lưu đủ 5 thẻ Name, Project, Owner, Environment, Role theo xác nhận của sinh viên. Khóa riêng lưu trên máy sinh viên, không đưa vào Git hoặc báo cáo.
- Sau khi tạo S3 và Key Pair, Console Cost and Usage hiển thị chi phí tháng hiện tại và dự báo cuối tháng $0.00; Learner Lab hiển thị Used $0 of $50. End Lab thành công, biểu tượng đỏ và timer 00:00. Số liệu có thể cập nhật trễ; End Lab không xác nhận xóa tài nguyên. RDS/NAT/endpoints chưa được rà soát đầy đủ.

## Tiến độ tuần 02 (16–17/12/2026)
- Hoàn thiện hạ tầng mạng Recovery: VPC, 4 subnet, route tables, IGW, Web/DB SG; tạo DB Subnet Group hai Region.
- Xác minh Primary DB SG, hai S3 bucket và Key Pair Recovery; ghi nhận lỗi quyền Resource Explorer và rà soát tags thủ công.
- Đã tạo [RDS MySQL Primary](week02/docs/06-rds-deployment.md). Ngày 17/12, [kiểm thử Flask trên EC2 với RDS và S3](week02/docs/07-ec2-flask-deployment.md) thành công. [AMI và snapshot RDS](week02/docs/08-cross-region-copies.md) đã sẵn sàng ở Oregon. [S3 CRR](week02/docs/10-s3-replication.md) đã kiểm thử thành công. [Đã đo thời gian khôi phục và đối chiếu dữ liệu trong diễn tập sơ bộ](week02/docs/12-failover.md).
- Diễn tập sơ bộ qua Session Manager ghi nhận thời gian khôi phục 25 phút 40,411 giây. RPO trên mẫu MySQL là 1 giờ 58 phút 51,417 giây, vượt mục tiêu 30 phút. RPO trên mẫu S3 là 24,726 giây.
- [Mã Flask và kiểm thử](week02/app/) · [Script triển khai](week02/scripts/) · [AWS Backup](week02/docs/11-aws-backup.md) · [Diễn tập và cách đo](week02/docs/12-failover.md).
- [Hồ sơ tuần 02](week02/README.md) · [Báo cáo Tuần 2](docs/Week02_Report.md) · [Worklog](docs/Week02_Worklog.md) · [72 ảnh minh chứng](evidence/week02/README.md).

## Tiến độ tuần 03 (21–22/12/2026)

- Rà soát tài nguyên, bản sao và bảo mật hai Region, đọc metric mặc định của EC2 và RDS Primary từ CloudWatch.
- Kiểm thử tích hợp Flask, MySQL và S3 hai vùng. Triển khai CloudWatch AppReady, log và alarm; xác minh chu trình OK → ALARM → OK.
- Tạo/copy hai snapshot RDS mới, ghi marker mỗi khoảng 5 phút. Dựng môi trường Recovery mới tại Oregon bằng CloudFormation, stack CREATE_COMPLETE và kiểm thử ứng dụng thành công. Mô phỏng chuyển đầu truy cập qua SSM và quay về Primary.
- **RPO MySQL đo lại 5 phút 54,043 giây, đạt mục tiêu 30 phút, giảm khoảng 95,04% so với Tuần 2.**
- Xác minh cả 3 EC2 Stopped, 3 RDS Stopped temporarily; sinh viên xác nhận End Lab. Giữ bản sao và stack phục vụ Tuần 4. Ngân sách Learner Lab quan sát cuối phiên 4/50 USD.
- Worklog ghi 8,0 giờ theo xác nhận của sinh viên, gồm 2,0 giờ thực hành ngày 21/12 và 6,0 giờ nghiên cứu, phân tích, đối chiếu hồ sơ ngày 22/12.
- [Hồ sơ Tuần 3](week03/README.md) · [Báo cáo Tuần 3](docs/Week03_Report.md) · [Worklog](docs/Week03_Worklog.md) · [76 ảnh minh chứng](evidence/week03/README.md) · [Kế hoạch Tuần 4](week03/docs/07-week04-plan.md).

## Tiến độ Tuần 4 (26–30/12/2026)

- Buổi 1 đã rà soát hạ tầng và bản sao hai vùng. Kiểm thử Primary đọc được 6 bản ghi MySQL, xác minh SHA-256 của 2 tệp S3 ở cả hai vùng và thấy CloudWatch Alarm về OK.
- Buổi 2 đã diễn tập gián đoạn Flask ở Virginia và khôi phục ở Oregon. **RTO 23 phút 38,624 giây**, **RPO MySQL 6 phút 7,781 giây** và **RPO trên tệp thử S3 6 phút 7,784 giây**, đều đạt mục tiêu. Recovery đọc và ghi được MySQL, tệp S3 khớp SHA-256.
- Đã xác minh 3 EC2 và 4 RDS dừng trước khi End Lab ở Buổi 2. Learner Lab báo `Terminated`, hiển thị 5,8/50 USD.
- Buổi 3 đã đối chiếu log và ảnh, kiểm kê hai vùng và tổng hợp báo cáo. EC2 Primary và RDS Recovery Tuần 2 đã dừng trước khi End Lab. Mức hiển thị sau End Lab là 6,0/50 USD.
- Ngày 30/12 đã quay lượt `video-final-03` với EC2 Recovery chạy trước T0. Trong Buổi 2 ngày 27/12, EC2 Recovery được bật sau T0. Báo cáo ghi kết quả RTO/RPO theo điều kiện của từng lượt.
- [Biên bản Buổi 1](week04/docs/01-preflight.md) · [Biên bản Buổi 2](week04/docs/02-failover-drill.md) · [Báo cáo tổng kết và link video demo](docs/Week04_Report.md) · [Worklog Tuần 4](docs/Week04_Worklog.md) · [14 ảnh minh chứng và log](evidence/week04/README.md).

## Kế hoạch bốn tuần
1. Nghiên cứu, thiết kế kiến trúc, thiết lập nền tảng, gắn thẻ.
2. Triển khai ứng dụng EC2/RDS, sao chép AMI và snapshot, S3 CRR, AWS Backup và kiểm thử từng thành phần.
3. Tích hợp, bảo mật, CloudWatch, CloudFormation, Route 53 hoặc mô phỏng chuyển đổi dự phòng.
4. Diễn tập khôi phục, đo RTO/RPO thực tế, quản lý chi phí, dọn dẹp, báo cáo tổng kết và trình diễn.

## Tài liệu
- [Hồ sơ tuần 01](week01/README.md) — nghiên cứu, thiết kế, biên bản triển khai, kiểm tra cấu hình và kế hoạch chuyển tiếp.
- [Báo cáo tiến độ tuần 01](docs/Week01_Report.md)
- [Nhật ký công việc tuần 01](docs/Week01_Worklog.md)
- [Danh mục tài nguyên](docs/Resource_Inventory.md)
- [Danh sách việc cần hoàn thiện](docs/Before_Submission.md)
- [Kiến trúc hệ thống](architecture/README.md) – [Tệp Draw.io](architecture/DR_Architecture.drawio)
- [Danh mục minh chứng](evidence/week01/README.md)

## Khai báo sử dụng AI
AI hỗ trợ nghiên cứu, thiết kế, hướng dẫn cấu hình, soạn tài liệu và cập nhật Git. Tuần 2 và 3, AI hỗ trợ thao tác AWS, tạo script/template, kiểm thử theo yêu cầu của sinh viên và tổng hợp minh chứng. Sinh viên giữ thông tin xác thực, xác nhận phạm vi, kiểm chứng và giải thích kết quả.

Ảnh minh chứng tuần 1 được lưu trong [evidence/week01/images](evidence/week01/images). Kho công khai; không đưa khóa riêng, thông tin xác thực hoặc dữ liệu phiên CloudTrail thô lên Git.
