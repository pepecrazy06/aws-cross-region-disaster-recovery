# Biên bản triển khai nền tảng

**Ngày thực hành:** 10/12/2026  
**Region:** us-east-1  
**Phương thức:** AWS Management Console trên AWS Learner Lab.  
**Người thực hiện:** Thái Nhựt Huy.

| Nhóm việc | Kết quả ghi nhận từ ảnh Console | Minh chứng |
|---|---|---|
| VPC | dr-primary-vpc, 10.10.0.0/16, DNS support/hostnames bật | 01–02, ảnh VPC Tags ban đầu |
| Subnet | 4 subnet /24, 2 public và 2 private tại us-east-1a/1b | 03, 11–14 |
| Định tuyến | Public có route 0.0.0.0/0 tới IGW; 2 private và main chỉ có local | 04–07, 19–22 |
| Internet Gateway | dr-primary-igw Attached | 08, ảnh IGW ban đầu |
| Web SG | SSH 22 từ IP /32; HTTP 80 từ mọi IPv4; outbound all | 09, 17, ảnh inbound/tags ban đầu |
| DB SG | TCP 3306 từ Web SG; outbound all; đã đối chiếu thẻ | 10, 16, 18, ảnh inbound ban đầu |
| IAM | LabRole, 7 policies, LabInstanceProfile ARN; không tạo role mới | 23–25 |
| Chi phí | Phiên đầu $0/$50; lần mở lại Console $0.00 tháng hiện tại | 15, ảnh ngân sách ban đầu |

Số ảnh ở cột minh chứng tham chiếu [Image Index](../../evidence/week01/Image_Index.md); ảnh ban đầu và ảnh bổ sung lưu trong hồ sơ riêng. Đây là đối chiếu cấu hình qua ảnh, chưa có kiểm thử lưu lượng ứng dụng.

## Kết quả rà soát
12 tài nguyên mạng được đối chiếu, không tính tài nguyên mặc định tự sinh. Danh mục chi tiết: [Resource Inventory](../../docs/Resource_Inventory.md). Đã quan sát hạ tầng vẫn tồn tại sau khi Start Lab lại. Đã đối chiếu 32 sự kiện mạng CloudTrail ngày 10/12/2026, từ 13:49:24 đến 14:46:08 (UTC+7); xem [bảng sự kiện](05-cloudtrail-review.md).

## Phạm vi đánh giá
Biên bản chỉ ghi nhận hạ tầng vùng chính và IAM. Các cấu hình trong kiến trúc mục tiêu không được tính là đã triển khai. Ngày 11/12/2026 chỉ xuất Event history và cập nhật hồ sơ, không triển khai thêm tài nguyên.
