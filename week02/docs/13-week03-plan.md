# Kế hoạch tuần 03

**Phạm vi.** Tích hợp, bảo mật, giám sát và tự động hóa hệ thống DR sau khi hoàn tất diễn tập sơ bộ Tuần 2.

**Cập nhật kế hoạch ngày 21/12/2026.** Tuần 2 đã được GVHD duyệt theo xác nhận của sinh viên. Bổ sung yêu cầu kiểm thử lại RPO MySQL theo mục tiêu 30 phút trong Tuần 3, phân bổ công việc và commit qua ba ngày, ghi trực tiếp giờ thực tế và kết quả chính trong báo cáo nộp trên hệ thống. Các hạng mục triển khai bên dưới là công việc dự kiến.

| Thứ tự | Công việc dự kiến | Tiêu chí kiểm thử |
|---|---|---|
| 1 | Rà soát hạ tầng hai vùng và chi phí đầu phiên | Kiểm tra EC2, RDS, AMI, snapshot, S3 và các recovery point trong vault ở từng vùng. Ghi tài nguyên còn dùng được và ngân sách Learner Lab. Xác minh Account ID, Region và quyền trước khi thay đổi cấu hình. |
| 2 | Tích hợp và rà soát bảo mật | Dùng cấu hình theo từng Region, kiểm tra Flask `/health`, `/ready`, thao tác MySQL và tải tệp từ bucket tương ứng. Đối chiếu RDS private, nguồn TCP 3306 từ Web SG, IAM đã cấp và quyền tối thiểu của ứng dụng. Kiểm tra SSH/SSM, TLS và dữ liệu nhạy cảm trong Git, script, log. |
| 3 | Giám sát ứng dụng bằng CloudWatch | Ưu tiên tín hiệu từ Flask `/ready` hoặc `/health`. Nếu Lab cho phép, xuất metric và log, thử alarm khi ứng dụng lỗi và khi phục vụ lại trong bài kiểm thử có kiểm soát. Đối chiếu thêm metric EC2 và RDS. Lưu ảnh metric, log và lịch sử alarm. |
| 4 | Tái tạo Recovery bằng CloudFormation tại Oregon | Mẫu định nghĩa mạng, Security Groups, DB Subnet Group, EC2 từ AMI và RDS từ snapshot. Tham số hóa nguồn khôi phục, Key Pair, LabInstanceProfile và tags. Nếu quyền và ngân sách cho phép, tạo stack thử riêng và kiểm tra ứng dụng trên tài nguyên tạo từ mẫu. |
| 5 | Kiểm tra chuyển hướng bằng Route 53 hoặc mô phỏng | Với private hosted zone, xác minh đường truy cập nội bộ tới ứng dụng, phân giải DNS từ VPC được liên kết và kiểm tra HTTP ở đích. Nếu thiếu quyền hoặc đường truy cập phù hợp, mô phỏng chuyển đầu kiểm thử từ Primary sang Recovery và quay lại. |
| 6 | Tự động hóa kiểm tra và kiểm thử lại RPO MySQL | Script báo đúng môi trường, kết quả HTTP, MySQL và S3, kèm UUID, timestamp của marker và SHA-256. Tăng mật độ marker, rút ngắn khoảng cách tạo và sao chép snapshot. Khôi phục thử từ bản sao tại Oregon trong Tuần 3 và đo RPO theo mục tiêu ≤ 30 phút. |
| 7 | Tổng hợp minh chứng, công việc và chi phí cuối phiên | Mã nguồn, mẫu và hướng dẫn lưu trên GitHub. Ảnh Console/CLI có Account ID, Region và thời gian. Worklog ghi vai trò và giờ làm thực tế. Kiểm tra ngân sách, dừng tài nguyên không cần thiết theo xác nhận và lưu trạng thái cuối phiên. |

## Điều kiện chuyển tiếp

- Đối chiếu [báo cáo Tuần 2](../../docs/Week02_Report.md), [kết quả diễn tập](12-failover.md) và các bản sao cần dùng. Khi mở lại Lab, kiểm tra tài nguyên thực tế và cấp lại cấu hình chạy Flask nếu cần. Recovery point của AWS Backup ở Tuần 2 được đặt thời hạn lưu **một ngày**. Kiểm tra từng vault để biết bản nào còn dùng được. Nếu đã hết hạn, xác minh AMI và snapshot thủ công trước khi chọn nguồn cho stack thử. [Biên bản AWS Backup Tuần 2](11-aws-backup.md).
- Chỉ dùng `us-east-1` và `us-west-2` với `LabRole` và `LabInstanceProfile` có sẵn. Giữ quy định của đề về IAM, EC2, EBS, thẻ `Project` và `Owner`. Kiểm tra ngân sách và xác nhận trước khi tạo tài nguyên có phí hoặc thay đổi dịch vụ đang chạy.
- RPO MySQL quan sát tại Tuần 2 là **1 giờ 58 phút 51,417 giây**. Theo yêu cầu mới của GVHD, kiểm thử lại trong Tuần 3 với marker dày hơn và điểm khôi phục liên vùng mới hơn. Giữ nguyên số liệu Tuần 2 để so sánh.

## Kiểm thử các hạng mục ưu tiên

- **CloudWatch.** Chạy đầu kiểm tra trên EC2 vì Flask lắng nghe ở `127.0.0.1:8000`. Dùng `/ready` để kiểm tra đường đọc MySQL và liệt kê S3. Dùng `/health` để kiểm tra riêng phản hồi Flask. Khi có quyền, ghi metric nhận giá trị 1 khi HTTP thành công và 0 khi lỗi hoặc hết thời gian chờ. Ghi thời điểm alarm chuyển trạng thái. `StatusCheckFailed` của EC2 dùng để theo dõi tình trạng máy. Nếu quyền ghi metric hoặc tạo alarm bị chặn, lưu lỗi và kết quả kiểm tra HTTP riêng. [EC2 status checks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-system-instance-status-check.html) · [CloudWatch custom metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html).
- **CloudFormation.** Mẫu Recovery gồm VPC, public/private subnet, định tuyến, Internet Gateway, Security Groups, DB Subnet Group, EC2 từ AMI đã sao chép và RDS private từ snapshot. Đưa AMI ID, snapshot ID, Key Pair, LabInstanceProfile và tags vào tham số. Kiểm tra cú pháp mẫu và xem change set trước khi chạy. Kiểm tra Events/Outputs và chỉ ghi đã tái tạo khi stack tạo thành công, hạ tầng đang dùng không bị thay đổi và ứng dụng vượt qua `/ready` trên tài nguyên mới. Nếu dừng ở kiểm tra mẫu hoặc change set, ghi rõ mốc đã thực hiện. [CloudFormation change sets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html).
- **Route 53.** Bản ghi DNS không tạo đường kết nối tới Flask đang lắng nghe trên loopback. Kiểm tra endpoint nội bộ có thể truy cập từ máy thử trước khi chọn triển khai DNS. Health check có thể dựa trên tín hiệu CloudWatch nếu Lab cấp quyền. Khi mô phỏng bằng Session Manager, ghi rõ thời điểm chuyển đầu kiểm thử, kết quả HTTP ở Recovery và kết quả quay lại Primary. [Route 53 với private hosted zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html).

## Kiểm thử RPO MySQL trong Tuần 3

1. Ghi marker có UUID và timestamp UTC thực tế khoảng 5 phút/lần trong khoảng thử nghiệm. Lưu danh sách marker của Primary.
2. Tạo và copy snapshot mới sang Oregon theo nhịp ngắn hơn, dự kiến khoảng 10–15 phút giữa các lần tạo nếu quyền, trạng thái RDS và ngân sách cho phép. Đo cả thời gian tạo và sao chép đến khi bản đích Available. Có thể điều chỉnh nhịp theo thời gian xử lý thực tế để tránh chồng nhiều job.
3. Xác định T0 theo kịch bản gián đoạn có kiểm soát và danh sách snapshot thực sự sử dụng được ở Oregon tại T0. Chọn bản mới nhất đã sẵn sàng. Không ghi thêm marker mang thời điểm trước T0 hoặc sử dụng bản sao hoàn tất sau T0 như thể bản đó đã sẵn sàng tại T0.
4. Khôi phục thử trên DB Recovery riêng từ snapshot đã chọn. Đọc UUID và timestamp của các marker, xác định marker mới nhất đã khôi phục và các marker vắng mặt. RPO quan sát = T0 − thời điểm ghi marker mới nhất khôi phục được.
5. Ghi kết quả đạt hoặc chưa đạt mục tiêu **≤ 30 phút** và so sánh với Tuần 2. Nếu copy chậm hoặc Lab giới hạn quyền, lưu bằng chứng thực tế và ghi phương án xử lý. Mật độ marker cải thiện độ phân giải phép đo, còn độ mới của bản sao liên vùng quyết định dữ liệu có thể khôi phục.

Sao chép snapshot liên vùng có thời gian xử lý biến động. [Amazon RDS Copy DB Snapshot](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CopySnapshot.html).

## Lịch thực hiện ba buổi

Dự kiến ba ngày riêng trong tuần, trước mốc nộp tiếp theo. Có thể điều chỉnh ngày và khung giờ theo lịch học, thời gian mở Lab và hạn nộp thực tế.

| Buổi | Ngày dự kiến | Công việc | Thời lượng dự kiến | Kết quả và minh chứng cần lưu |
|---|---|---|---:|---|
| 1 | 21/12/2026 | Kiểm tra tài nguyên và ngân sách, xác minh recovery point còn tồn tại, khôi phục cấu hình chạy Flask nếu cần. Tích hợp EC2–RDS–S3, rà soát bảo mật, thiết lập CloudWatch cho metric EC2/RDS và trạng thái Flask. | 3 giờ | Ảnh tình trạng tài nguyên, `/health`, `/ready`, kiểm tra MySQL/S3, metric/log/alarm và lỗi quyền nếu có. |
| 2 | 22/12/2026 | Viết và kiểm tra template CloudFormation ở Oregon. Kiểm tra change set, triển khai stack thử theo quyền và ngân sách. Viết script kiểm tra, chuẩn bị marker theo chu kỳ và thử nhịp tạo/copy snapshot để xác định thời gian xử lý. | 3 giờ | Template, tham số, kết quả validate, change set, stack Events/Outputs hoặc lỗi thực tế. Log marker UTC và thời gian tạo/copy snapshot. |
| 3 | 23/12/2026 | Kiểm thử chuyển hướng Route 53 hoặc mô phỏng. Thực hiện phép đo RPO MySQL liên vùng với chuỗi marker mới và snapshot mới, kiểm thử dữ liệu Recovery. Tổng hợp hồ sơ, chi phí và kết thúc phiên. | 3 giờ | Minh chứng T0, bản snapshot ở đích, kết quả khôi phục marker, RPO đo được, kết quả chuyển đầu truy cập và quay lại Primary. Báo cáo, worklog và ảnh ngân sách cuối phiên. |
| | | **Tổng cộng** | **9 giờ** | |

Ba buổi có 9 giờ dự kiến, gồm phần công việc chính 8 giờ và 1 giờ bổ sung để thử RPO MySQL theo góp ý của GVHD. Dự phòng thêm tối đa 1 giờ nếu gặp lỗi quyền, stack hoặc quá trình copy/restore kéo dài. Thời gian chờ AWS chạy nền được ghi riêng khi cần. Worklog chỉ tính thời lượng sinh viên thực tế làm việc và xác nhận.

## Mốc commit và hồ sơ từng buổi

- Buổi 1. Commit hồ sơ rà soát, tích hợp và CloudWatch ngay sau khi kiểm tra thực tế.
- Buổi 2. Commit template CloudFormation, script và kết quả kiểm thử stack/snapshot.
- Buổi 3. Commit kết quả Route 53 hoặc mô phỏng, phép đo RPO mới, báo cáo và worklog.

Mỗi buổi lưu ảnh thực tế vào `evidence/week03/` theo danh mục ảnh có Account ID, Region và thời gian. Cập nhật `docs/Week03_Worklog.md` theo ngày. Chụp ngân sách và kiểm tra trạng thái tài nguyên trước khi kết thúc mỗi phiên, giữ các bản sao cần thiết theo phạm vi được duyệt. Khi nộp trên hệ thống đề tài, điền trực tiếp tổng số giờ thực tế, RPO MySQL đo lại và 1–2 kết quả kỹ thuật chính, sau đó đính kèm các liên kết GitHub tương ứng.

## Ranh giới

Tuần 3 kiểm thử tích hợp, mẫu hạ tầng, tín hiệu giám sát, chuyển hướng và mục tiêu RPO MySQL. Tuần 4 diễn tập đầu cuối, đánh giá lại RTO/RPO toàn hệ thống, tối ưu chi phí, dọn dẹp cuối dự án và hoàn thiện video demo.

## Điều chỉnh lịch sau buổi thực hành ngày 21/12/2026

Theo giờ UTC trên ảnh AWS, em rà soát hạ tầng ngày 20/12 và triển khai, kiểm thử ngày 21/12. Cả hai lần đều trong ngày 21/12 theo giờ Việt Nam. Kết quả ghi theo các mốc thực tế trong [báo cáo Tuần 3](../../docs/Week03_Report.md). Worklog đã xác nhận 2,0 giờ, còn 6,0 giờ để đáp ứng yêu cầu tối thiểu 8 giờ/tuần.

Ba buổi tự nghiên cứu, rà soát mã nguồn, kiểm chứng minh chứng và chuẩn bị vấn đáp được dự kiến vào ngày 22, 23, 24/12, mỗi buổi 2,0 giờ. Lịch có thể điều chỉnh theo hạn nộp. [Bảng phân bổ công việc bổ sung](../../docs/Week03_Worklog.md#kế-hoạch-bổ-sung-thời-lượng). Thời lượng và commit được cập nhật theo thời điểm thực hiện, với số giờ thực tế do sinh viên xác nhận.
