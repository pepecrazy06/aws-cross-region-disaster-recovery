# 01 — Kiểm tra nền tảng

Ngày 16/12/2026, sinh viên mở AWS Console và kiểm tra tài nguyên tuần 1.

| Tài nguyên | Kết quả quan sát | Minh chứng |
|---|---|---|
| Primary VPC | dr-primary-vpc, 10.10.0.0/16, Available; 4 subnet trên us-east-1a/b, 4 route table, IGW | 02 |
| Recovery trước triển khai | Chỉ có Default VPC, 172.31.0.0/16, Default VPC=Yes | 03–04 |
| Key Pair Recovery | dr-recovery-key, RSA, tạo 11/12/2026 13:38 GMT+7, vẫn tồn tại ở us-west-2 | 20 |
| S3 Primary | dr-primary-huy-24110227, us-east-1 | 21 |
| S3 Recovery | dr-recovery-huy-24110227, us-west-2 | 21 |
| Console Cost and usage | Chi phí tháng và dự báo hiển thị $0.00 tại đầu phiên | 01 |

Không tạo lại bucket hoặc Key Pair. Versioning và cấu hình bảo mật S3 đã được ghi nhận tuần 1, chưa kiểm tra lại chi tiết trong phiên này. Chưa cấu hình CRR. Không xác nhận ngân sách Learner Lab chỉ từ Cost and usage. Xem [danh mục ảnh](../../evidence/week02/README.md).
