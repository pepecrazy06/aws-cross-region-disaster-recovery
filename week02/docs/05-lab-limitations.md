# 05 — Giới hạn Learner Lab và kiểm soát chi phí

- Khi mở Tag Editor, Console chuyển sang AWS Resource Explorer. Lệnh resource-explorer-2:Search bị từ chối do không có identity-based policy cho phép. Không tạo/sửa IAM role; chuyển sang kiểm tra tags thủ công trên VPC Console.
- Route 53 Resolver DNS Firewall hiển thị Failed to load rule groups trên VPC Details. Chưa xác định nguyên nhân, không kết luận Route 53 failover bị cấm.
- Console đầu phiên hiển thị chi phí tháng và dự báo $0.00; không phải xác nhận chi phí hiện tại sau triển khai hoặc số dư Learner Lab. Cần kiểm tra cuối phiên; chưa có ảnh End Lab tuần 2.
- Không tạo NAT Gateway trong mạng Recovery theo thiết kế. Chưa tạo EC2/RDS trong phiên được ghi nhận.
- Chỉ sử dụng us-east-1/us-west-2; dùng LabRole/LabInstanceProfile khi cần và được phép; không tạo IAM user/role. Kiểm tra giới hạn instance/EBS trước launch.
- Ảnh nguồn được sinh viên cung cấp trong phiên hướng dẫn. Một số thiếu thời gian chụp trực tiếp hoặc thanh Account ID/Region. Cần bổ sung ảnh/CloudTrail với thời gian AWS thực tế. Không suy ra thời gian thao tác từ tên file ảnh.
- Kho công khai: không đưa private key, password, token, access key hoặc log phiên thô lên Git; che định danh đăng nhập và IP quản trị khi công bố nếu cần, giữ bản gốc riêng để đối chiếu.

Minh chứng 01, 13; xem [danh mục](../../evidence/week02/README.md).
