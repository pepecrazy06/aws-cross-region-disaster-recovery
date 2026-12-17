# Ứng dụng kiểm thử DR

AI hỗ trợ viết mã và kiểm thử cục bộ. [Đã kiểm thử trên EC2](../docs/07-ec2-flask-deployment.md). Chỉ dùng dữ liệu thử nghiệm. Gunicorn nghe trên loopback để hạn chế truy cập các chức năng ghi. Dùng chuyển hướng SSH thủ công khi diễn tập.

## Triển khai

1. Dùng Amazon Linux 2023, LabInstanceProfile và Web SG của vùng. Đảm bảo SSH chỉ từ IP quản trị /32, EC2 đi được tới S3, kho gói và RDS private qua TCP 3306. Chép thư mục week02 lên EC2, chạy từ đó với dòng kết thúc LF.
2. Chạy `sudo bash scripts/install.sh`. Đặt biến HOST bằng endpoint của dr-primary-db. Chạy lệnh sau đúng một lần trên Primary. Mật khẩu admin và mật khẩu mới cho drapp được nhập ẩn qua TTY. Giữ riêng mật khẩu drapp cho Recovery.

```bash
sudo /opt/dr/venv/bin/python scripts/bootstrap.py "$HOST" init
bash scripts/smoke-test.sh
```

3. Sau reboot hoặc khi restore snapshot sang dr-recovery-db, đặt HOST theo endpoint thực tế rồi chạy `sudo /opt/dr/venv/bin/python scripts/bootstrap.py "$HOST" resume` với mật khẩu drapp. Script ghi /run/dr.env và khởi động service. Không dùng init lần hai. Không đặt AWS keys. /run là bộ nhớ tạm, cần cấp lại file rồi restart sau mỗi lần boot. Unit đã enable, chỉ chạy được khi file này có mặt. Trước khi tạo AMI kiểm tra không có bí mật trên đĩa, file swap, lịch sử shell hoặc khóa SSH riêng.
4. Từ máy sinh viên chạy `ssh -i KEY.pem -N -L 8000:127.0.0.1:8000 ec2-user@PUBLIC_IP` với khóa vùng tương ứng. Mở http://127.0.0.1:8000. /health kiểm tra tiến trình, /ready thử SELECT và ListObjectsV2. Kiểm tra ghi và tải tệp nhỏ hơn 1 MiB riêng. Dùng một tệp nhỏ cho mỗi mốc, ghi UUID tệp vào ghi chú MySQL để đối chiếu.
5. Lưu /inventory trước sự cố và sau khi chuyển tunnel sang Recovery, trước khi ghi thêm. So sánh UUID, tải lại từng tệp và đối chiếu SHA-256 với danh mục nguồn. UTC là giờ ứng dụng trước lệnh ghi, cần ghi riêng thời điểm xác nhận thành công. Không dùng LastModified của bản sao để suy ra RPO. Chỉ kết thúc đo RTO khi cả đọc, ghi và kiểm tra tệp ở Recovery đều thành công.

## Kiểm thử cục bộ

Từ thư mục app trong môi trường ảo, chạy `python -m pip install -r requirements.txt` rồi `python -m unittest -v`. Test dùng mock MySQL và S3. Script smoke-test chỉ đọc và in kết quả, cần kiểm tra nội dung trước khi chia sẻ.
