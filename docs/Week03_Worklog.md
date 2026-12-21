# NHẬT KÝ CÔNG VIỆC – TUẦN 03 (đang thực hiện)

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy — 24110227 |
| Nhóm và vai trò | Monitoring & Operations. Tích hợp, giám sát, kiểm thử và ghi nhận kết quả |
| Thời gian đã thực hiện | 21/12/2026 |

| Thời điểm | Nội dung công việc | Thời lượng (giờ) | Kết quả |
|---|---|---:|---|
| 21/12/2026 | Rà soát hạ tầng, sao lưu, ngân sách và bảo mật hai Region. Đọc metric CloudWatch, rà soát alarm, log group và trạng thái Flask. Kiểm tra, dừng tài nguyên và End Lab | 0,5 | [Biên bản đợt đầu buổi 1](../week03/docs/01-initial-review.md), [15 ảnh minh chứng](../evidence/week03/README.md) và xác nhận End Lab |
| 21/12/2026 (chiều tối) | Nghiên cứu, tự kiểm tra, kiểm thử tích hợp Primary, CloudWatch và CloudFormation. Tạo marker, sao chép snapshot, thử Recovery, đo RPO, mô phỏng chuyển hướng, kiểm kê, dừng tài nguyên và End Lab | 1,5 | [CloudWatch](../week03/docs/02-integration-cloudwatch.md), [CloudFormation](../week03/docs/03-cloudformation.md), [RPO MySQL](../week03/docs/04-rpo-mysql.md), [mô phỏng](../week03/docs/05-route53-simulation.md), [chi phí và End Lab](../week03/docs/06-cost-and-cleanup.md), 61 ảnh bổ sung |
| | **Tổng cộng đã xác nhận** | **2,0** | **0,5 giờ buổi đầu + 1,5 giờ phiên chiều tối** |

Thời lượng do sinh viên xác nhận ngày 21/12/2026, bao gồm phần tự nghiên cứu và kiểm tra. Các hạng mục thực hành trong kế hoạch được thực hiện gộp trong ngày 21/12 theo yêu cầu của sinh viên. Tổng đã xác nhận là 2,0 giờ, **còn thiếu 6,0 giờ** so với yêu cầu tối thiểu 8 giờ/tuần.

## Kế hoạch bổ sung thời lượng

Các buổi dự kiến cách nhau một ngày, mỗi buổi 2,0 giờ. Có thể điều chỉnh ngày theo hạn nộp và lịch học. Ưu tiên tự nghiên cứu và kiểm tra hồ sơ cục bộ với Lab đã kết thúc.

| Ngày dự kiến | Nội dung cần thực hiện | Giờ dự kiến | Kết quả cần ghi nhận |
|---|---|---:|---|
| 22/12/2026 | Nghiên cứu lại CloudWatch, cách `/ready` gửi giá trị 0/1, chu kỳ alarm và vai trò SSM trong mô phỏng Route 53. Đọc các script probe và kiểm thử tích hợp | 2,0 | Tóm tắt cách giám sát, giải thích được chu trình OK → ALARM → OK và giới hạn của mô phỏng |
| 23/12/2026 | Rà soát 17 tài nguyên trong mẫu CloudFormation, tham số AMI/snapshot, subnet, SG, LabInstanceProfile, quy trình change set và restore RDS. Tự tính lại RPO từ ảnh 50, 63, 64 | 2,0 | Giải thích được template, kiểm tra lại kết quả RPO và marker thiếu |
| 24/12/2026 | Đối chiếu ảnh, báo cáo, source code và các liên kết GitHub, ôn vấn đáp về Backup & Restore, chi phí, bảo mật và chuẩn bị chuyển sang Tuần 4 | 2,0 | Bảng rà soát trước khi nộp và ghi nhận nội dung tự kiểm chứng |
| | **Tổng dự kiến bổ sung** | **6,0** | **Chờ thực hiện và xác nhận** |

Các giờ dự kiến chỉ được chuyển vào bảng nhật ký thực tế sau khi sinh viên thực hiện và xác nhận thời lượng. Sau từng buổi, cập nhật ngày, công việc, kết quả tự kiểm chứng và commit hồ sơ tương ứng theo ngày thực tế.
