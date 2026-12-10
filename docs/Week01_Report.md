# BÁO CÁO TUẦN 01
## Nghiên cứu, thiết kế kiến trúc và thiết lập nền tảng

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy |
| GVHD | Huỳnh Xuân Phụng |
| Nhóm | Monitoring & Operations |
| Môn học | Điện toán đám mây – HK1 2026–2027, đợt 2 |
| Ngày cập nhật | 10/12/2026 |
| Trạng thái | Dự thảo tiến độ – dừng trước bước tạo VPC dự phòng |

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

CIDR trên là quy hoạch; cần đối chiếu Console trước khi xác nhận. Xem [sơ đồ kiến trúc](../architecture/README.md).

### 6. Kết quả thực tế phiên 1

| Hạng mục | Kết quả |
|---|---|
| VPC vùng chính | dr-primary-vpc; 4 subnet tại us-east-1a/1b; 4 bảng định tuyến và 1 IGW. |
| Bảng định tuyến | Main = Yes; 3 bảng còn lại có liên kết tường minh 1, 1, 2 subnet. Cần bổ sung ảnh quy tắc và CIDR. |
| Internet Gateway | dr-primary-igw, Attached, đủ thẻ. |
| Web SG | SSH TCP 22 từ một IP /32; HTTP TCP 80 từ mọi IPv4; outbound all traffic; đủ thẻ. |
| DB SG | TCP 3306 chỉ từ Web SG; một quy tắc outbound all traffic, còn xác minh đích và thẻ. |
| Learner Lab | End Lab; bộ đếm 00:00; chi phí hiển thị $0/$50, có thể cập nhật chậm. |

### 7. Minh chứng
Ảnh thực tế được lưu riêng để nộp GVHD, không đăng công khai thông tin tài khoản/IP. Một số ảnh cắt khung cần bổ sung Account ID, Region, thời gian, CIDR, quy tắc định tuyến và cấu hình DB SG. Xem [danh mục minh chứng](../evidence/week01/README.md).

### 8. Chi phí và quản lý tài nguyên
Ngày 10/12/2026, ngân sách hiển thị $0/$50. Đã End Lab nhưng chưa xác minh toàn bộ tài nguyên tính phí hai vùng và chưa thực hiện cleanup đầy đủ. Cần xác nhận quy định giữ hạ tầng nền tảng giữa các phiên với GVHD. End Lab không đồng nghĩa với xóa tài nguyên.

### 9. Công việc còn lại và rủi ro
Tạo nền tảng vùng dự phòng; tạo Key Pair us-west-2; kiểm tra IAM; tạo hai S3 bucket, bật và kiểm thử Versioning; rà soát thẻ, chi phí, ảnh và nhật ký. CRR yêu cầu Versioning tại hai bucket và vai trò có quyền/quan hệ tin cậy thích hợp; không tạo vai trò mới trái yêu cầu. AWS Backup và Route 53 cũng cần kiểm tra quyền thực tế.

### 10. Khai báo sử dụng AI
ChatGPT hỗ trợ tổng hợp kiến thức, đề xuất kiến trúc, quy hoạch CIDR, hướng dẫn thao tác, lập mẫu báo cáo/nhật ký, sơ đồ và cập nhật Git. Sinh viên trực tiếp triển khai AWS và chịu trách nhiệm kiểm chứng, giải thích mọi cấu hình. AI không trực tiếp triển khai tài nguyên AWS.

### 11. Kế hoạch tuần 2
Sau khi hoàn thành tuần 1: DB Subnet Group, EC2, RDS, ứng dụng thử nghiệm, AMI Copy, RDS Snapshot Copy, S3 CRR, AWS Backup và kiểm thử từng thành phần.

### 12. Tài liệu tham khảo
- [Các phương án DR trên AWS](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)
- [Điều kiện sao chép S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.html)
- [Tạo RDS instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CreateDBInstance.html)
- [Route 53 failover trong private hosted zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html)

*Đây là bản Markdown tiến độ dùng trên Git, không thay thế bản báo cáo có ảnh minh chứng nộp riêng.*
