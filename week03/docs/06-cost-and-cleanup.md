# 06 — Kiểm kê tài nguyên và chi phí cuối phiên

Ngày 21/12/2026, sau khi kiểm thử tích hợp, CloudWatch, CloudFormation, mô phỏng chuyển hướng và RPO MySQL.

## 1. Trạng thái cuối buổi

Lúc 12:42:19 UTC, dừng tiến trình lấy mẫu CloudWatch đã chạy giới hạn trong phiên. Kiểm tra EC2 và RDS hai vùng, có hai EC2 Running và hai RDS Available (Primary và stack IaC), còn EC2/RDS Recovery Tuần 2 đã stopped. [Ảnh 68](../../evidence/week03/images/68-resource-inventory-before-stop.png).

Lúc 12:42:36 UTC, gửi lệnh Stop tới RDS Primary, RDS mới và EC2 mới; AWS chấp nhận ở trạng thái stopping. [Ảnh 69](../../evidence/week03/images/69-stop-rds-and-recovery-ec2.png). Lúc 12:43:08 UTC, EC2 Primary nhận yêu cầu Stop ([ảnh 71](../../evidence/week03/images/71-primary-ec2-stopping.png)). Kiểm tra lại trên Console sau khi các yêu cầu hoàn tất.

| Region | Tài nguyên | Trạng thái xác minh |
|---|---|---|
| us-east-1 | EC2 dr-primary-web | Stopped ([ảnh 73](../../evidence/week03/images/73-primary-ec2-stopped.png)) |
| us-east-1 | RDS dr-primary-db | Stopped temporarily ([ảnh 76](../../evidence/week03/images/76-primary-rds-stopped.png)) |
| us-west-2 | Hai EC2 dr-recovery-web, dr-recovery-week03-web | Stopped ([ảnh 72](../../evidence/week03/images/72-recovery-ec2-both-stopped.png)) |
| us-west-2 | Hai RDS dr-recovery-db, dr-recovery-week03-db | Stopped temporarily ([ảnh 75](../../evidence/week03/images/75-recovery-rds-both-stopped.png)) |

Giữ stack `dr-recovery-week03` CREATE_COMPLETE, AMI và dữ liệu S3 phục vụ kiểm thử tiếp theo. Bốn snapshot manual Tuần 3 (A và B ở mỗi vùng) đều Available, mã hóa theo kiểm tra lúc 12:42:52 UTC. Ba EBS volume gp3 8 GiB (mỗi EC2 một volume) được giữ lại, tổng 24 GiB. [Ảnh 70](../../evidence/week03/images/70-retained-snapshots-ebs-stack.png).

## 2. Ngân sách và End Lab

Learner Lab hiển thị **Used $4 of $50** khi kiểm tra cuối phiên, so với 3,9 USD ở đầu phiên chiều tối ([ảnh 74](../../evidence/week03/images/74-lab-final-budget.png)). Đây là ngân sách đã sử dụng theo giao diện tại thời điểm quan sát, có thể cập nhật trễ. Chi phí cuối dự án sẽ được tổng hợp ở Tuần 4.

Đã xác minh đủ 3 EC2 Stopped và 3 RDS Stopped temporarily qua Console. Sau khi các trạng thái dừng đã được kiểm tra, sinh viên xác nhận đã trực tiếp bấm End Lab ngày 21/12/2026. Xác nhận End Lab được ghi theo lời sinh viên; bộ 76 ảnh chưa có ảnh giao diện sau thao tác này.

Chi phí lưu trữ EBS, RDS, snapshots và S3 còn phát sinh khi giữ dữ liệu. RDS dừng tối đa 7 ngày liên tiếp nếu không được khởi động lại thủ công. Kiểm tra trạng thái khi mở Lab tiếp theo. Việc dọn tài nguyên cuối đồ án nằm trong Tuần 4. [AWS RDS Stop DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_StopInstance.html) · [Amazon EC2 instance lifecycle](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html).
