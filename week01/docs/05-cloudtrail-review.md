# Đối chiếu CloudTrail – tuần 01

**Ngày sự kiện:** 10/12/2026 · **Region:** us-east-1 · **Ngày thu thập:** 11/12/2026.

## Nguồn và phương pháp
Hai tệp Event history JSON/CSV được xuất từ AWS Console với bộ lọc sự kiện ghi. Cả hai có 118 bản ghi, 118 Event ID duy nhất; tập Event ID khớp nhau. Đối chiếu request/response của EC2 với ID VPC, subnet, route table, IGW, SG trong hồ sơ ảnh. Giờ UTC được cộng 7 giờ. Bản gốc lưu riêng; bảng dưới dùng tiền tố Event ID để đối chiếu, không chứa access key ID, email, IP cá nhân hoặc ID tài nguyên.

## Kết quả
32 sự kiện mạng khớp dự án: 31 API qua phiên voclabs của sinh viên và 1 sự kiện AWS tự tạo tài nguyên mặc định. Cả 32 không có trường errorCode. 86 sự kiện còn lại không tính vào kết quả mạng, gồm đăng nhập, thao tác quản trị/tự động của Lab và các dịch vụ khác. ConsoleLogin thành công lúc 13:35:35 và 22:54:58 (UTC+7).

| Giờ Việt Nam | Event name | Đối tượng / kết quả | Event ID (8 ký tự đầu) |
|---|---|---|---|
| 13:49:24 | CreateVpc | VPC chính, 10.10.0.0/16 | 9e817c89 |
| 13:49:24 | CreateVpcResourceCreation | AWS tự tạo main route table, NACL và default SG | ec6da457 |
| 13:49:25 | ModifyVpcAttribute | Bật DNS hostnames | f4d2f5a3 |
| 13:49:27 | CreateSubnet | Public 1, 10.10.1.0/24 | 1e6d63ad |
| 13:49:28 | CreateSubnet | Public 2, 10.10.2.0/24 | 250b5f43 |
| 13:49:29 | CreateSubnet | Private 1, 10.10.11.0/24 | bb849ee6 |
| 13:49:30 | CreateSubnet | Private 2, 10.10.12.0/24 | 2c48df55 |
| 13:49:30 | CreateInternetGateway | IGW chính | dd5ade47 |
| 13:49:30 | AttachInternetGateway | Gắn IGW vào VPC chính | 0a1f6a80 |
| 13:49:31 | CreateRouteTable | Public route table | 8c8c8998 |
| 13:49:31 | CreateRoute | 0.0.0.0/0 qua IGW | 4eb15e93 |
| 13:49:32 | AssociateRouteTable | Public 1 | 9378e974 |
| 13:49:32 | AssociateRouteTable | Public 2 | 9d5658a1 |
| 13:49:33 | CreateRouteTable | Private 1 route table | 8e6a2f05 |
| 13:49:33 | AssociateRouteTable | Private 1 | ad358521 |
| 13:49:34 | CreateRouteTable | Private 2 route table | 55b56580 |
| 13:49:34 | AssociateRouteTable | Private 2 | 4bc81ea2 |
| 13:56:56 | CreateTags | VPC | 2c2ad70f |
| 14:02:10 | CreateTags | Private subnet 2 | 73e44cfe |
| 14:03:13 | CreateTags | Public subnet 1 | cdf07122 |
| 14:05:18 | CreateTags | Private subnet 1 | 6b593dc9 |
| 14:07:02 | CreateTags | Public subnet 2 | 97b34c6e |
| 14:10:56 | CreateTags | Public route table | e16d8fba |
| 14:13:13 | CreateTags | Private 2 route table | a028dc21 |
| 14:17:05 | CreateTags | Private 1 route table | edbc498c |
| 14:24:03 | CreateTags | Main route table | aa6695db |
| 14:25:41 | CreateTags | IGW | d07293ce |
| 14:30:56 | CreateSecurityGroup | Web SG | 7b207b27 |
| 14:30:56 | AuthorizeSecurityGroupIngress | TCP 22 từ IP /32 và 80 từ mọi IPv4 | 42f341b3 |
| 14:38:06 | CreateTags | Web SG | 2e0c01fe |
| 14:46:07 | CreateSecurityGroup | DB SG, tags ngay khi tạo | ab1002ee |
| 14:46:08 | AuthorizeSecurityGroupIngress | TCP 3306 từ Web SG | f5a17daa |

11 sự kiện CreateTags và tags trong CreateSecurityGroup của DB xác nhận thẻ dự án trên 12 tài nguyên. Main route table tự sinh khi tạo VPC, không phải bảng được tạo bằng API CreateRouteTable riêng. Thời điểm trùng giây không xác định thứ tự chi tiết; cấu hình cuối được đối chiếu qua ảnh.

## IAM do Learner Lab cấp
CloudTrail ghi CreateInstanceProfile và AddRoleToInstanceProfile lúc 13:32:53 (Event ID 1b4ff638, df14bb94), xác nhận LabInstanceProfile và LabRole được nền tảng cấp. UpdateAssumeRolePolicy lúc 13:33:04 (70aa465d) có principal ec2.amazonaws.com, cloudformation.amazonaws.com, s3.amazonaws.com và backup.amazonaws.com trong trust policy. Đây là thao tác tự động của Lab, không phải sinh viên tạo hoặc sửa IAM. Trust không đồng nghĩa quyền CRR/Backup thực thi thành công; sẽ kiểm tra khi triển khai đúng giai đoạn. Các Lambda/CloudFormation tự động của Lab không phải sản phẩm dự án.

## Giới hạn
CloudTrail chỉ ghi sự kiện API trong phạm vi xuất dữ liệu us-east-1, không xác minh toàn bộ tài nguyên hai Region hoặc tổng thời lượng học. Không có bằng chứng triển khai S3, sao lưu hay khôi phục thuộc dự án trong các bản ghi này.

SHA-256 tệp JSON nguồn: `f372cde7d92eebf6b847a4849efd9e8334512ece7ef5043f0d018bd026d93b95`.

[Danh mục minh chứng](../../evidence/week01/README.md) · [Biên bản triển khai](03-deployment-record.md).

[Tệp CSV trích xuất 32 sự kiện dự án](../../evidence/week01/project-events.csv) (UTC, không chứa dữ liệu phiên).
