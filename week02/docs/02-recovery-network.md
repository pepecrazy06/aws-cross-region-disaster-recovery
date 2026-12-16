# 02 — Triển khai mạng Recovery

Ngày 16/12/2026, tạo VPC and more tại us-west-2; workflow hiển thị Success. VPC mới Available, non-default; không thay đổi Default VPC.

| Thành phần | Cấu hình đã quan sát |
|---|---|
| VPC | dr-recovery-vpc — 10.20.0.0/16, DNS hostnames/resolution Enabled |
| Public subnet 1 | dr-recovery-subnet-public1-us-west-2a — 10.20.1.0/24 |
| Public subnet 2 | dr-recovery-subnet-public2-us-west-2b — 10.20.2.0/24 |
| Private subnet 1 | dr-recovery-subnet-private1-us-west-2a — 10.20.11.0/24 |
| Private subnet 2 | dr-recovery-subnet-private2-us-west-2b — 10.20.12.0/24 |
| Public route table | dr-recovery-rtb-public — hai subnet association, 2 routes including local, nối IGW |
| Private route table 1/2 | dr-recovery-rtb-private1-us-west-2a và dr-recovery-rtb-private2-us-west-2b — mỗi bảng một subnet association, một local route |
| Main route table | dr-recovery-rtb-main — local route, Main=Yes; đặt tên và bổ sung tags |
| Internet Gateway | dr-recovery-igw — Attached |
| NAT Gateway / VPC endpoint | Không xuất hiện trong workflow/Resource map của VPC mới |

Hai vùng dùng CIDR khác nhau. EC2 dự kiến ở public subnet, RDS ở private subnet. Public subnet 1 có Auto-assign public IPv4 address=No; khi launch EC2 cần cấp public IPv4 nếu cần truy cập demo từ Internet.

## Tags
Project=DisasterRecovery; Owner=ThaiNhutHuy; Environment=Lab; Role=Recovery; Name theo tài nguyên. Đã xác nhận trên VPC, public subnet 1, public route table, IGW và main route table. Ba subnet và hai private route table còn lại chưa có ảnh xác nhận riêng; cần rà soát. Default SG/NACL tự sinh chưa rà soát tags.

Minh chứng 05–08, 14–16, 19 trong [danh mục ảnh](../../evidence/week02/README.md). Resource map xác nhận cấu trúc; chưa kiểm thử lưu lượng đầu cuối.
