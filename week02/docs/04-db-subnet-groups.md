# 04 — DB Subnet Groups

Tạo thành công hai nhóm subnet dành cho RDS ngày 16/12/2026.

| Region | DB Subnet Group | VPC | Private subnets |
|---|---|---|---|
| us-west-2 | dr-recovery-db-subnet-group | dr-recovery-vpc | 10.20.11.0/24 (2a); 10.20.12.0/24 (2b) |
| us-east-1 | dr-primary-db-subnet-group | dr-primary-vpc | 10.10.11.0/24 (1a); 10.10.12.0/24 (1b) |

Cả hai nhóm có 2 private subnet ở 2 AZ và hỗ trợ IPv4. Tags: Project=DisasterRecovery, Owner=ThaiNhutHuy, Environment=Lab, Role tương ứng Primary/Recovery. Recovery hiển thị Complete; chi tiết nhóm Primary xác nhận tạo nhóm và tags. Không sử dụng public subnet cho database.

Chưa tạo DB instance hoặc snapshot. Dự kiến tạo MySQL Primary Single-AZ, private, kích thước nhỏ phù hợp quyền Lab; Recovery sẽ restore từ snapshot.

Minh chứng 11–12, 22 trong [danh mục ảnh](../../evidence/week02/README.md).
