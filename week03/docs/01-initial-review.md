# 01 — Khảo sát đầu phiên và kiểm tra metric CloudWatch

Ngày thực hành 21/12/2026 theo giờ Việt Nam (UTC+7). Các lệnh xác minh chạy trên EC2 Primary qua AWS Systems Manager và AWS CLI. Account ID quan sát là 156751526436. Mốc đầu ra UTC thuộc ngày 20/12/2026, tương ứng sau 00:34 ngày 21/12 tại Việt Nam.

## 1. Chi phí đầu phiên

- Learner Lab hiển thị `Used $3.2 of $50`, trạng thái Ready ([ảnh 01](../../evidence/week03/images/01-lab-budget.png)).
- Console Home hiển thị chi phí tháng hiện tại 3,25 USD ([ảnh 02](../../evidence/week03/images/02-console-cost.png)). Đây là số quan sát đầu phiên, có thể cập nhật trễ.

## 2. Trạng thái tài nguyên theo Region

| Tài nguyên | us-east-1 (Primary) | us-west-2 (Recovery) |
|---|---|---|
| EC2 | dr-primary-web, i-0f968ef4505a5d3a5, t3.micro, running | dr-recovery-web, i-0ef99c61d1a74e7cb, t3.micro, stopped |
| RDS | dr-primary-db, db.t3.micro, available, PubliclyAccessible=False | dr-recovery-db, db.t3.micro, available, PubliclyAccessible=False |
| AMI thủ công | ami-0a3d2435af8af5f92, available | ami-0049830209a8f98b8, available |
| RDS snapshot thủ công | dr-primary-db-20261217, available, mã hóa | dr-recovery-db-20261217, available, mã hóa |
| S3 Versioning | Enabled | Enabled |
| AWS Backup vault | 1 recovery point, loại EC2, EXPIRED | 1 recovery point, loại EC2, EXPIRED |

[Ảnh EC2 Primary](../../evidence/week03/images/03-ec2-primary-running.png) · [CLI Primary lúc 17:34:01 UTC](../../evidence/week03/images/04-inventory-east.png) · [CLI Recovery lúc 17:34:12 UTC](../../evidence/week03/images/05-inventory-west.png).

Kiểm tra vault lúc 17:34:32 UTC cho thấy không có recovery point RDS trong danh sách hiện tại và recovery point EC2 ở mỗi vault đã hết hạn. AMI và snapshot thủ công vẫn Available, có thể được kiểm tra và chọn làm nguồn cho lần thử sau. CRR `dr-primary-to-oregon` vẫn Enabled. Cả hai bucket có ba đối tượng thử dưới prefix `dr/`, với tên và kích thước trùng khớp. Chưa tải và băm lại nội dung trong phiên này. [Ảnh 06](../../evidence/week03/images/06-backup-s3-health.png).

## 3. Rà soát bảo mật và ứng dụng

Kiểm tra lúc 17:34:57 UTC cho thấy DB SG hai vùng chỉ có quyền inbound TCP 3306 từ một Security Group. Hai RDS có PubliclyAccessible=False. S3 Block Public Access gồm bốn giá trị True ở cả hai bucket. [Ảnh 07](../../evidence/week03/images/07-security-review.png).

Flask Primary hiển thị systemd ở trạng thái `activating`, yêu cầu HTTP `/health` tại 127.0.0.1:8000 bị từ chối kết nối. Chưa khôi phục cấu hình hoặc nhập lại mật khẩu trong phiên này. Tiếp tục kiểm tra service và chế độ resume khi cần.

## 4. CloudWatch

Đọc metric mặc định ở Primary lúc 17:36:21 UTC, khoảng 30 phút gần nhất với chu kỳ 300 giây. [Ảnh 08](../../evidence/week03/images/08-cloudwatch-readonly.png).

| Metric | Kết quả quan sát |
|---|---|
| AWS/EC2 CPUUtilization | 17:26 UTC khoảng 1,14%, 17:31 UTC khoảng 10,15% |
| AWS/RDS DatabaseConnections | 0 ở ba điểm 17:21, 17:26 và 17:31 UTC |

AWS CLI trả về datapoint thực tế. Các metric này xác nhận đọc được CloudWatch. Chưa gửi custom metric, chưa tạo alarm hoặc log group. Kiểm thử giám sát Flask là mục tiếp theo.

### Kiểm tra bổ sung cấu hình giám sát

Lúc 17:39:00 UTC, AWS CLI trả về kết quả kiểm tra hai Region.

| Hạng mục | us-east-1 | us-west-2 |
|---|---:|---:|
| Metric alarms | 0 | 0 |
| Composite alarms | 0 | 0 |
| CloudWatch Logs log groups | 3 | 0 |

Lần truy vấn lúc 17:39:10 UTC không tìm thấy log group tại Primary có tên chứa `dr-`, `DisasterRecovery` hoặc `/flask`. Chưa xác minh mục đích của ba log group hiện có. Kiểm tra systemd cho thấy Flask `ActiveState=activating`, `SubState=auto-restart`, `Result=resources`. Tệp cấu hình tạm `/run/dr.env` thiếu hoặc rỗng theo kiểm tra `test -s`. Ngày mai ưu tiên dùng chế độ resume để cấp lại cấu hình và kiểm tra HTTP trước khi tạo alarm. [Ảnh 09](../../evidence/week03/images/09-cloudwatch-baseline.png).

## 5. Bàn giao phiên tiếp theo

- Kiểm tra service Flask, dùng cấu hình `resume` và nhập mật khẩu trực tiếp nếu cần, rồi kiểm thử tích hợp.
- Tiếp tục CloudWatch với tín hiệu `/health` hoặc `/ready` và thử alarm theo kế hoạch.
- CloudFormation, Route 53 và phép đo RPO MySQL mới tiếp tục theo lịch ba buổi.
- Sau khi kết thúc rà soát, kiểm tra lại tài nguyên, dừng các máy theo xác nhận và kết thúc Lab. Xem trạng thái cuối phiên ở mục 6.
- AI hỗ trợ thao tác đọc AWS, lưu minh chứng và ghi biên bản. Sinh viên theo dõi, quyết định phạm vi buổi làm việc và chịu trách nhiệm kiểm chứng kết quả.

## 6. Rà soát lần cuối trước khi kết thúc Lab

Kiểm tra bổ sung lúc 17:41:44 UTC ngày 20/12/2026 (00:41:44 ngày 21/12 theo giờ Việt Nam). Mỗi Region có một EBS volume 8 GiB, trạng thái in-use, 0 NAT Gateway ở trạng thái pending/available và 0 Elastic IP. AMI và RDS snapshot thủ công hai vùng vẫn Available. EC2 Recovery stopped. EC2 Primary running và hai RDS available. [Ảnh 10](../../evidence/week03/images/10-final-resource-check.png).

Learner Lab vẫn Ready, hiển thị 3,2/50 USD khi kiểm tra lại. [Ảnh 11](../../evidence/week03/images/11-lab-budget-recheck.png). Phiên rà soát chỉ đọc, chưa dừng EC2 Primary và hai RDS, chưa End Lab. Sinh viên có thể kết thúc phiên sau khi chủ động quản lý tài nguyên đang chạy. Giữ AMI, snapshot và S3 để tiếp tục Tuần 3.

### Dừng tài nguyên theo xác nhận của sinh viên

Sinh viên yêu cầu dừng các tài nguyên tính phí đang chạy. Đã gửi yêu cầu Stop temporarily cho hai RDS, chọn dừng thông thường EC2 Primary. Console báo hai RDS đang Stopping ([Primary](../../evidence/week03/images/12-rds-primary-stopping.png), [Recovery](../../evidence/week03/images/13-rds-recovery-stopping.png)). Kiểm tra lại EC2 xác nhận cả [Primary](../../evidence/week03/images/14-ec2-primary-stopped.png) và [Recovery](../../evidence/week03/images/15-ec2-recovery-stopped.png) ở trạng thái Stopped. Giữ dữ liệu và các bản sao phục vụ buổi sau.

Sinh viên xác nhận đã thực hiện End Lab sau khi các yêu cầu dừng được AWS tiếp nhận. Trạng thái cuối cùng của hai RDS sau End Lab chưa được đối chiếu qua Console. Khi mở lại Lab, kiểm tra lại trạng thái hai DB và chỉ khởi động các tài nguyên cần thiết. Ngân sách gần nhất quan sát trước End Lab là 3,2/50 USD.
