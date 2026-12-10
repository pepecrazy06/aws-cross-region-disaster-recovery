# Danh mục tài nguyên – Tuần 01

## Tài nguyên mạng đã đối chiếu tại us-east-1

| Tên tài nguyên | Loại | CIDR / cấu hình | Trạng thái |
|---|---|---|---|
| dr-primary-vpc | VPC | 10.10.0.0/16; DNS enabled | Available |
| dr-primary-subnet-public1-us-east-1a | Subnet | 10.10.1.0/24 | Available |
| dr-primary-subnet-public2-us-east-1b | Subnet | 10.10.2.0/24 | Available |
| dr-primary-subnet-private1-us-east-1a | Subnet | 10.10.11.0/24 | Available |
| dr-primary-subnet-private2-us-east-1b | Subnet | 10.10.12.0/24 | Available |
| dr-primary-rtb-public | Route table | local và 0.0.0.0/0 → IGW | Active |
| dr-primary-rtb-private1-us-east-1a | Route table | local | Active |
| dr-primary-rtb-private2-us-east-1b | Route table | local | Active |
| dr-primary-rtb-main | Main route table | local | Active |
| dr-primary-igw | Internet Gateway | Gắn vào dr-primary-vpc | Attached |
| dr-primary-web-sg | Security Group | TCP 22 từ IP /32; TCP 80 từ mọi IPv4; outbound all | Đã kiểm tra |
| dr-primary-db-sg | Security Group | TCP 3306 từ Web SG; outbound all | Đã kiểm tra |

Đã đối chiếu 5 thẻ trên 12 tài nguyên nêu trên. Các tài nguyên mặc định tự sinh không nằm trong bảng kiểm này.

## IAM có sẵn
- LabRole: 7 chính sách (4 AWS managed, 3 customer managed).
- LabInstanceProfile: xác nhận qua ARN trên IAM Console.
- Không tạo mới hoặc sửa quyền IAM.

Resource ID thực tế lưu trong hồ sơ nội bộ. Danh mục chỉ liệt kê tài nguyên có minh chứng, không đại diện toàn bộ kiến trúc mục tiêu.
