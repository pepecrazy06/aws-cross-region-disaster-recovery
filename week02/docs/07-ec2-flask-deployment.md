# 07 — Kiểm thử Primary ngày 17/12/2026

## Hạ tầng và truy cập

Khi tiếp tục phiên, EC2 đã có một instance dr-primary-web đang chạy, 3/3 status checks đạt. Không launch thêm. [Ảnh 41](../../evidence/week02/images/41-ec2-summary.png) ghi nhận Amazon Linux 2023, t3.micro, dr-primary-vpc, public1 ở us-east-1a, LabRole, IMDSv2 Required và launch time 11:01:59 GMT+7. AWS CLI xác nhận một ổ gp3 8 GiB được mã hóa với năm thẻ.

Nguồn SSH cũ không khớp mạng hiện tại. Sau [lần thay đầu](../../evidence/week02/images/42-web-sg-update.png) vẫn timeout. Đã kiểm tra lại IP đầu ra và [thay đúng một /32](../../evidence/week02/images/43-web-sg-current.png), giữ nguyên HTTP. Khóa tải trước đó bị từ chối. Kết nối thành công bằng PEM phiên Lab hiện tại. Không đưa khóa vào Git.

## Triển khai

Chuyển mã từ Git lên EC2 qua SCP. Khắc phục CRLF trong shell script rồi cài Python 3.11 và Gunicorn. Bật dr.service, chỉ lắng nghe 127.0.0.1:8000. Trình duyệt dùng SSH tunnel qua cổng 18080 trên máy sinh viên. Không công khai chức năng ghi qua cổng 80.

Sinh viên nhập mật khẩu qua SSH. Script bootstrap kiểm tra TLS và hostname RDS, khởi tạo drdb.markers và drapp với SELECT, INSERT trên bảng này. File /run/dr.env thuộc root, mode 600 trên tmpfs. Sau reboot hoặc restore, cấp lại thông tin bằng chế độ resume theo [hướng dẫn](../app/README.md). Không lưu mật khẩu vào AMI.

## Kết quả thực nghiệm

| Kiểm thử | Quan sát |
|---|---|
| 04:25:03 UTC | /health trả ok tại us-east-1, /ready trả mysql=read và s3=list. Danh mục ban đầu trống |
| Upload S3 | dr/50e020ff-c277-4e03-92d5-8e08c1364943.bin, UTC ứng dụng 04:25:24.514429, S3 LastModified 04:25:25, AES256 |
| MySQL | UUID 485d86c2-1fd9-446e-a3e5-75ba907afcf0 lúc 04:25:24.717760 UTC, ghi chú chứa UUID tệp |
| Tải xuống | SHA-256 nguồn và đích cùng bằng `d388de051c209d23f4a2764bffab21f9c9c4d30df816f90a006f861a89b52a3e` |
| [Ảnh 44](../../evidence/week02/images/44-flask-primary.jpg) | Chrome hiển thị một hàng MySQL và một object lúc 04:26:02 UTC |

Hai bucket bật Versioning. GetBucketReplication trả ReplicationConfigurationNotFoundError tại nguồn. Object trên được ghi trước CRR. Cần dùng object mới để kiểm tra sao chép khi có rule. Chưa có RTO/RPO hoặc kết quả kiểm thử Recovery.
