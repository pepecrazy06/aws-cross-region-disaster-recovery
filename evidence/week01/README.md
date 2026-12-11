# Danh mục minh chứng tuần 01

Ngày thực hành: 10/12/2026. Đã nhận 37 ảnh (12 ảnh ban đầu, 25 ảnh bổ sung). Ảnh được tách từ ZIP sinh viên đã tải lên GitHub và giữ nguyên byte nội dung.

| Nhóm minh chứng | Nội dung kiểm chứng |
|---|---|
| VPC | Details, CIDR 10.10.0.0/16, DNS, Resource Map, Tags |
| Subnet | 4 subnet, CIDR, 2 AZ, Tags từng subnet |
| Route table | Public, Private 1, Private 2, Main; Routes và Tags |
| Internet Gateway | Attached và Tags |
| Web Security Group | Details, Inbound, Outbound, Tags |
| DB Security Group | Details, Inbound TCP 3306 từ Web SG, Outbound, Tags |
| IAM | LabRole Permissions, Trust relationships (một phần), Instance Profile ARN |
| Chi phí | Learner Lab phiên đầu $0/$50; Console Cost and Usage tháng hiện tại $0.00 |
| Trạng thái Lab | End Lab phiên đầu và cấu hình vẫn tồn tại sau khi mở lại |

Một số ảnh trùng nội dung; lựa chọn ảnh rõ nhất khi trình bày. Chưa có thời gian chụp hiển thị rõ trên nhiều ảnh, và một ảnh Private Route Table 2 thiếu thanh Region. Ảnh IAM hiển thị Global; ngày tạo role không phải thời gian chụp. Cần lưu bản gốc để đối chiếu và bổ sung chứng cứ thời gian theo yêu cầu GVHD.

Xem [danh mục tên tệp và mốc thời gian nguồn](Image_Index.md). Ảnh minh chứng xem trực tiếp trong [images/](images/).

Đối chiếu theo từng tiêu chí: [Bảng kiểm tra nền tảng](../../week01/docs/04-validation-results.md) và [Biên bản triển khai](../../week01/docs/03-deployment-record.md).

CloudTrail thu thập ngày 11/12/2026: JSON/CSV cùng 118 Event ID; [bảng đối chiếu 32 sự kiện mạng](../../week01/docs/05-cloudtrail-review.md). Tệp thô chứa định danh và dữ liệu phiên nên lưu riêng, không công khai.

## Minh chứng bổ sung 11/12/2026

| ID | Nội dung | Tệp minh chứng (xem trong images/) |
|---|---|---|
| S3-01 | Danh sách hai bucket và thời điểm tạo | image(20261211-062849).webp |
| S3-02 | Primary Region, Versioning | image(20261211-062935).webp |
| S3-03 | Primary Tags, SSE-S3 | image(20261211-062945).webp |
| S3-04 | Primary Block Public Access On | image(20261211-063000).webp |
| S3-05 | Recovery Region, Versioning | image(20261211-063020).webp |
| S3-06 | Recovery Tags, SSE-S3 | image(20261211-063027).webp |
| S3-07 | Recovery Block Public Access On | image(20261211-063038).webp |
| COST-01 | EC2 Instances us-east-1 | image(20261211-061010).webp |
| COST-02 | EC2 Instances us-west-2 | image(20261211-061105).webp |
| COST-03 | EC2 Dashboard us-west-2 | image(20261211-061142).webp |
| COST-04 | EC2 Dashboard us-east-1 | image(20261211-061218).webp |
| COST-05 | Console Cost and Usage | image(20261211-061250).webp |
| COST-06 | Learner Lab Used $0 of $50 | image(20261211-061357).webp |

Mốc tạo bucket đọc từ Console, không phải thời gian chụp. Một số ảnh không có thanh Account ID/Region.
| ID | Nội dung | Tệp minh chứng (xem trong images/) |
|---|---|---|
| KEY-01 | Key Pair RSA us-west-2, tạo thành công | image(20261211-063832).webp |
| KEY-02 | Manage tags: 5 thẻ; đã lưu theo xác nhận của sinh viên | image(20261211-063917).webp |
| COST-07 | Cost and Usage sau tạo S3/Key Pair | image(20261211-063956).webp |
| COST-08 | Learner Lab trước End Lab | image(20261211-064003).webp |
| COST-09 | End Lab thành công, $0/$50, 00:00 | image(20261211-064016).webp |

## Dữ liệu log đối chiếu
[project-events.csv](project-events.csv): 32 sự kiện mạng ngày 10/12/2026, us-east-1, trích từ JSON CloudTrail gốc; thời gian UTC, tên sự kiện, Event ID và errorCode. Không chứa định danh phiên, IP hay request/response. Bản log thô lưu riêng.

## Ảnh xem trực tiếp

Tổng cộng 56 ảnh được tách từ ZIP, không sửa nội dung. Các ảnh giữ thông tin hiển thị của AWS Console để đối chiếu; một số ảnh thiếu thời gian chụp hoặc thanh Region. Không dùng tên tệp làm thời gian thao tác AWS.

- [01_VPC_Details.webp](images/01_VPC_Details.webp)
- [02_VPC_ResourceMap.webp](images/02_VPC_ResourceMap.webp)
- [03_Subnets_CIDR.webp](images/03_Subnets_CIDR.webp)
- [04_PrivateRT2_Routes.webp](images/04_PrivateRT2_Routes.webp)
- [05_PrivateRT1_Routes.webp](images/05_PrivateRT1_Routes.webp)
- [06_PublicRT_Routes.webp](images/06_PublicRT_Routes.webp)
- [07_MainRT_Routes.webp](images/07_MainRT_Routes.webp)
- [08_InternetGateway_Details.webp](images/08_InternetGateway_Details.webp)
- [09_WebSG_Details.webp](images/09_WebSG_Details.webp)
- [10_DBSG_Details.webp](images/10_DBSG_Details.webp)
- [11_PrivateSubnet2_Tags.webp](images/11_PrivateSubnet2_Tags.webp)
- [12_PublicSubnet1_Tags.webp](images/12_PublicSubnet1_Tags.webp)
- [13_PrivateSubnet1_Tags.webp](images/13_PrivateSubnet1_Tags.webp)
- [14_PublicSubnet2_Tags.webp](images/14_PublicSubnet2_Tags.webp)
- [15_Console_Cost.webp](images/15_Console_Cost.webp)
- [16_DBSG_Outbound.webp](images/16_DBSG_Outbound.webp)
- [17_WebSG_Outbound.webp](images/17_WebSG_Outbound.webp)
- [18_DBSG_Tags.webp](images/18_DBSG_Tags.webp)
- [19_PrivateRT2_Tags.webp](images/19_PrivateRT2_Tags.webp)
- [20_PrivateRT1_Tags.webp](images/20_PrivateRT1_Tags.webp)
- [21_PublicRT_Tags.webp](images/21_PublicRT_Tags.webp)
- [22_MainRT_Tags.webp](images/22_MainRT_Tags.webp)
- [23_IAM_LabRole_Permissions.webp](images/23_IAM_LabRole_Permissions.webp)
- [24_IAM_LabRole_Trust.webp](images/24_IAM_LabRole_Trust.webp)
- [25_IAM_InstanceProfile.webp](images/25_IAM_InstanceProfile.webp)
- [CloudTrail_EventHistory.webp](images/CloudTrail_EventHistory.webp)
- [COST-01_image(20261211-061010).webp](images/COST-01_image%2820261211-061010%29.webp)
- [COST-02_image(20261211-061105).webp](images/COST-02_image%2820261211-061105%29.webp)
- [COST-03_image(20261211-061142).webp](images/COST-03_image%2820261211-061142%29.webp)
- [COST-04_image(20261211-061218).webp](images/COST-04_image%2820261211-061218%29.webp)
- [COST-05_image(20261211-061250).webp](images/COST-05_image%2820261211-061250%29.webp)
- [COST-06_image(20261211-061357).webp](images/COST-06_image%2820261211-061357%29.webp)
- [COST-07_image(20261211-063956).webp](images/COST-07_image%2820261211-063956%29.webp)
- [COST-08_image(20261211-064003).webp](images/COST-08_image%2820261211-064003%29.webp)
- [COST-09_image(20261211-064016).webp](images/COST-09_image%2820261211-064016%29.webp)
- [KEY-01_image(20261211-063832).webp](images/KEY-01_image%2820261211-063832%29.webp)
- [KEY-02_image(20261211-063917).webp](images/KEY-02_image%2820261211-063917%29.webp)
- [S3-01_image(20261211-062849).webp](images/S3-01_image%2820261211-062849%29.webp)
- [S3-02_image(20261211-062935).webp](images/S3-02_image%2820261211-062935%29.webp)
- [S3-03_image(20261211-062945).webp](images/S3-03_image%2820261211-062945%29.webp)
- [S3-04_image(20261211-063000).webp](images/S3-04_image%2820261211-063000%29.webp)
- [S3-05_image(20261211-063020).webp](images/S3-05_image%2820261211-063020%29.webp)
- [S3-06_image(20261211-063027).webp](images/S3-06_image%2820261211-063027%29.webp)
- [S3-07_image(20261211-063038).webp](images/S3-07_image%2820261211-063038%29.webp)
- [W01_07_EAST_ResourceMap_A.png](images/W01_07_EAST_ResourceMap_A.png)
- [W01_07_EAST_ResourceMap_B.png](images/W01_07_EAST_ResourceMap_B.png)
- [W01_10_EAST_MainRouteTable.png](images/W01_10_EAST_MainRouteTable.png)
- [W01_11_EAST_InternetGateway.png](images/W01_11_EAST_InternetGateway.png)
- [W01_12_EAST_WebSecurityGroup_Inbound_A.png](images/W01_12_EAST_WebSecurityGroup_Inbound_A.png)
- [W01_12_EAST_WebSecurityGroup_Inbound_B.png](images/W01_12_EAST_WebSecurityGroup_Inbound_B.png)
- [W01_12_EAST_WebSecurityGroup_Outbound.png](images/W01_12_EAST_WebSecurityGroup_Outbound.png)
- [W01_12_EAST_WebSecurityGroup_Tags.png](images/W01_12_EAST_WebSecurityGroup_Tags.png)
- [W01_13_EAST_DBSecurityGroup_Inbound.png](images/W01_13_EAST_DBSecurityGroup_Inbound.png)
- [W01_13_EAST_DBSecurityGroup_Outbound_Partial.png](images/W01_13_EAST_DBSecurityGroup_Outbound_Partial.png)
- [W01_33_EAST_VPC_Tags.png](images/W01_33_EAST_VPC_Tags.png)
- [W01_Cost_Session01_20261210.png](images/W01_Cost_Session01_20261210.png)

## Log CloudTrail
- [32 sự kiện dự án](project-events.csv): đã đối chiếu lại Event ID, thời gian và tên sự kiện với CSV trong ZIP.
- [118 sự kiện đã lược bỏ dữ liệu phiên](cloudtrail-events.csv): giữ thời gian, tên API, nguồn, Region, Event ID, errorCode; không phải log JSON thô.
