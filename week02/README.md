# Tuần 02 — Triển khai hệ thống DR (đang thực hiện)

**Sinh viên:** Thái Nhựt Huy — MSSV 24110227  
**GVHD:** Huỳnh Xuân Phụng  
**Nhóm:** Monitoring & Operations  
**Cập nhật:** 16/12/2026 — đợt 1

## Kết quả đợt 1
- Xác minh lại VPC Primary, hai S3 bucket và Key Pair Recovery từ tuần 1.
- Tạo mạng Recovery tại us-west-2: VPC, 4 subnet, 4 route table (kể cả main), 1 IGW; bật DNS.
- Tạo Web/DB Security Group Recovery; xác minh DB SG Primary.
- Tạo DB Subnet Group ở hai Region, mỗi nhóm gồm hai private subnet trên hai AZ.
- Kiểm tra tags đại diện; bổ sung tags cho Main Route Table Recovery và DB Subnet Group hai vùng.
- Resource Explorer từ chối quyền Search; chuyển sang kiểm tra thủ công.

## Hồ sơ
| Tài liệu | Nội dung |
|---|---|
| [Kiểm tra nền tảng](docs/01-foundation-verification.md) | Tài nguyên giữ lại |
| [Mạng Recovery](docs/02-recovery-network.md) | VPC, subnet, định tuyến, tags |
| [Security Groups](docs/03-security-groups.md) | Kiểm soát truy cập |
| [DB Subnet Groups](docs/04-db-subnet-groups.md) | Mạng cơ sở dữ liệu |
| [Giới hạn Lab](docs/05-lab-limitations.md) | IAM, chi phí, giới hạn minh chứng |
| [Báo cáo tiến độ](../docs/Week02_Report.md) | Kết quả và công việc còn lại |
| [Worklog](../docs/Week02_Worklog.md) | Thời lượng chờ sinh viên xác nhận |
| [Danh mục minh chứng](../evidence/week02/README.md) | Ảnh nguồn đã đối chiếu trong phiên hướng dẫn; chờ tải tệp lên Git |

## Mốc tiếp tục
Bước 6.1 — RDS > Databases > Create database > Full configuration, us-east-1. Chưa tạo DB instance trong phiên được ghi nhận.

Theo phản hồi GVHD ngày 11/12, bổ sung failover sơ bộ và đo thời gian khôi phục ngay tuần 2. Tuần 4 vẫn thực hiện diễn tập tổng thể. Không báo cáo kết quả RTO/RPO trước khi đo thực tế.

AI hỗ trợ hướng dẫn cấu hình, phân tích ảnh và soạn/cập nhật Git. Sinh viên trực tiếp thực hiện trên AWS và chịu trách nhiệm kiểm chứng.
