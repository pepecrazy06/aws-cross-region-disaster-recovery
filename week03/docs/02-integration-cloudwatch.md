# 02 — Tích hợp và giám sát Flask bằng CloudWatch

Ngày 21/12/2026. Các mốc kiểm thử dùng giờ UTC. Bám theo hạng mục 2 và 3 trong [kế hoạch Tuần 3](../../week02/docs/13-week03-plan.md).

## 1. Kiểm tra sau khi mở lại Lab

Learner Lab Ready và hiển thị ngân sách đã sử dụng 3,9/50 USD. Account ID 156751526436.

| Tài nguyên | Kết quả quan sát |
|---|---|
| EC2 Primary | Running, 3/3 checks passed ([ảnh 17](../../evidence/week03/images/17-primary-ec2-running.png)) |
| RDS Primary | Stopped temporarily ([ảnh 18](../../evidence/week03/images/18-primary-rds-stopped.png)) |
| EC2 Recovery | Stopped ([ảnh 20](../../evidence/week03/images/20-recovery-ec2-stopped.png)) |
| RDS Recovery | Stopped temporarily ([ảnh 19](../../evidence/week03/images/19-recovery-rds-stopped.png)) |

[Ngân sách đầu phiên](../../evidence/week03/images/16-evening-lab-budget.png).

Đã kết nối EC2 Primary bằng SSM. Lúc 11:40:06 UTC, `dr.service` đang `activating`, `SubState=auto-restart`, `Result=resources`. Kiểm tra tồn tại của `/run/dr.env` trả về `runtime-config-missing` và `/health` bị từ chối kết nối. [Ảnh 21](../../evidence/week03/images/21-primary-runtime-check.png).

## 2. Chuẩn bị triển khai CloudWatch

Lúc 11:40:29 UTC, truy vấn theo tên cho thấy chưa có alarm `dr-primary-flask-ready` và log group `/dr-week03/flask`. Thư viện boto3 trong môi trường Python của ứng dụng là phiên bản 1.42.97. [Ảnh 22](../../evidence/week03/images/22-cloudwatch-precheck.png).

Chuẩn bị [script kiểm tra `/ready`](../scripts/probe_flask.py). Script kiểm tra HTTP nội bộ, xác nhận đúng Region và kết quả đọc MySQL, liệt kê S3. Khi được chạy với tùy chọn `--publish`, script gửi giá trị 1 hoặc 0 vào metric `DisasterRecovery/Flask` / `AppReady` theo phản hồi thực tế. Tùy chọn `--log` gửi timestamp, Region, trạng thái HTTP và giá trị readiness. Thử logic cục bộ với bốn tình huống (thành công, Region sai, lỗi kết nối, HTTP 503) đã đạt.

## 3. Triển khai CloudWatch trên AWS

Sau khi sinh viên yêu cầu thực hiện toàn bộ hạng mục Tuần 3, bật RDS Primary đã có ([ảnh 23](../../evidence/week03/images/23-primary-rds-starting.png)). Lúc 11:45:02 UTC, tạo log group `/dr-week03/flask`, retention 1 ngày, log stream `i-0f968ef4505a5d3a5`, và alarm `dr-primary-flask-ready`. Lệnh AWS trả về thành công ([ảnh 24](../../evidence/week03/images/24-cloudwatch-create-result.png)).

| Thông số alarm | Giá trị |
|---|---|
| Region | us-east-1 |
| Namespace / metric | `DisasterRecovery/Flask` / `AppReady` |
| Dimension | InstanceId của Primary |
| Statistic / Period | Minimum, 60 giây |
| Điều kiện | < 1, 1/1 datapoint |
| Treat missing data | missing |
| ActionsEnabled | false |

Mẫu probe lúc 11:45:18.376567 UTC nhận lỗi kết nối (`http_status=0`, `ready=0`). CloudWatch trả về `Metric accepted` và `Log accepted`. Lệnh đọc log stream trả lại đúng bản ghi. [Ảnh 25](../../evidence/week03/images/25-flask-down-probe.png) · [Ảnh 26](../../evidence/week03/images/26-cloudwatch-down-log.png).

Lúc 11:46:17 UTC, API gắn tags `Project=DisasterRecovery`, `Owner=ThaiNhutHuy` thành công cho alarm và log group. [Ảnh 27](../../evidence/week03/images/27-cloudwatch-tag-and-status.png).

CloudWatch ghi sự kiện chuyển từ `INSUFFICIENT_DATA` sang `ALARM` lúc **11:46:22.374 UTC**. Kiểm tra lúc 11:48:00 UTC xác nhận alarm ở ALARM do datapoint 0,0 của chu kỳ 11:45 UTC nhỏ hơn 1,0. Lúc 11:48:34.995015 UTC, probe tiếp tục nhận `ready=0` và gửi thành công. [Ảnh 29](../../evidence/week03/images/29-alarm-state-rds.png) · [Ảnh 31](../../evidence/week03/images/31-cloudwatch-alarm-history.png).

RDS Primary đã Available lúc 11:49:09 UTC. Sinh viên nhập lại mật khẩu `drapp` trực tiếp bằng chế độ resume. Lúc 12:12:34.470015 UTC, [script kiểm tra](../scripts/check_dr.py) xác nhận `/health` status ok, `/ready` đọc MySQL, liệt kê S3, đọc được 2 bản ghi và tải lại 2 tệp `.bin` có SHA-256 trùng metadata. [Ảnh 32](../../evidence/week03/images/32-primary-integration-pass.png).

Lúc 12:12:19.195675 UTC, probe gửi `http_status=200`, `ready=1`. Lịch sử alarm ghi chuyển từ ALARM sang INSUFFICIENT_DATA lúc 11:55:22.376 UTC trong khoảng chưa có mẫu, rồi **OK** lúc 12:13:22.372 UTC sau khi đọc được giá trị 1. Kiểm tra và gửi thêm mẫu 1 lúc 12:13:56.633594 UTC thành công. [Ảnh 33](../../evidence/week03/images/33-cloudwatch-ok.png).

Kiểm tra CloudWatch lúc 12:17:46 UTC hiển thị điểm 0 tại 11:45, 11:48 và điểm 1 tại 12:12, 12:13, 12:15 UTC. Log group có retention 1 ngày. [Ảnh 39](../../evidence/week03/images/39-cloudwatch-metric-log-retention.png).

Lúc 12:18:10 UTC, bắt đầu tiến trình lấy mẫu mỗi khoảng 60 giây, giới hạn tối đa 40 lượt trong phiên kiểm thử. Lần đầu ghi `ready=1` và được metric, log chấp nhận. Tiến trình dùng probe đã kiểm thử, không có lịch chạy tự động sau khởi động lại. [Ảnh 40](../../evidence/week03/images/40-cloudwatch-bounded-probe-series.png).

## 4. Kiểm thử cảnh báo có kiểm soát

| Thời gian UTC | Trạng thái quan sát |
|---|---|
| 12:30:29.360 | Tạm dừng Flask, đã đặt timer tự khởi động sau 150 giây. Probe đo `ready=0`, HTTP không kết nối được ([ảnh 50](../../evidence/week03/images/50-rpo-t0-and-flask-down.png)) |
| 12:31:22.374 | CloudWatch chuyển từ OK sang ALARM, xác nhận datapoint 0 trong chu kỳ 12:30 ([ảnh 52](../../evidence/week03/images/52-cloudwatch-alarm-and-cfn-events.png)) |
| 12:32:16.279 | Sau yêu cầu khởi động lại, hai lần curl tức thời chưa kết nối được trong lúc Gunicorn khởi động, probe sau đó trả HTTP 200, ready=1 ([ảnh 53](../../evidence/week03/images/53-primary-start-probe-restored.png)) |
| 12:32:26.112 | Script kiểm tra sau phục hồi trả health ok, mysql read, s3 list, kiểm tra hash hai tệp thành công ([ảnh 54](../../evidence/week03/images/54-primary-restored-stack-ids.png)) |
| 12:33:22.375 | CloudWatch chuyển từ ALARM sang OK; lần đọc lúc 12:34:04 xác nhận OK ([ảnh 58](../../evidence/week03/images/58-cloudwatch-controlled-ok-alarm-ok.png)) |

Kết quả kiểm thử **OK → ALARM → OK** theo phản hồi thực tế của Flask. Alarm không có hành động gửi thông báo, không sửa SSH hoặc IAM. Primary đã phục vụ lại trong khi CloudFormation tiếp tục tạo Recovery.
