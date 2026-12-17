# Báo cáo tiến độ tuần 02 — Đợt 1–4

**Sinh viên:** Thái Nhựt Huy — 24110227  
**GVHD:** Huỳnh Xuân Phụng  
**Ngày cập nhật:** 17/12/2026
**Trạng thái:** Đang thực hiện, chưa phải báo cáo tuần 2 cuối cùng.

## Kết quả thực hiện
Đã kiểm tra lại nền tảng tuần 1. VPC Primary còn tồn tại. Tại Recovery chỉ có Default VPC trước triển khai; sinh viên tạo mới dr-recovery-vpc (10.20.0.0/16) với hai public và hai private subnet trên hai AZ, 4 route table và IGW. Tạo hai Security Group Recovery, trong đó DB SG chỉ cho phép MySQL từ Web SG. Tạo DB Subnet Group hai vùng, mỗi nhóm hai private subnet. Kiểm tra tags đại diện và bổ sung tags còn thiếu trên Main Route Table Recovery và DB Subnet Groups. Hai S3 bucket và Key Pair Recovery vẫn tồn tại.

Resource Explorer bị từ chối quyền Search; chuyển sang rà soát thủ công. Không thay đổi IAM. Chi phí Console đầu phiên $0.00; chưa xác nhận chi phí cuối phiên.

## Đợt 3 ngày 17/12/2026

EC2 Primary đã chạy khi mở phiên. AI hỗ trợ kiểm tra mạng, cập nhật IP SSH, triển khai ứng dụng và kiểm thử theo xác nhận của sinh viên. Sinh viên nhập mật khẩu riêng. Console hiển thị chi phí tháng 0,06 USD và dự báo 0,07 USD. Vocareum hiển thị 0,1/50 USD sau cảnh báo lỗi truy xuất. Các số liệu này chưa phải chi phí cuối kỳ.

## Trạng thái triển khai
| Hạng mục | Trạng thái |
|---|---|
| RDS MySQL Primary | Đã tạo [dr-primary-db](../week02/docs/06-rds-deployment.md) tại us-east-1b |
| EC2 và Flask, kiểm thử EC2–RDS–S3 | [Đã kiểm thử trên AWS](../week02/docs/07-ec2-flask-deployment.md), 1 bản ghi, 1 tệp và SHA-256 khớp |
| AMI Copy và RDS Snapshot Copy | Đợt 4 ngày 17/12, [cả hai bản sao Available ở Oregon](../week02/docs/08-cross-region-copies.md). AI hỗ trợ AWS CLI và chụp Console |
| S3 CRR | [COMPLETED và REPLICA, SHA-256 khớp](../week02/docs/10-s3-replication.md). Đã chép thủ công tệp cũ |
| AWS Backup | [EC2 COMPLETED ở cả hai vùng](../week02/docs/11-aws-backup.md), RDS COMPLETED và có recovery point ở cả hai vùng |
| Failover sơ bộ, đo RTO/RPO | [Đã kiểm thử Recovery](../week02/docs/12-failover.md). T1 − T0 là 25 phút 40,411 giây. RPO quan sát khoảng 1 giờ 59 phút với MySQL, 24,726 giây với S3 |
| CloudWatch, CloudFormation, Route 53 | Theo kế hoạch tuần 3 |
| Kiểm tra chi phí cuối phiên và cleanup | Learner Lab hiển thị 0,10/50 USD sau diễn tập. Giữ tài nguyên theo yêu cầu sinh viên |
| Worklog | Chờ xác nhận giờ thực tế |
| Ảnh minh chứng Git | [Ảnh và giới hạn minh chứng](../evidence/week02/README.md) |

## Phạm vi và AI
Đợt 2, AI hỗ trợ thao tác Chrome sau khi sinh viên xác nhận, chụp Console, soạn mã và chạy unit test. Sinh viên tự nhập mật khẩu. Learner Lab hiển thị Used $0 of $50 trước khi tạo RDS. Chưa chốt chi phí sau triển khai.

Đợt 1 ghi từ ảnh AWS Console sinh viên gửi ngày 16/12, không phải kiểm tra trực tiếp tài khoản AWS bởi AI. Một số tags chưa có ảnh riêng và thời gian chụp chưa hiện rõ; cần bổ sung. AI hỗ trợ hướng dẫn, đối chiếu ảnh, soạn tài liệu và cập nhật repository; sinh viên trực tiếp thao tác và chịu trách nhiệm giải thích cấu hình. Không có số liệu RTO/RPO thực nghiệm ở mốc này.

[Hồ sơ kỹ thuật](../week02/README.md) · [Worklog](Week02_Worklog.md) · [Danh mục minh chứng](../evidence/week02/README.md)
