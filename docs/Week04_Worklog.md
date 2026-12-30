# Nhật ký công việc Tuần 4

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy, MSSV 24110227 |
| Nhóm | Monitoring & Operations |
| Thời gian | Ngày theo giờ Việt Nam (UTC+7) |

| Ngày | Công việc | Thời lượng ghi nhận (giờ) | Kết quả |
|---|---|---:|---|
| 26/12/2026 | Rà soát hạ tầng và bản sao ở hai vùng. Kiểm thử Flask, MySQL, S3 và CloudWatch. Dừng tài nguyên dùng trong buổi, kết thúc Learner Lab và lưu minh chứng. | 0,6 | [Biên bản Buổi 1](../week04/docs/01-preflight.md) và [7 ảnh minh chứng](../evidence/week04/README.md) |
| 27/12/2026 | Ghi marker MySQL và tệp thử S3, sao chép snapshot sang Oregon, mô phỏng gián đoạn Flask, kiểm thử Recovery và đo T0/T1. Bật lại Primary để kiểm tra, dừng các máy và End Lab. | 3,5 (ước tính) | RTO 23 phút 38,624 giây, RPO MySQL 6 phút 7,781 giây, RPO tệp thử S3 6 phút 7,784 giây. [Biên bản Buổi 2](../week04/docs/02-failover-drill.md) |
| 28/12/2026 | Đối chiếu 10 ảnh và log Buổi 1–2, tính lại RTO/RPO, kiểm kê hai vùng, ghi nhận ngân sách và tổng hợp báo cáo. Dừng EC2 Primary và RDS Recovery Tuần 2, xác minh trạng thái rồi End Lab. | 1,75 (ước tính) | Hoàn thiện báo cáo và bổ sung 3 ảnh Buổi 3. Lab báo `Terminated`, hiển thị 6,0/50 USD. [Báo cáo](Week04_Report.md) · [Minh chứng](../evidence/week04/README.md#buổi-3-ngày-28122026) |
| 30/12/2026 | Chạy thử kịch bản liên vùng, rà soát thời gian chờ snapshot và RDS, thử các bước ghi T0/T1 và đọc kết quả. | 1,00 (ước tính) | Kiểm tra thứ tự thao tác trước khi quay chính thức |
| 30/12/2026 | Chuẩn bị ba script và quay lượt video-final-03. Kiểm thử MySQL và tệp S3 ở Oregon, ghi T0/T1 và kết thúc Lab. | 0,65 (ước tính) | RTO 11 phút 42,107 giây, RPO MySQL 4 phút 7,831 giây và RPO S3 trên tệp thử 4 phút 6,255 giây. [Ảnh sau End Lab](../evidence/week04/images/14-video-final-03-after-end-lab.png) |
| 30/12/2026 | Chỉnh, xuất và tải bản demo lên Drive. Đối chiếu bảng kết quả trong video với báo cáo. | 0,50 (ước tính) | Hoàn thành video dài 7 phút 31 giây. [Xem video demo](https://drive.google.com/file/d/1nDzNdN2-utvcuRKuT1X4HLNsYDFfJRKr/view?usp=drive_link) |
| | **Tổng thời lượng ghi nhận** | **Khoảng 8,00** | 0,6 giờ đã xác nhận và 7,4 giờ ước tính |

Sinh viên xác nhận 0,6 giờ của Buổi 1 và nhớ thời gian hai buổi sau gần kế hoạch. Buổi 2 ghi 3,5 giờ ước tính. Buổi 3 ghi 0,5 giờ đối chiếu minh chứng, 0,5 giờ kiểm kê và 0,75 giờ tổng hợp hồ sơ. Sinh viên đồng ý ghi thêm tổng cộng 2,15 giờ ước tính cho phần chạy thử, quay và hoàn thiện video ngày 30/12.
