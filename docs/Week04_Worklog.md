# Nhật ký công việc Tuần 4

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy, MSSV 24110227 |
| Nhóm | Monitoring & Operations |
| Thời gian | Ngày theo giờ Việt Nam (UTC+7) |

| Ngày | Công việc | Thời lượng thực tế (giờ) | Kết quả |
|---|---|---:|---|
| 26/12/2026 | Rà soát hạ tầng và bản sao ở hai vùng. Kiểm thử Flask, MySQL, S3 và CloudWatch. Dừng tài nguyên dùng trong buổi, kết thúc Learner Lab và lưu minh chứng. | 0,6 | [Biên bản Buổi 1](../week04/docs/01-preflight.md) và [7 ảnh minh chứng](../evidence/week04/README.md) |
| 27/12/2026 | Ghi marker MySQL và tệp thử S3, sao chép snapshot sang Oregon, mô phỏng gián đoạn Flask, kiểm thử Recovery và đo T0/T1. Bật lại Primary để kiểm tra, dừng các máy và End Lab. | Chờ xác nhận | RTO 23 phút 38,624 giây, RPO MySQL 6 phút 7,781 giây, RPO tệp thử S3 6 phút 7,784 giây. [Biên bản Buổi 2](../week04/docs/02-failover-drill.md) |
| | **Tổng giờ đã xác nhận** | **0,6** | Buổi 1 |

Thời lượng Buổi 1 do sinh viên xác nhận. T0 và T1 là mốc đo thời gian khôi phục. Thời lượng làm việc Buổi 2 chờ sinh viên xác nhận.
