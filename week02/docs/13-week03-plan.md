# Kế hoạch tuần 03

**Phạm vi.** Tích hợp, bảo mật, giám sát và tự động hóa hệ thống DR sau khi hoàn tất diễn tập sơ bộ Tuần 2. Các mục dưới đây là công việc dự kiến.

| Thứ tự | Công việc dự kiến | Tiêu chí kiểm thử |
|---|---|---|
| 1 | Rà soát hạ tầng hai vùng và chi phí đầu phiên | Kiểm tra EC2, RDS, AMI, snapshot, S3 và các recovery point trong vault ở từng vùng. Ghi tài nguyên còn dùng được và ngân sách Learner Lab. Xác minh Account ID, Region và quyền trước khi thay đổi cấu hình. |
| 2 | Tích hợp và rà soát bảo mật | Dùng cấu hình theo từng Region, kiểm tra Flask `/health`, `/ready`, thao tác MySQL và tải tệp từ bucket tương ứng. Đối chiếu RDS private, nguồn TCP 3306 từ Web SG, IAM đã cấp và quyền tối thiểu của ứng dụng. Kiểm tra SSH/SSM, TLS và dữ liệu nhạy cảm trong Git, script, log. |
| 3 | Giám sát ứng dụng bằng CloudWatch | Ưu tiên tín hiệu từ Flask `/ready` hoặc `/health`. Nếu Lab cho phép, xuất metric và log, thử alarm khi ứng dụng lỗi và khi phục vụ lại trong bài kiểm thử có kiểm soát. Đối chiếu thêm metric EC2 và RDS. Lưu ảnh metric, log và lịch sử alarm. |
| 4 | Tái tạo Recovery bằng CloudFormation tại Oregon | Mẫu định nghĩa mạng, Security Groups, DB Subnet Group, EC2 từ AMI và RDS từ snapshot. Tham số hóa nguồn khôi phục, Key Pair, LabInstanceProfile và tags. Nếu quyền và ngân sách cho phép, tạo stack thử riêng và kiểm tra ứng dụng trên tài nguyên tạo từ mẫu. |
| 5 | Kiểm tra chuyển hướng bằng Route 53 hoặc mô phỏng | Với private hosted zone, xác minh đường truy cập nội bộ tới ứng dụng, phân giải DNS từ VPC được liên kết và kiểm tra HTTP ở đích. Nếu thiếu quyền hoặc đường truy cập phù hợp, mô phỏng chuyển đầu kiểm thử từ Primary sang Recovery và quay lại. |
| 6 | Viết script kiểm tra và chuẩn bị cải thiện RPO MySQL | Script báo đúng môi trường, kết quả HTTP, MySQL và S3, kèm UUID, timestamp của marker và SHA-256. Rà soát các lựa chọn điểm khôi phục, quyền và chi phí để Tuần 4 thử lại mục tiêu 30 phút. |
| 7 | Tổng hợp minh chứng, công việc và chi phí cuối phiên | Mã nguồn, mẫu và hướng dẫn lưu trên GitHub. Ảnh Console/CLI có Account ID, Region và thời gian. Worklog ghi vai trò và giờ làm thực tế. Kiểm tra ngân sách, dừng tài nguyên không cần thiết theo xác nhận và lưu trạng thái cuối phiên. |

## Điều kiện chuyển tiếp

- Đối chiếu [báo cáo Tuần 2](../../docs/Week02_Report.md), [kết quả diễn tập](12-failover.md) và các bản sao cần dùng. Khi mở lại Lab, kiểm tra tài nguyên thực tế và cấp lại cấu hình chạy Flask nếu cần. Recovery point của AWS Backup ở Tuần 2 được đặt thời hạn lưu **một ngày**. Kiểm tra từng vault để biết bản nào còn dùng được. Nếu đã hết hạn, xác minh AMI và snapshot thủ công trước khi chọn nguồn cho stack thử. [Biên bản AWS Backup Tuần 2](11-aws-backup.md).
- Chỉ dùng `us-east-1` và `us-west-2` với `LabRole` và `LabInstanceProfile` có sẵn. Giữ quy định của đề về IAM, EC2, EBS, thẻ `Project` và `Owner`. Kiểm tra ngân sách và xác nhận trước khi tạo tài nguyên có phí hoặc thay đổi dịch vụ đang chạy.
- RPO MySQL quan sát tại Tuần 2 là **1 giờ 58 phút 51,417 giây**. Chuẩn bị mốc ghi marker và cách chọn bản sao đủ gần thời điểm gián đoạn. Chỉ ghi đạt mục tiêu 30 phút khi có lần khôi phục và đối chiếu dữ liệu thực tế.

## Kiểm thử các hạng mục ưu tiên

- **CloudWatch.** Chạy đầu kiểm tra trên EC2 vì Flask lắng nghe ở `127.0.0.1:8000`. Dùng `/ready` để kiểm tra đường đọc MySQL và liệt kê S3. Dùng `/health` để kiểm tra riêng phản hồi Flask. Khi có quyền, ghi metric nhận giá trị 1 khi HTTP thành công và 0 khi lỗi hoặc hết thời gian chờ. Ghi thời điểm alarm chuyển trạng thái. `StatusCheckFailed` của EC2 dùng để theo dõi tình trạng máy. Nếu quyền ghi metric hoặc tạo alarm bị chặn, lưu lỗi và kết quả kiểm tra HTTP riêng. [EC2 status checks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-system-instance-status-check.html) · [CloudWatch custom metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html).
- **CloudFormation.** Mẫu Recovery gồm VPC, public/private subnet, định tuyến, Internet Gateway, Security Groups, DB Subnet Group, EC2 từ AMI đã sao chép và RDS private từ snapshot. Đưa AMI ID, snapshot ID, Key Pair, LabInstanceProfile và tags vào tham số. Kiểm tra cú pháp mẫu và xem change set trước khi chạy. Kiểm tra Events/Outputs và chỉ ghi đã tái tạo khi stack tạo thành công, hạ tầng đang dùng không bị thay đổi và ứng dụng vượt qua `/ready` trên tài nguyên mới. Nếu dừng ở kiểm tra mẫu hoặc change set, ghi rõ mốc đã thực hiện. [CloudFormation change sets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html).
- **Route 53.** Bản ghi DNS không tạo đường kết nối tới Flask đang lắng nghe trên loopback. Kiểm tra endpoint nội bộ có thể truy cập từ máy thử trước khi chọn triển khai DNS. Health check có thể dựa trên tín hiệu CloudWatch nếu Lab cấp quyền. Khi mô phỏng bằng Session Manager, ghi rõ thời điểm chuyển đầu kiểm thử, kết quả HTTP ở Recovery và kết quả quay lại Primary. [Route 53 với private hosted zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html).

## Thời lượng dự kiến

| Nhóm việc | Giờ dự kiến |
|---|---:|
| Rà soát đầu phiên | 0,75 |
| Tích hợp và bảo mật | 1,25 |
| CloudWatch | 1,5 |
| CloudFormation | 2 |
| Route 53 hoặc mô phỏng | 1 |
| Script kiểm tra và đánh giá phương án RPO | 1 |
| Minh chứng, Git, worklog và chi phí | 0,5 |
| **Tổng** | **8** |

Bảng này dùng để phân bổ 8 giờ công việc chính. Dự phòng thêm **1–2 giờ** nếu cần xử lý lỗi quyền, stack hoặc giới hạn Learner Lab. Nhật ký Tuần 3 ghi thời lượng thực tế theo từng ngày.

## Ranh giới

Tuần 3 chuẩn bị quy trình tích hợp, mẫu hạ tầng và tín hiệu giám sát để chuyển sang Tuần 4. Diễn tập đầu cuối, đo lại RTO/RPO, tối ưu chi phí, dọn dẹp cuối dự án và video demo thuộc Tuần 4.
