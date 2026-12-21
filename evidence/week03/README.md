# Minh chứng Tuần 03

Các ảnh CLI ghi ngày 20/12/2026 UTC ở lần rà soát đầu và 21/12/2026 UTC ở lần kiểm thử tiếp theo. Cả hai đều thuộc ngày 21/12/2026 theo giờ Việt Nam (UTC+7). Cột Region chỉ phạm vi tài nguyên/lệnh được kiểm tra. Ảnh được che thông tin phiên đăng nhập, principal cá nhân và thông tin mạng công cộng không cần thiết; bản gốc lưu riêng.

## Danh mục và đối chiếu 76 ảnh

| ID | Minh chứng | Region | Account ID | Mốc UTC trên ảnh |
|---|---|---|---|---|
| 01 | [Learner Lab và ngân sách](images/01-lab-budget.png) | Learner Lab | Không hiện | Không hiện (chỉ có bộ đếm Lab) |
| 02 | [Chi phí tháng tại Console Home](images/02-console-cost.png) | us-east-1 | Có | Không hiện giờ chụp |
| 03 | [EC2 Primary Running](images/03-ec2-primary-running.png) | us-east-1 | Có | Không hiện giờ chụp |
| 04 | [Danh mục Primary qua CLI](images/04-inventory-east.png) | us-east-1 | Có | 20/12 17:34:01 |
| 05 | [Danh mục Recovery qua CLI](images/05-inventory-west.png) | us-west-2 | Có | 20/12 17:34:12 |
| 06 | [Recovery points, S3, CRR và HTTP Primary](images/06-backup-s3-health.png) | us-east-1, us-west-2 | Có | 20/12 17:34:32 |
| 07 | [DB Security Group và S3 Block Public Access](images/07-security-review.png) | us-east-1, us-west-2 | Có | 20/12 17:34:57 |
| 08 | [Metric CloudWatch mặc định của EC2 và RDS Primary](images/08-cloudwatch-readonly.png) | us-east-1 | Có | 20/12 17:36:21 |
| 09 | [Danh sách alarm và log group, kiểm tra trạng thái Flask](images/09-cloudwatch-baseline.png) | us-east-1, us-west-2 | Có | 20/12 17:39:00; 17:39:10 |
| 10 | [Rà soát EC2, RDS, EBS, NAT, Elastic IP và bản sao trước khi kết thúc Lab](images/10-final-resource-check.png) | us-east-1, us-west-2 | Có | 20/12 17:41:44 |
| 11 | [Ngân sách Learner Lab kiểm tra lại](images/11-lab-budget-recheck.png) | Learner Lab | Không hiện | Không hiện (chỉ có bộ đếm Lab) |
| 12 | [Gửi yêu cầu dừng tạm RDS Primary](images/12-rds-primary-stopping.png) | us-east-1 | Có | Không hiện giờ chụp |
| 13 | [Gửi yêu cầu dừng tạm RDS Recovery](images/13-rds-recovery-stopping.png) | us-west-2 | Có | Không hiện giờ chụp |
| 14 | [EC2 Primary đã Stopped](images/14-ec2-primary-stopped.png) | us-east-1 | Có | Không hiện giờ chụp |
| 15 | [EC2 Recovery đã Stopped](images/15-ec2-recovery-stopped.png) | us-west-2 | Có | Không hiện giờ chụp |
| 16 | [Ngân sách khi mở lại Lab](images/16-evening-lab-budget.png) | Learner Lab | Không hiện | Không hiện (chỉ có bộ đếm Lab) |
| 17 | [EC2 Primary tự khởi động lại](images/17-primary-ec2-running.png) | us-east-1 | Có | Không hiện giờ chụp |
| 18 | [RDS Primary vẫn dừng tạm thời](images/18-primary-rds-stopped.png) | us-east-1 | Có | Không hiện giờ chụp |
| 19 | [RDS Recovery vẫn dừng tạm thời](images/19-recovery-rds-stopped.png) | us-west-2 | Có | Không hiện giờ chụp |
| 20 | [EC2 Recovery vẫn Stopped](images/20-recovery-ec2-stopped.png) | us-west-2 | Có | Không hiện giờ chụp |
| 21 | [Kiểm tra cấu hình tạm và trạng thái HTTP Flask qua SSM](images/21-primary-runtime-check.png) | us-east-1 | Có | 21/12 11:40:06 |
| 22 | [Đối chiếu tên alarm, log group và phiên bản boto3](images/22-cloudwatch-precheck.png) | us-east-1 | Có, con trỏ che một phần | 21/12 11:40:29 |
| 23 | [RDS Primary được bật lại](images/23-primary-rds-starting.png) | us-east-1 | Có | Không hiện giờ chụp |
| 24 | [Tạo CloudWatch alarm và log group thành công](images/24-cloudwatch-create-result.png) | us-east-1 | Có | 21/12 11:45:02 |
| 25 | [Probe Flask đo readiness = 0, gửi metric và log](images/25-flask-down-probe.png) | us-east-1 | Không hiện | 21/12 11:45:18 (JSON) |
| 26 | [Đọc log readiness và trạng thái ban đầu của alarm](images/26-cloudwatch-down-log.png) | us-east-1 | Có | 21/12 11:45:28 |
| 27 | [Gắn Project, Owner cho log group và alarm](images/27-cloudwatch-tag-and-status.png) | us-east-1 | Có | 21/12 11:46:17 |
| 28 | [Xác minh AMI, snapshot, key pair và danh sách stack](images/28-cloudformation-source-check.png) | us-west-2 | Có, con trỏ che một phần | 21/12 11:46:33 |
| 29 | [Alarm ALARM do datapoint thực tế bằng 0](images/29-alarm-state-rds.png) | us-east-1 | Có | 21/12 11:48:00 |
| 30 | [CloudFormation validate-template thành công](images/30-cloudformation-validate.png) | us-west-2 | Có | 21/12 11:48:19 |
| 31 | [Lịch sử chuyển trạng thái alarm và mẫu probe bổ sung](images/31-cloudwatch-alarm-history.png) | us-east-1 | Có | 21/12 11:48:34 |
| 32 | [Flask Primary, MySQL và kiểm tra hash S3 thành công](images/32-primary-integration-pass.png) | us-east-1 | Có | 21/12 12:12:33 |
| 33 | [Probe readiness = 1 và CloudWatch alarm OK](images/33-cloudwatch-ok.png) | us-east-1 | Có | 21/12 12:13:55 |
| 34 | [Marker MySQL thứ nhất phục vụ đo RPO](images/34-rpo-marker-1.png) | us-east-1 | Có | 21/12 12:14:25 |
| 35 | [Tạo snapshot A sau marker thứ nhất](images/35-rpo-snapshot-a-created.png) | us-east-1 | Có | 21/12 12:14:35 |
| 36 | [Kiểm tra ngân sách trước khi thử Recovery](images/36-budget-before-recovery.png) | Learner Lab | Không hiện | Không hiện (chỉ có bộ đếm Lab) |
| 37 | [Snapshot A nguồn Available](images/37-rpo-snapshot-a-available.png) | us-east-1 | Có | 21/12 12:17:17 |
| 38 | [Gửi yêu cầu copy snapshot A sang Oregon](images/38-rpo-copy-a-start.png) | us-west-2 | Có | 21/12 12:17:28 |
| 39 | [Datapoint CloudWatch 0/1 và retention 1 ngày](images/39-cloudwatch-metric-log-retention.png) | us-east-1 | Có | 21/12 12:17:46 |
| 40 | [Tiến trình lấy mẫu định kỳ giới hạn trong buổi kiểm thử](images/40-cloudwatch-bounded-probe-series.png) | us-east-1 | Có | 21/12 12:18:10 |
| 41 | [Marker thứ hai và bản sao A tại Oregon Available](images/41-rpo-marker2-copy-a-available.png) | us-east-1, us-west-2 | Có | 21/12 12:19:29 |
| 42 | [Kiểm tra VPC, EC2 và RDS tại Oregon trước khi tạo stack](images/42-recovery-capacity-precheck.png) | us-west-2 | Có | 21/12 12:22:56 |
| 43 | [Marker MySQL thứ ba](images/43-rpo-marker3.png) | us-east-1 | Có | 21/12 12:24:34 |
| 44 | [Tạo snapshot B](images/44-rpo-snapshot-b-created.png) | us-east-1 | Có | 21/12 12:24:45 |
| 45 | [Snapshot B nguồn Available](images/45-rpo-snapshot-b-available.png) | us-east-1 | Có | 21/12 12:27:40 |
| 46 | [Yêu cầu copy snapshot B đến Oregon](images/46-rpo-copy-b-start.png) | us-west-2 | Có | 21/12 12:27:50 |
| 47 | [Marker thứ tư và snapshot B tại Oregon Available](images/47-rpo-marker4-copy-b-available.png) | us-east-1, us-west-2 | Có | 21/12 12:29:42 |
| 48 | [Tạo change set từ snapshot B](images/48-cloudformation-change-set-created.png) | us-west-2 | Có | 21/12 12:29:55 |
| 49 | [Change set có 17 thao tác Add, AVAILABLE](images/49-cloudformation-change-set-review.png) | us-west-2 | Có | 21/12 12:30:10 |
| 50 | [T0, hai snapshot Available và Flask ngừng phản hồi](images/50-rpo-t0-and-flask-down.png) | us-east-1, us-west-2 | Có | 21/12 12:30:27; T0 12:30:29.360 |
| 51 | [Thực thi change set, stack CREATE_IN_PROGRESS](images/51-cloudformation-executed.png) | us-west-2 | Có | 21/12 12:30:36 |
| 52 | [Alarm ALARM và Events tạo tài nguyên CloudFormation](images/52-cloudwatch-alarm-and-cfn-events.png) | us-east-1, us-west-2 | Có | 21/12 12:32:01 |
| 53 | [Khởi động lại Flask và probe readiness = 1](images/53-primary-start-probe-restored.png) | us-east-1 | Có | 21/12 12:32:14 |
| 54 | [Kiểm tra Primary sau khởi động lại và ID tài nguyên mới](images/54-primary-restored-stack-ids.png) | us-east-1, us-west-2 | Có | 21/12 12:32:25 |
| 55 | [EC2 Recovery mới Running, SSM Online và RDS đang tạo](images/55-recovery-ec2-ssm-rds.png) | us-west-2 | Có | 21/12 12:32:53 |
| 56 | [SSM Online trên AWS Console của EC2 mới](images/56-recovery-ssm-console.png) | us-west-2 | Có | Không hiện giờ chụp |
| 57 | [Chuẩn bị runtime và script trên EC2 Recovery mới](images/57-recovery-runtime-precheck.png) | us-west-2 | Có | 21/12 12:33:51 |
| 58 | [Lịch sử alarm OK → ALARM → OK](images/58-cloudwatch-controlled-ok-alarm-ok.png) | us-east-1 | Có | 21/12 12:34:04 |
| 59 | [RDS mới đang cấu hình, 20 GiB, private, mã hóa](images/59-recovery-db-configuring.png) | us-west-2 | Có | 21/12 12:34:14 |
| 60 | [Stack CREATE_COMPLETE, Outputs và RDS Available](images/60-cloudformation-create-complete.png) | us-west-2 | Có | 21/12 12:36:51 |
| 61 | [Ứng dụng Recovery hoạt động, ba marker và hai hash S3 khớp](images/61-recovery-integration-and-markers.png) | us-west-2 | Có | 21/12 12:38:43 |
| 62 | [Đọc inventory Primary qua SSM để đối chiếu dữ liệu](images/62-primary-inventory-read-via-ssm.png) | us-east-1, us-west-2 | Có | 21/12 12:40:06 |
| 63 | [RPO MySQL 5 phút 54,043 giây, PASS, 3 marker PRESENT và 1 ABSENT](images/63-rpo-mysql-pass.png) | us-west-2 | Có | 21/12 12:40:32 |
| 64 | [Đọc UUID đầy đủ từ inventory Primary](images/64-primary-marker-uuid-review.png) | us-east-1, us-west-2 | Có | 21/12 12:40:57 |
| 65 | [Xác minh SG và RDS private, mã hóa của stack](images/65-recovery-security-verify.png) | us-west-2 | Có | 21/12 12:41:27 |
| 66 | [Chuyển đầu kiểm thử trở về Primary và kiểm tra ứng dụng](images/66-simulated-return-primary.png) | us-east-1 | Có | 21/12 12:41:38 |
| 67 | [Tiến trình lấy mẫu và alarm OK trước khi kết thúc](images/67-cloudwatch-before-cleanup.png) | us-east-1 | Có | 21/12 12:41:50 |
| 68 | [Dừng lấy mẫu và kiểm kê EC2/RDS trước khi stop](images/68-resource-inventory-before-stop.png) | us-east-1, us-west-2 | Có | 21/12 12:42:19 |
| 69 | [Yêu cầu dừng hai RDS và EC2 Recovery mới được chấp nhận](images/69-stop-rds-and-recovery-ec2.png) | us-east-1, us-west-2 | Có | 21/12 12:42:36 |
| 70 | [Bốn snapshot mới còn Available, EBS và stack được giữ](images/70-retained-snapshots-ebs-stack.png) | us-east-1, us-west-2 | Có | 21/12 12:42:52 |
| 71 | [Gửi yêu cầu dừng EC2 Primary](images/71-primary-ec2-stopping.png) | us-east-1 | Có | 21/12 12:43:08 |
| 72 | [Hai EC2 Oregon Stopped](images/72-recovery-ec2-both-stopped.png) | us-west-2 | Có | Không hiện giờ chụp |
| 73 | [EC2 Primary Stopped](images/73-primary-ec2-stopped.png) | us-east-1 | Có | Không hiện giờ chụp |
| 74 | [Ngân sách Learner Lab cuối phiên 4/50 USD](images/74-lab-final-budget.png) | Learner Lab | Không hiện | Không hiện (chỉ có bộ đếm Lab) |
| 75 | [Hai RDS Oregon Stopped temporarily](images/75-recovery-rds-both-stopped.png) | us-west-2 | Có | Không hiện giờ chụp |
| 76 | [RDS Primary Stopped temporarily](images/76-primary-rds-stopped.png) | us-east-1 | Có | Không hiện giờ chụp |

## Giới hạn của minh chứng

- 55 ảnh CLI có mốc UTC. 54 ảnh CLI có dòng Account ID, trong đó ảnh 22 và 28 có phần bị con trỏ che; ảnh 25 có timestamp trong JSON probe nhưng thiếu Account ID, đối chiếu với ảnh 24, 26. Các ảnh 02, 03, 12–15, 17–20, 23, 56, 72, 73, 75, 76 có Account ID và Region trên Console, thiếu thời gian UTC tại thời điểm chụp.
- Các ảnh 01, 11, 16, 36, 74 chụp giao diện Learner Lab. Chúng thể hiện ngân sách và bộ đếm thời lượng còn lại, thiếu Account ID, Region AWS và thời gian chụp tuyệt đối. Chữ ngân sách trên ảnh 16, 36, 74 nhỏ do mức zoom giao diện; số 3,9 và 4/50 USD được ghi theo giá trị hiển thị lúc quan sát. Ảnh 74 được dùng làm minh chứng ngân sách cuối phiên, chưa thể hiện End Lab.
- Một số thao tác liên vùng được chạy bằng AWS CLI từ SSM Primary us-east-1. Các ảnh 28, 30, 38, 41, 42, 46, 47, 49–52, 54, 55, 69 không đồng thời in rõ Region đích trong mọi đầu ra. Đối chiếu change set ARN us-west-2 (48), EC2 tại Oregon (56), endpoint RDS us-west-2 và Outputs (59–60), inventory hai vùng (68, 70) và trạng thái Console (72–76). Ảnh 64 đọc lại UUID của inventory đã lấy ở 62.
- Ảnh 49 chứng minh change set có 17 thao tác Add; ảnh 52 thể hiện các Events được truy vấn tại thời điểm tạo stack; ảnh 60 thể hiện stack CREATE_COMPLETE, Outputs và RDS Available. Ảnh 56 xác nhận SSM Online nhưng các EC2 status checks đang khởi tạo; dùng ảnh 61 để xác minh ứng dụng Recovery.
- Các ảnh 72–73 xác minh ba EC2 dừng; ảnh 75–76 xác minh ba RDS dừng tạm (giao diện danh sách ảnh 75 rút gọn chữ Stopped). Sinh viên xác nhận End Lab sau khi dừng máy, bộ ảnh hiện có chưa chứa ảnh giao diện sau End Lab.
- Đã rà soát cả 76 ảnh, giữ nguyên tệp công khai hiện có. Chỉ sử dụng ảnh chụp thực tế làm minh chứng, không thêm timestamp hoặc ảnh mô phỏng.

Xem [biên bản khảo sát](../../week03/docs/01-initial-review.md), [tích hợp và CloudWatch](../../week03/docs/02-integration-cloudwatch.md), [CloudFormation](../../week03/docs/03-cloudformation.md), [RPO](../../week03/docs/04-rpo-mysql.md), [mô phỏng chuyển hướng](../../week03/docs/05-route53-simulation.md) và [quản lý chi phí](../../week03/docs/06-cost-and-cleanup.md).
