# Tuần 01 — Nghiên cứu, thiết kế và thiết lập nền tảng

**Sinh viên:** Thái Nhựt Huy  
**GVHD:** Huỳnh Xuân Phụng  
**Nhóm:** Monitoring & Operations  
**Cập nhật tài liệu:** 11/12/2026

## Kết quả
- Nền tảng mạng us-east-1: 1 VPC, 4 subnet, 4 route table, 1 IGW, 2 Security Group; đối chiếu CIDR, tuyến, quy tắc truy cập và tags.
- IAM: kiểm tra LabRole và LabInstanceProfile có sẵn.
- Thiết kế: Backup & Restore liên vùng, quy hoạch địa chỉ, sơ đồ kiến trúc và mục tiêu thử nghiệm RTO/RPO.
- Ngân sách phiên đầu hiển thị $0/$50; chi phí tháng hiện tại trên Console tại lần kiểm tra bổ sung hiển thị $0.00.
- CloudTrail: 118 sự kiện nguồn, 32 liên quan mạng dự án, 0 mã lỗi trong nhóm này.
- S3: hai bucket khác Region, Versioning Enabled, SSE-S3, Block Public Access On, 5 tags mỗi bucket; chưa CRR.
- EC2 hai vùng: 0 instance/volume/snapshot/Elastic IP/load balancer/ASG trước tạo S3; ngân sách hiển thị $0/$50.
- Key Pair RSA riêng tại us-west-2 đã tạo thành công lúc 13:38 GMT+7 ngày 11/12.
- End Lab cuối phiên thành công, ngân sách hiển thị $0/$50 sau tạo S3 và Key Pair.
- Worklog: 8 giờ ước tính theo xác nhận của sinh viên.

## Hồ sơ

| Tài liệu | Nội dung |
|---|---|
| [Báo cáo tiến độ](../docs/Week01_Report.md) | Kết quả và phạm vi |
| [Nghiên cứu dịch vụ](docs/01-service-research.md) | Vai trò, điều kiện, giới hạn |
| [Chiến lược DR](docs/02-dr-strategy.md) | Lựa chọn phương án, phương pháp đo RTO/RPO |
| [Biên bản triển khai](docs/03-deployment-record.md) | Kết quả AWS theo ảnh hiện có |
| [Bảng kiểm tra cấu hình](docs/04-validation-results.md) | Tiêu chí, kết quả, nguồn minh chứng |
| [Đối chiếu CloudTrail](docs/05-cloudtrail-review.md) | 32 sự kiện mạng đã đối chiếu |
| [Chi phí và quản lý tài nguyên](docs/06-cost-and-cleanup.md) | Số liệu và kiểm tra cuối phiên |
| [Nền tảng S3](docs/08-s3-foundation.md) | Kết quả cấu hình hai bucket |
| [Kế hoạch tuần 02](docs/07-week02-plan.md) | Thứ tự và tiêu chí kiểm thử dự kiến |
| [Nhật ký công việc](../docs/Week01_Worklog.md) | Phân công và thời lượng |
| [Danh mục tài nguyên](../docs/Resource_Inventory.md) | Cấu hình đã đối chiếu |
| [Kiến trúc](../architecture/README.md) | Sơ đồ mục tiêu và Draw.io |
| [Danh mục minh chứng](../evidence/week01/README.md) | 56 ảnh và log xem trực tiếp |
| [Rà soát trước khi nộp](../docs/Before_Submission.md) | Trạng thái các yêu cầu |

## Mốc lưu tài liệu
- [6d58632](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/6d58632535eb35644f64644cbcca9e5863e4f945): hồ sơ ban đầu.
- [30c9f91](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/30c9f91): kết quả mạng và IAM.
- [018ef44](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/018ef44f4c3ecd45a786b05dc3fe83ddfc41d7be): danh mục minh chứng.
- [ba8b558](https://github.com/pepecrazy06/aws-cross-region-disaster-recovery/commit/ba8b558479e8eaacb5f5490f76d7822e9bea6231): nhật ký công việc.

Các mốc commit là thời điểm lưu tài liệu, không phải thời điểm tạo tài nguyên AWS. Phạm vi đã triển khai được ghi trong biên bản; các phần còn lại thuộc kế hoạch và chưa được xác nhận.
