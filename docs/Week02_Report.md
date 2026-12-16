# Báo cáo tiến độ tuần 02 — Đợt 1

**Sinh viên:** Thái Nhựt Huy — 24110227  
**GVHD:** Huỳnh Xuân Phụng  
**Ngày cập nhật:** 16/12/2026  
**Trạng thái:** Đang thực hiện, chưa phải báo cáo tuần 2 cuối cùng.

## Kết quả thực hiện
Đã kiểm tra lại nền tảng tuần 1. VPC Primary còn tồn tại. Tại Recovery chỉ có Default VPC trước triển khai; sinh viên tạo mới dr-recovery-vpc (10.20.0.0/16) với hai public và hai private subnet trên hai AZ, 4 route table và IGW. Tạo hai Security Group Recovery, trong đó DB SG chỉ cho phép MySQL từ Web SG. Tạo DB Subnet Group hai vùng, mỗi nhóm hai private subnet. Kiểm tra tags đại diện và bổ sung tags còn thiếu trên Main Route Table Recovery và DB Subnet Groups. Hai S3 bucket và Key Pair Recovery vẫn tồn tại.

Resource Explorer bị từ chối quyền Search; chuyển sang rà soát thủ công. Không thay đổi IAM. Chi phí Console đầu phiên $0.00; chưa xác nhận chi phí cuối phiên.

## Công việc còn lại
| Hạng mục | Trạng thái |
|---|---|
| RDS MySQL Primary | Chưa tạo; dừng ở Create database |
| EC2 và Flask; kiểm thử EC2–RDS–S3 | Chưa thực hiện |
| AMI Copy, RDS Snapshot Copy, S3 CRR | Chưa thực hiện |
| AWS Backup | Chưa thực hiện; kiểm tra quyền Lab |
| Failover sơ bộ, đo RTO/RPO | Chưa thực hiện; bổ sung tuần 2 theo phản hồi GVHD ngày 11/12 |
| CloudWatch, CloudFormation, Route 53 | Theo kế hoạch tuần 3 |
| Kiểm tra chi phí cuối phiên và cleanup | Chưa xác nhận |
| Worklog | Chờ xác nhận giờ thực tế |
| Ảnh minh chứng Git | Danh mục đã lập, chờ tải ảnh thực tế lên Git |

## Phạm vi và AI
Kết quả ghi từ ảnh AWS Console sinh viên gửi ngày 16/12, không phải kiểm tra trực tiếp tài khoản AWS bởi AI. Một số tags chưa có ảnh riêng và thời gian chụp chưa hiện rõ; cần bổ sung. AI hỗ trợ hướng dẫn, đối chiếu ảnh, soạn tài liệu và cập nhật repository; sinh viên trực tiếp thao tác và chịu trách nhiệm giải thích cấu hình. Không có số liệu RTO/RPO thực nghiệm ở mốc này.

[Hồ sơ kỹ thuật](../week02/README.md) · [Worklog](Week02_Worklog.md) · [Danh mục minh chứng](../evidence/week02/README.md)
