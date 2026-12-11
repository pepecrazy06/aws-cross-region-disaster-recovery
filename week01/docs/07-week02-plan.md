# Kế hoạch tuần 02

**Phạm vi:** Kế hoạch sau khi hoàn thành nền tảng tuần 1; chưa triển khai trong lần cập nhật này.

| Thứ tự | Công việc dự kiến | Tiêu chí kiểm thử |
|---|---|---|
| 1 | DB subnet group và RDS MySQL vùng chính | DB Available, không public; kết nối từ Web SG thành công |
| 2 | EC2 và ứng dụng Flask | HTTP thành công; tạo/đọc bản ghi; tải lên/đọc tệp S3; dùng LabInstanceProfile |
| 3 | AMI copy liên vùng | AMI đích Available; ghi lại thời điểm tạo/copy và kiểm tra khả năng launch |
| 4 | RDS snapshot copy | Snapshot đích Available; xác định điểm dữ liệu và kiểm tra restore thử theo ngân sách |
| 5 | S3 CRR | Versioning cả hai bucket; role hợp lệ; đối tượng mới sao chép; kiểm tra checksum và độ trễ |
| 6 | AWS Backup | Job tạo recovery point và copy nếu hỗ trợ; ghi trạng thái, quyền, thời gian; không tạo role mới |
| 7 | Kiểm tra riêng từng thành phần | Log/ảnh có thời gian, Region, Account ID; commit code thực tế; ghi chi phí và cleanup |

## Điều kiện chuyển tiếp
S3 hai vùng đã bật Versioning và bảo mật cơ bản. Key Pair vùng đích đã tạo. Trước triển khai EC2/DR, hoàn thiện mạng vùng đích và kiểm tra quyền IAM thực thi. Kiểm thử phiên bản đối tượng và CRR ở tuần 2. Nếu thiếu quyền hoặc ngân sách, ghi nhận lỗi và thống nhất phương án với GVHD.

## Ranh giới
Tuần 3 dành cho tích hợp, bảo mật, CloudWatch, CloudFormation và Route 53 hoặc mô phỏng. Tuần 4 dành cho diễn tập đầu cuối, RTO/RPO thực tế, tối ưu chi phí và báo cáo/demo. Không ghi nhận các kết quả tương lai trong báo cáo tuần 1.
