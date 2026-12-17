# Kiểm thử S3 Cross-Region Replication ngày 17/12/2026

AI thao tác Console theo xác nhận của sinh viên. Trước khi thử, nguồn chưa có rule và bucket đích trống. Hai bucket đều bật Versioning. Quy tắc [dr-primary-to-oregon](../../evidence/week02/images/49-s3-crr-enabled.png) dùng LabRole, lọc prefix `dr/` từ dr-primary-huy-24110227 (us-east-1) tới dr-recovery-huy-24110227 (us-west-2). Giữ lớp lưu trữ nguồn. Không bật sao chép delete marker, đối tượng mã hóa bằng KMS, RTC hay Batch Operations.

## Tệp tạo sau khi bật CRR

[Tải lên](../../evidence/week02/images/50-s3-upload-success.png) `dr/week02-crr-20261217125503.txt` (56 byte, SSE-S3) với SHA-256 tính trước trên máy. Cả [nguồn](../../evidence/week02/images/53-sha256-source.png) và [đích](../../evidence/week02/images/54-sha256-west.png) khớp giá trị Base64 `tfc0cBq3Wf71vPoZqqT3LZk8OjRkuYyl6WRXfnhBn2c=`.

| Giờ UTC+7 | Quan sát |
|---|---|
| 12:56:41 | Last modified tại nguồn |
| 12:57:03 | Trang nguồn hiển thị PENDING trước khi tải lại |
| 12:57:17 | Sau khi tải lại, nguồn hiển thị [COMPLETED](../../evidence/week02/images/51-s3-source.png) |
| 12:57:23 | Xác nhận [REPLICA](../../evidence/week02/images/52-s3-west.png) ở đích |

Đã quan sát COMPLETED khoảng 36 giây sau Last modified. Thời gian này gồm cả thời gian kiểm tra. Hai bản có cùng Last modified nên không thể suy ra độ trễ chính xác bằng cách trừ hai trường này. Giờ quan sát lấy từ đồng hồ phiên kiểm thử.

## Tệp có trước quy tắc

Tệp `dr/50e020ff-c277-4e03-92d5-8e08c1364943.bin` gắn với [bản ghi MySQL](07-ec2-flask-deployment.md) đã tồn tại từ 11:25:25. Sau khi kiểm thử CRR, [Copy thủ công](../../evidence/week02/images/55-copy-result.png) thành công 1 tệp 69 byte, 0 lỗi. [Danh sách Oregon](../../evidence/week02/images/56-s3-west-files.png) ghi 12:59:00 cho tệp này. Chỉ tệp 56 byte dùng để đánh giá CRR. Cần kiểm tra lại nội dung tệp 69 byte khi chạy ứng dụng Recovery.
