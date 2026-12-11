# Bảng kiểm tra nền tảng tuần 1

PASS-CFG: cấu hình quan sát trên ảnh phù hợp tiêu chí; không phải kiểm thử kết nối hoặc chạy ứng dụng. NOT VERIFIED: chưa có bằng chứng đủ.

| ID | Kiểm tra | Tiêu chí | Kết quả | Nguồn |
|---|---|---|---|---|
| W1-01 | VPC | CIDR 10.10.0.0/16; DNS bật | PASS-CFG | 01 |
| W1-02 | Subnet | 4 CIDR /24 không trùng nhau, thuộc VPC | PASS-CFG | 03 |
| W1-03 | AZ | 2 AZ, mỗi AZ có public/private | PASS-CFG | 02–03 |
| W1-04 | Public routing | 2 subnet dùng route IGW, Active | PASS-CFG | 02, 06 |
| W1-05 | Private routing | Chỉ có route local | PASS-CFG | 04–05 |
| W1-06 | Main route | Chỉ local | PASS-CFG | 07 |
| W1-07 | IGW | Attached vào VPC dự án | PASS-CFG | 08 |
| W1-08 | Web SG | TCP 22 từ IP /32, 80 từ mọi IPv4, outbound all | PASS-CFG | 09, 17 và ảnh ban đầu |
| W1-09 | DB SG | TCP 3306 từ Web SG, outbound all | PASS-CFG | 10, 16 và ảnh ban đầu |
| W1-10 | Tags | Project/Owner trên 12 tài nguyên đã liệt kê | PASS-CFG | 11–14, 18–22 và ảnh ban đầu |
| W1-11 | LabRole | Role có sẵn, danh sách permissions | PASS-CFG | 23–24 |
| W1-12 | Instance Profile | ARN LabInstanceProfile quan sát được | PASS-CFG | 25 |
| W1-13 | Hạ tầng vùng đích | Phù hợp quy hoạch mạng và tags | NOT VERIFIED | — |
| W1-14 | Key Pair vùng đích | Có cặp khóa riêng tại us-west-2 | PASS-CFG | KEY-01–02 |
| W1-15 | S3 nền tảng | Hai bucket đúng vùng, Block Public Access On, mã hóa, tags, Versioning | PASS-CFG | S3-01–07 |
| W1-16 | S3 versioning | Hai phiên bản đối tượng thử có thể đọc | NOT VERIFIED | — |
| W1-17 | Kiểm tra tài nguyên tính phí | Rà soát hai vùng và trạng thái cuối phiên | PARTIAL | COST-01–09; End Lab xác nhận, RDS/NAT/endpoints chưa rà soát |

Tổng theo bảng: 14/17 kiểm tra cấu hình đạt; 1 kiểm tra một phần; 2 chưa xác nhận. Không dùng tỷ lệ này làm điểm hoàn thành đồ án. Nguồn số ảnh: [Image Index](../../evidence/week01/Image_Index.md) và [danh mục ảnh ban đầu](../../evidence/week01/README.md).

CloudTrail bổ sung bằng chứng cho W1-01 đến W1-10 (các API tạo/cấu hình/tag; không thay thế ảnh trạng thái cuối) và W1-11/12 (IAM được Lab tự cấp). Xem [đối chiếu sự kiện](05-cloudtrail-review.md). S3 bổ sung ngày 11/12 được đối chiếu riêng bằng ảnh Console; chưa có Event history S3. W1-16 là kiểm thử chức năng, dự kiến tuần 2.
