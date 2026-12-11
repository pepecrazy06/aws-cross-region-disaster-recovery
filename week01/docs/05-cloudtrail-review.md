# Đối chiếu CloudTrail

**Trạng thái:** Chưa thu thập Event history của dự án.

CloudTrail Event history cung cấp sự kiện quản trị theo Region trong 90 ngày. Dùng dữ liệu này để bổ sung thời điểm API của lần thực hành 10/12/2026. Không tạo Trail mới hoặc thay đổi IAM.

## Các sự kiện cần đối chiếu

| Nhóm | Event name |
|---|---|
| VPC | CreateVpc, ModifyVpcAttribute |
| Subnet | CreateSubnet |
| IGW | CreateInternetGateway, AttachInternetGateway |
| Routing | CreateRouteTable, CreateRoute, AssociateRouteTable |
| Security Group | CreateSecurityGroup, AuthorizeSecurityGroupIngress |
| Tags | CreateTags |

Cách thu thập: AWS Console → CloudTrail → Event history → us-east-1 → lọc ngày 10/12 theo múi giờ hiển thị → lọc Event name hoặc Resource name. Đối chiếu ID tài nguyên với hồ sơ riêng. Lưu ảnh và event ID, thời gian UTC, Region, tên API, trạng thái; loại bỏ thông tin xác thực trước khi chia sẻ. Nếu bị AccessDenied, ghi nhận thông báo thực tế.

Chưa có bảng sự kiện thực tế; không tự điền ngày giờ API từ tên ảnh. CloudTrail xác nhận hành động của định danh AWS, không xác định người trực tiếp thao tác hoặc số giờ học.

Tham khảo: [AWS CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events-console.html).
