# Chiến lược Disaster Recovery

## 1. Lựa chọn phương án

| Phương án | Trạng thái vùng đích | Chi phí tương đối | RTO/RPO tương đối |
|---|---|---|---|
| Backup & Restore | Bản sao dữ liệu; dựng lại ứng dụng khi xảy ra sự cố | Thấp | Dài hơn các phương án duy trì hệ thống |
| Pilot Light | Thành phần cốt lõi và bản sao dữ liệu được duy trì | Thấp–trung bình | Ngắn hơn tùy mức cập nhật |
| Warm Standby | Hệ thống thu nhỏ hoạt động | Trung bình–cao | Ngắn hơn |
| Multi-site Active/Active | Hệ thống phục vụ tại nhiều vùng | Cao | Thấp nhất nếu thiết kế nhất quán dữ liệu phù hợp |

Chọn Backup & Restore kết hợp quy hoạch sẵn mạng đích. Lý do: ngân sách Lab $50, giới hạn quyền IAM và tài nguyên, không cần duy trì EC2/RDS chạy thường trực ở vùng đích. Không gọi phương án này là Pilot Light đầy đủ vì chưa duy trì liên tục lớp dữ liệu cốt lõi.

## 2. Phạm vi dữ liệu và cơ chế bảo vệ dự kiến

| Dữ liệu / thành phần | Cơ chế | Điều kiện khôi phục |
|---|---|---|
| Ứng dụng Flask | AMI copy | AMI Available ở vùng đích; tham số cấu hình đích hợp lệ |
| Bản ghi MySQL | RDS snapshot copy | Snapshot Available; DB mới hoạt động và có dữ liệu đúng |
| Tệp đính kèm | S3 CRR | Object/phiên bản cần thiết tồn tại, nội dung khớp |
| Hạ tầng | CloudFormation | Stack tạo thành công; không phụ thuộc ID vùng nguồn |
| Các điểm sao lưu được chọn | AWS Backup | Job/copy hoàn tất, recovery point sử dụng được |

AMI và snapshot được sao chép riêng theo yêu cầu; AWS Backup bổ sung quản lý recovery point cho tài nguyên được hỗ trợ. Không giả định dữ liệu RDS và S3 được sao lưu đồng thời. Dùng mã bản ghi/tệp liên kết để kiểm tra tính nhất quán sau khôi phục.

## 3. Mục tiêu thử nghiệm và cơ sở lựa chọn
- RTO mục tiêu: tối đa 60 phút. Mục tiêu thử nghiệm cho workload nhỏ, giả định AMI/snapshot đã có ở vùng đích trước sự cố và mạng đích sẵn sàng. Bao gồm thời gian restore DB, launch EC2, cấu hình endpoint, chuyển hướng và kiểm thử.
- RPO mục tiêu: tối đa 30 phút. Để đạt, chu kỳ tạo điểm khôi phục cộng độ trễ copy phải đủ nhỏ; S3 CRR bất đồng bộ và RDS snapshot copy không bảo đảm mốc này. Đề xuất kiểm tra độ trễ thực tế ở tuần 2 trước khi quyết định chu kỳ; nếu không khả thi, báo cáo RPO đo được và điều chỉnh mục tiêu có giải trình.
- Đây là mục tiêu kỹ thuật thử nghiệm, không phải SLA hay cam kết AWS. Không có số liệu RTO/RPO thực nghiệm ở tuần 1.

## 4. Phương pháp đo dự kiến
Tạo bản ghi có mã tuần tự, timestamp UTC và tệp đính kèm có SHA-256 trước khi diễn tập. Lưu manifest các thao tác ghi thành công. Chọn thời điểm sự cố t0 và ngừng ghi vào nguồn. Chỉ sử dụng bản sao đã sẵn sàng tại vùng đích ở t0; không sao chép bổ sung từ nguồn trong kịch bản mất vùng.

- RTO thực tế = t_service_ready − t0. t_service_ready là khi ứng dụng đích truy cập được và kiểm thử đọc/ghi DB, đọc tệp đính kèm thành công, kể cả chuyển hướng nếu thuộc phạm vi diễn tập.
- RPO thực tế của RDS và S3 = t0 − thời điểm dữ liệu nguồn mới nhất có thể khôi phục liên tục tại đích. Đối chiếu chuỗi ID, timestamp và checksum; báo cáo riêng bản ghi/tệp thiếu hoặc không nhất quán. Không dùng thời điểm hoàn thành copy làm thời điểm dữ liệu.
- Ghi riêng thời gian restore DB, launch EC2, cập nhật cấu hình, kiểm thử và chuyển hướng; không cộng các công đoạn chạy song song để suy ra RTO.
- Kịch bản dừng dịch vụ có kiểm soát hoặc mô phỏng sự cố, không phá hủy dữ liệu nguồn chỉ để thử nghiệm.

| Chỉ số | Mục tiêu | Kết quả |
|---|---|---|
| RTO đầu cuối | ≤ 60 phút | Chưa đo |
| RPO RDS | ≤ 30 phút | Chưa đo |
| RPO S3 | ≤ 30 phút | Chưa đo |
| Tính nhất quán DB/tệp | Bản ghi khôi phục liên kết đúng tệp và checksum | Chưa kiểm thử |

## Tham khảo
- [AWS Well-Architected: recovery strategies](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_planning_for_recovery_disaster_recovery.html)
- [AWS Well-Architected: recovery objectives](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html)
- [DR options in the cloud](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)
