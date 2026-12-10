# Khôi phục sau thảm họa liên vùng trên AWS

**Sinh viên:** Thái Nhựt Huy  
**Giảng viên hướng dẫn:** Huỳnh Xuân Phụng  
**Nhóm:** Monitoring & Operations (Giám sát và vận hành)  
**Môn học:** Điện toán đám mây – HK1 2026–2027

## Mục tiêu
Thiết kế và kiểm thử chiến lược sao lưu và khôi phục (Backup & Restore) giữa us-east-1 và us-west-2 trên AWS Learner Lab; đo RTO và RPO thực tế trong buổi diễn tập cuối dự án.

## Tiến độ tuần 01 (10/12/2026)
- Đã tạo VPC và nền tảng mạng vùng chính, nhóm bảo mật máy chủ web và cơ sở dữ liệu. Cần kiểm tra bổ sung thẻ và đích của quy tắc lưu lượng ra của DB SG, cùng một số minh chứng mạng.
- Chưa tạo VPC dự phòng, hai bucket S3, cặp khóa vùng Tây và chưa xác minh IAM.
- Đã kết thúc phiên Lab; ngân sách hiển thị đã dùng 0 USD trên 50 USD (có thể cập nhật trễ).
- Sơ đồ là kiến trúc mục tiêu đề xuất, không phải hệ thống đã triển khai đầy đủ.

## Kế hoạch bốn tuần
1. Nghiên cứu, thiết kế kiến trúc, thiết lập nền tảng, gắn thẻ.
2. Triển khai ứng dụng EC2/RDS, sao chép AMI và snapshot, S3 CRR, AWS Backup và kiểm thử từng thành phần.
3. Tích hợp, bảo mật, CloudWatch, CloudFormation, Route 53 hoặc mô phỏng chuyển đổi dự phòng.
4. Diễn tập khôi phục, đo RTO/RPO thực tế, quản lý chi phí, dọn dẹp, báo cáo tổng kết và trình diễn.

## Tài liệu
- [Báo cáo tiến độ tuần 01](docs/Week01_Report.md)
- [Nhật ký công việc tuần 01](docs/Week01_Worklog.md)
- [Danh mục tài nguyên](docs/Resource_Inventory.md)
- [Danh sách việc cần hoàn thiện](docs/Before_Submission.md)
- [Kiến trúc hệ thống](architecture/README.md) – [Tệp Draw.io](architecture/DR_Architecture.drawio)
- [Danh mục minh chứng](evidence/week01/README.md)

## Khai báo sử dụng AI
AI hỗ trợ nghiên cứu, thiết kế, hướng dẫn cấu hình, soạn tài liệu và cập nhật Git. Sinh viên chịu trách nhiệm trực tiếp triển khai và kiểm chứng trên AWS.

Kho hiện công khai: ảnh Console gốc, thông tin tài khoản, địa chỉ IP cá nhân, mã tài nguyên thực tế, thông tin xác thực và khóa riêng không được công khai. Bản hồ sơ đầy đủ được lưu riêng để nộp giảng viên.
