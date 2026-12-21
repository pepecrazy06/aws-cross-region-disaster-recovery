# NHẬT KÝ CÔNG VIỆC – TUẦN 03 (đang thực hiện)

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Thái Nhựt Huy — 24110227 |
| Nhóm và vai trò | Monitoring & Operations. Tích hợp, giám sát, kiểm thử và ghi nhận kết quả |
| Thời gian đã thực hiện | 20–21/12/2026 (UTC) |

Ngày trong bảng theo giờ UTC trên ảnh AWS. [Ảnh 04](../evidence/week03/images/04-inventory-east.png) ghi 17:34 ngày 20/12, tương ứng 00:34 ngày 21/12 tại Việt Nam. Thời lượng từng nhóm việc được ước tính trong tổng số giờ đã xác nhận.

| Ngày (UTC) | Nội dung công việc | Thời lượng (giờ) | Kết quả |
|---|---|---:|---|
| 20/12/2026 | Rà soát hạ tầng, bản sao lưu, bảo mật, CloudWatch và ngân sách ở hai vùng. Dừng tài nguyên và kết thúc phiên Lab | 0,5 | [Biên bản rà soát](../week03/docs/01-initial-review.md) và [ảnh 01–15](../evidence/week03/README.md) |
| 21/12/2026 | Kiểm thử Flask với MySQL và S3 ở Primary. Cấu hình và thử cảnh báo CloudWatch khi dừng rồi bật lại Flask | 0,5 | [Kiểm thử tích hợp thành công, alarm chuyển OK → ALARM → OK](../week03/docs/02-integration-cloudwatch.md) |
| 21/12/2026 | Ghi marker MySQL, tạo và sao chép snapshot. Kiểm tra mẫu CloudFormation và dựng Recovery tại Oregon | 0,5 | [Stack tạo thành công 17 tài nguyên, EC2 và RDS hoạt động](../week03/docs/03-cloudformation.md) |
| 21/12/2026 | Kiểm thử Recovery, đối chiếu marker, đo RPO và mô phỏng chuyển vùng qua SSM. Kiểm tra ngân sách và dừng tài nguyên trước khi End Lab | 0,5 | [RPO MySQL 5 phút 54,043 giây](../week03/docs/04-rpo-mysql.md), [chuyển về Primary thành công](../week03/docs/05-route53-simulation.md), [đã dừng 3 EC2 và 3 RDS](../week03/docs/06-cost-and-cleanup.md) |
| | **Tổng cộng đã xác nhận** | **2,0** | **[76 ảnh minh chứng](../evidence/week03/README.md)** |

Tổng thời gian đã thực hiện là **2,0/8,0 giờ**, gồm 0,5 giờ ngày 20/12 và 1,5 giờ ngày 21/12 theo UTC. Em **còn thiếu 6,0 giờ**.

## Kế hoạch bổ sung thời lượng

Em dự kiến dành 2,0 giờ mỗi ngày cho ba buổi tự học, chia thành các đợt 30–45 phút. Nếu thực hiện đủ kế hoạch, tổng thời lượng sẽ đạt 4,0 giờ sau ngày 22/12, 6,0 giờ sau ngày 23/12 và **8,0 giờ sau ngày 24/12**. Các công việc dưới đây dùng mã nguồn và minh chứng đã lưu, không cần mở lại Lab.

| Ngày dự kiến | Nội dung cần thực hiện | Giờ dự kiến | Kết quả cần ghi nhận |
|---|---|---:|---|
| 22/12/2026 | Đọc [probe_flask.py](../week03/scripts/probe_flask.py) và [check_dr.py](../week03/scripts/check_dr.py) | 0,75 | Giải thích cách kiểm tra MySQL, S3 và cách probe chuyển phản hồi `/ready` thành giá trị 0 hoặc 1 |
| 22/12/2026 | Đối chiếu chu kỳ và ngưỡng cảnh báo với ảnh 39, 50 và 58 | 0,75 | Lập bảng thời điểm Flask dừng, alarm báo lỗi và trở về OK |
| 22/12/2026 | Xem lại hai lần chuyển đích kiểm thử qua SSM ở ảnh 61 và 66 | 0,5 | Phân biệt thao tác thủ công với DNS failover tự động |
| 23/12/2026 | Rà soát 17 tài nguyên trong [recovery.yaml](../week03/cloudformation/recovery.yaml), các subnet, Security Group và LabInstanceProfile | 0,75 | Vẽ lại đường kết nối EC2–RDS và giải thích quyền truy cập |
| 23/12/2026 | Đối chiếu AMI, snapshot B, change set và Outputs với ảnh 49, 55 và 60. Đọc [resume_recovery.py](../week03/scripts/resume_recovery.py) | 0,5 | Ghi lại các bước từ lúc tạo stack đến khi Flask sẵn sàng |
| 23/12/2026 | Tự tính RPO từ ảnh 50, 63 và 64 rồi so với [measure_rpo.py](../week03/scripts/measure_rpo.py) | 0,75 | Giải thích vì sao dùng marker 3, vì sao thiếu marker 4 và kiểm tra mức giảm so với Tuần 2 |
| 24/12/2026 | Đối chiếu [báo cáo](Week03_Report.md) với [danh mục 76 ảnh](../evidence/week03/README.md) và kiểm tra các liên kết | 0,75 | Ghi lại sai lệch nếu có và giới hạn của ảnh thiếu giờ, tài khoản hoặc vùng |
| 24/12/2026 | Tập vấn đáp về Backup & Restore, bảo mật, RPO và phạm vi đo RTO | 0,75 | Soạn câu trả lời ngắn kèm minh chứng cho từng nội dung |
| 24/12/2026 | Kiểm tra lại phần chi phí, trạng thái dừng và hồ sơ nộp Tuần 3 | 0,5 | Đối chiếu ảnh 68–76 với biên bản cuối phiên và lập danh sách cần kiểm tra trước khi nộp |
| | **Tổng dự kiến bổ sung** | **6,0** | **Chờ thực hiện và xác nhận** |

Sau mỗi buổi, em sẽ ghi ngày thực hiện, kết quả và số giờ thực tế vào nhật ký. Thời gian nghỉ giữa các đợt không tính vào tổng giờ làm việc.
