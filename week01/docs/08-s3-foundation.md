# Nền tảng S3 — tuần 01

Hai General Purpose Bucket được tạo ngày 11/12/2026: vùng chính us-east-1 lúc 13:25:28 và vùng dự phòng us-west-2 lúc 13:28:21 (UTC+7 theo Console). Cả hai bật Versioning, SSE-S3, Block all public access, có đủ 5 thẻ Name, Project=DisasterRecovery, Owner=ThaiNhutHuy, Environment=Lab, Role tương ứng Primary/Recovery. Chưa cấu hình CRR hoặc kiểm thử phiên bản đối tượng.

| Thuộc tính | Primary | Recovery |
|---|---|---|
| Region | us-east-1 | us-west-2 |
| Name tag | dr-primary-s3 | dr-recovery-s3 |
| Role tag | Primary | Recovery |
| Versioning | Enabled | Enabled |
| Encryption | SSE-S3 | SSE-S3 |
| Block all public access | On | On |
| Bucket policy | Không có policy hiển thị | Không có policy hiển thị |
| MFA delete / ABAC | Disabled / Disabled | Disabled / Disabled |
| Tags | 5 | 5 |

Bucket Key hiển thị Enabled nhưng SSE-S3 không sử dụng KMS Bucket Key. Không cần thay đổi IAM. Tên đầy đủ của bucket lưu trong ảnh gốc. Nguồn: [S3-01–07](../../evidence/week01/README.md). Tuần 2 kiểm thử object, phiên bản, CRR, checksum và độ trễ. Không ghi nhận kết quả sao chép ở tuần 1.
