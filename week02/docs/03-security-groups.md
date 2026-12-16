# 03 — Security Groups

Ngày 16/12/2026.

| Region | Security Group | Inbound rule đã xác minh |
|---|---|---|
| us-west-2 | dr-recovery-web-sg | HTTP TCP 80 từ 0.0.0.0/0; SSH TCP 22 từ một IPv4 /32 |
| us-west-2 | dr-recovery-db-sg | MySQL/Aurora TCP 3306 từ dr-recovery-web-sg |
| us-east-1 | dr-primary-db-sg | MySQL/Aurora TCP 3306 từ dr-primary-web-sg |

Hai SG Recovery được tạo thành công và thuộc VPC Recovery. Cả hai có đủ Name, Project, Owner, Environment, Role. Console hiển thị một outbound permission entry mỗi SG, nhưng chưa đối chiếu nội dung outbound rule. Primary Web SG tồn tại; inbound/outbound chưa kiểm tra lại trong phiên này (cấu hình tuần 1 xem hồ sơ cũ). Không tạo SG trùng ở Primary.

Nguyên tắc: chỉ EC2 mang Web SG được cấp quyền kết nối tới DB SG qua TCP 3306; không mở DB cho Internet. HTTP công khai phục vụ demo, không sử dụng dữ liệu nhạy cảm; SSH giới hạn IP quản trị. Rà soát IP khi kết nối. Chưa có kiểm thử kết nối EC2–RDS.

Minh chứng 09–10, 17–18, 23 trong [danh mục ảnh](../../evidence/week02/README.md).
