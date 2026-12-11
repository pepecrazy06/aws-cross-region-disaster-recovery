# Nghiên cứu dịch vụ và giới hạn Learner Lab

## Vai trò trong hệ thống

| Dịch vụ | Vai trò và cơ chế | Điều kiện / giới hạn cần kiểm chứng |
|---|---|---|
| VPC | Cô lập mạng; subnet theo AZ; route table quyết định đường đi; IGW kết nối Internet | Hai vùng dùng CIDR không chồng lấn; subnet có route IGW không tự bảo đảm EC2 có public IP |
| IAM | LabRole cấp quyền; instance profile chuyển role cho EC2 | Chỉ dùng tài nguyên IAM có sẵn; quyền PassRole, trust và quyền dịch vụ cần kiểm tra |
| EC2/EBS | Chạy ứng dụng Flask; AMI chứa thông tin khởi tạo instance và snapshot EBS liên quan | nano–large; tối đa 9 instance và 32 vCPU chạy đồng thời mỗi vùng; EBS gp2/gp3 tối đa 100 GB theo đề |
| RDS | Lưu bản ghi nghiệp vụ MySQL; snapshot để khôi phục DB mới | DB subnet group bao phủ ít nhất hai AZ; kiểm tra KMS, subnet và SG đích; endpoint thay đổi khi restore |
| S3 | Lưu tệp đính kèm; Versioning bảo toàn phiên bản; CRR sao chép đối tượng bất đồng bộ | Hai bucket bật Versioning; role replication có trust và quyền phù hợp; đối tượng trước khi bật replication cần xử lý riêng |
| AWS Backup | Backup vault, recovery point, job và copy liên vùng khi loại tài nguyên hỗ trợ | Kiểm tra quyền role, KMS, khả năng copy và retention; tránh sao lưu trùng không cần thiết |
| CloudFormation | Khai báo, tái tạo và cập nhật tài nguyên bằng template | Tham số hóa Region, AMI, subnet, SG, Key Pair; tài nguyên sẵn có cần được tham chiếu hoặc quản lý rõ |
| CloudWatch | Metrics, logs và alarm hỗ trợ phát hiện lỗi | Metric trạng thái EC2 không thay thế kiểm thử HTTP/DB; logs và alarm có thể tính phí |
| Route 53 | DNS failover hoặc mô phỏng chuyển hướng | Với private hosted zone, dùng phép kiểm tra thích hợp hoặc mô phỏng khi Lab giới hạn quyền; DNS cache ảnh hưởng thời gian chuyển hướng |
| CloudTrail | Tra cứu sự kiện quản trị để đối chiếu việc tạo/sửa tài nguyên | Event history theo Region, 90 ngày; chỉ phản ánh sự kiện AWS, không đo giờ cá nhân |

## Các giới hạn thiết kế
- Chỉ dùng us-east-1/us-west-2; không tạo IAM user/role.
- Không sử dụng NAT Gateway trong thiết kế mạng hiện tại. Máy chủ dự kiến ở subnet công khai; RDS ở subnet riêng tư.
- Bảo mật S3 dự kiến: Block Public Access, SSE-S3, Versioning; khóa riêng không đưa lên Git.
- Chi phí cần theo dõi: EC2, public IPv4, RDS, EBS/snapshot/AMI, S3 phiên bản và replication, AWS Backup, Route 53, CloudWatch. Dừng compute không loại bỏ mọi chi phí lưu trữ.
- Nếu quyền CRR hoặc AWS Backup không đáp ứng yêu cầu, ghi lỗi thực tế và trao đổi GVHD; không thay đổi IAM trái quy định.

## Tài liệu tham khảo
- [AWS VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html)
- [S3 replication requirements](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.html)
- [AWS Backup cross-Region copy](https://docs.aws.amazon.com/aws-backup/latest/devguide/cross-region-backup.html)
- [Route 53 private hosted zone failover](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html)
- [CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events-console.html)

Đây là nghiên cứu và thiết kế tuần 1, không phải kết quả triển khai các dịch vụ lõi.

Đối chiếu CloudTrail ngày 10/12 xác nhận trust của LabRole có S3 và AWS Backup, nhưng chưa kiểm tra quyền thực thi; xem [biên bản](05-cloudtrail-review.md).
