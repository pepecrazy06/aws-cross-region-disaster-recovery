# Kế hoạch Tuần 04

Tuần 3 đã triển khai tích hợp, giám sát, IaC, mô phỏng chuyển hướng và kiểm thử RPO MySQL. Tuần 4 tập trung diễn tập tổng thể có bấm giờ, đánh giá chi phí, cleanup và hoàn thiện báo cáo, demo theo yêu cầu GVHD.

| Buổi | Công việc dự kiến | Giờ dự kiến | Minh chứng và tiêu chí |
|---|---|---:|---|
| 1 | Rà soát ngân sách, hạ tầng và bản sao hai Region, khởi động tài nguyên cần thiết. Cấp lại runtime, kiểm tra S3 CRR, CloudWatch và nguồn AMI/snapshot | 2 | Trạng thái đầu phiên, kết quả HTTP và bảng nguồn khôi phục, cập nhật worklog |
| 2 | Diễn tập DR tổng thể. Ghi marker MySQL và tệp S3, xác định snapshot đã Available tại Oregon trước T0, mô phỏng sự cố, phục hồi và kiểm thử Recovery. Đo RTO, RPO theo các mốc UTC, xác minh dữ liệu và phục vụ lại Primary | 3,5 | T0/T1, RTO ≤ 60 phút và RPO mục tiêu ≤ 30 phút, kết quả thực tế của MySQL/S3, alarm và log, ID/hash bản ghi |
| 3 | Tổng hợp số liệu, phân tích sai lệch, rà soát chi phí, dọn tài nguyên khi đã lưu đủ minh chứng và dữ liệu cần thiết. Hoàn thiện sơ đồ, báo cáo tổng kết, GitHub và video demo tối đa 10 phút | 2,5 | Danh mục tài nguyên và chi phí cuối đợt, báo cáo, worklog, liên kết commit và video |
| | **Tổng cộng** | **8** | |

Lịch ba buổi sẽ xác định theo hạn nộp và lịch sinh viên. Ghi giờ thực tế và commit theo từng buổi. Sử dụng hai Region theo đề, LabRole và LabInstanceProfile có sẵn. Giữ bản sao cần thiết cho tới khi diễn tập và minh chứng được xác nhận. Kiểm tra ngân sách trước mỗi phiên. Chỉ dọn dẹp/xóa tài nguyên khi hoàn tất và có xác nhận của sinh viên.

## Cơ sở chuyển tiếp

- RTO sơ bộ Tuần 2: 25 phút 40,411 giây, đạt mục tiêu 60 phút.
- RPO MySQL Tuần 2: 1 giờ 58 phút 51,417 giây. RPO MySQL đo lại Tuần 3: 5 phút 54,043 giây, đạt mục tiêu 30 phút trong bài thử. Giữ riêng số liệu từng phép thử.
- Tuần 3 đã tạo, sao chép snapshot theo khoảng cách 10 phút 10 giây. Stack CloudFormation ở Oregon CREATE_COMPLETE. Recovery qua stack đã kiểm tra HTTP, MySQL và hash S3. Đối chiếu [biên bản CloudFormation](03-cloudformation.md) và [biên bản RPO](04-rpo-mysql.md).
- CloudWatch đã xác minh chu trình OK → ALARM → OK; khi khởi động lại cần chạy lại probe theo cấu hình của phiên. Giữ alarm và log group tới khi hoàn tất diễn tập.
- Cuối phiên Tuần 3 đã xác minh cả ba EC2 và ba RDS dừng. Khi mở lại Lab, rà soát lại trạng thái tài nguyên, chỉ bật những máy phục vụ kịch bản cuối. [Kiểm kê cuối phiên](06-cost-and-cleanup.md).
