# NHẬT KÝ CÔNG VIỆC – TUẦN 03

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy — 24110227 |
| Nhóm và vai trò | Monitoring & Operations. Tích hợp, giám sát, kiểm thử và ghi nhận kết quả |
| Thời gian thực hiện | 21–22/12/2026 (giờ Việt Nam) |

| Thời điểm | Nội dung công việc | Thời lượng (giờ) | Kết quả |
|---|---|---:|---|
| 21/12/2026 | Rà soát hạ tầng, bảo mật và ngân sách | 0,5 | Đối chiếu tài nguyên, bản sao lưu, Security Group và trạng thái Learner Lab; [biên bản rà soát](../week03/docs/01-initial-review.md) |
| 21/12/2026 | Kiểm thử tích hợp và CloudWatch | 0,5 | Kiểm tra Flask với MySQL, S3 và alarm chuyển OK → ALARM → OK; [biên bản](../week03/docs/02-integration-cloudwatch.md) |
| 21/12/2026 | Sao chép snapshot và triển khai CloudFormation | 0,5 | Tạo môi trường Recovery từ snapshot và AMI; stack 17 tài nguyên đạt CREATE_COMPLETE; [biên bản](../week03/docs/03-cloudformation.md) |
| 21/12/2026 | Kiểm thử Recovery, đo RPO và End Lab | 0,5 | Kiểm thử ứng dụng, RPO MySQL 5 phút 54,043 giây; dừng tài nguyên và xác nhận End Lab; [biên bản](../week03/docs/04-rpo-mysql.md) |
| 22/12/2026 | Nghiên cứu CloudWatch và script giám sát | 1,5 | Đọc probe và script kiểm tra, rà soát metric, chu kỳ alarm và luồng `/ready`; [mã nguồn](../week03/scripts/) |
| 22/12/2026 | Rà soát và phân tích template CloudFormation | 1,5 | Phân tích 17 tài nguyên, tham số, mạng và luồng tạo Recovery; [template](../week03/cloudformation/recovery.yaml) |
| 22/12/2026 | Phân tích RTO/RPO và đối chiếu dữ liệu MySQL | 1,0 | Đối chiếu kết quả Tuần 2 và Tuần 3, giải thích marker được khôi phục và marker bị thiếu; [biên bản RPO](../week03/docs/04-rpo-mysql.md) |
| 22/12/2026 | Nghiên cứu phương án mô phỏng Route 53 | 0,5 | Rà soát cách chuyển đầu kiểm thử qua SSM và giới hạn so với DNS failover; [biên bản mô phỏng](../week03/docs/05-route53-simulation.md) |
| 22/12/2026 | Rà soát mã nguồn, minh chứng và GitHub | 1,0 | Đối chiếu source, báo cáo, liên kết và danh mục 76 ảnh; [danh mục minh chứng](../evidence/week03/README.md) |
| 22/12/2026 | Hoàn thiện báo cáo, sơ đồ kiến trúc và kế hoạch tuần 4 | 0,5 | Rà soát hồ sơ báo cáo và kế hoạch giai đoạn cuối; [kế hoạch Tuần 4](../week03/docs/07-week04-plan.md) |
| | **Tổng cộng** | **8,0** | **2,0 giờ ngày 21/12 và 6,0 giờ ngày 22/12** |

Thời lượng theo xác nhận của sinh viên. Các mốc AWS trong ảnh được ghi theo UTC ở danh mục minh chứng; ngày của worklog ghi theo giờ Việt Nam.

Thời gian tự nghiên cứu và rà soát ngày 22/12 được ghi theo công việc sinh viên cung cấp. Các kết quả kỹ thuật AWS, RPO và trạng thái tài nguyên được dẫn chiếu riêng tới ảnh và biên bản thực hành ngày 21/12.
