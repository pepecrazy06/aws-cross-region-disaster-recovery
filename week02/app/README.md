# Ứng dụng kiểm thử DR

AI hỗ trợ viết mã và kiểm thử cục bộ. Chưa xác minh trên EC2. Chỉ dùng dữ liệu thử nghiệm. Gunicorn nghe trên loopback để hạn chế truy cập các chức năng ghi. Dùng chuyển hướng SSH thủ công khi diễn tập.

## Triển khai

1. Dùng Amazon Linux 2023, LabInstanceProfile và Web SG của vùng. Đảm bảo SSH chỉ từ IP quản trị /32, EC2 đi được tới S3, kho gói và RDS private qua TCP 3306. Chép thư mục week02 lên EC2, chạy từ đó với dòng kết thúc LF.
2. Chạy `sudo bash scripts/install.sh`. Trên Primary đặt biến shell HOST bằng endpoint RDS và chạy một lần lệnh bên dưới. Nhập mật khẩu admin khi được hỏi. Lưu riêng mật khẩu ngẫu nhiên của drapp trong kết quả, không chụp màn hình. Recovery dùng tài khoản đã khôi phục từ snapshot.

```bash
mariadb --host="$HOST" --ssl-ca=/opt/dr/global-bundle.pem --ssl-verify-server-cert -u admin -p < scripts/init-db.sql
sudo install -m 600 app/.env.example /run/dr.env
sudo nano /run/dr.env
sudo systemctl restart dr
bash scripts/smoke-test.sh
```

3. Điền DB_HOST và DB_PASSWORD của drapp trong file runtime, dùng quy tắc trích dẫn EnvironmentFile của systemd. Chỉ định AWS_REGION và S3_BUCKET đúng vùng. Ở Oregon dùng us-west-2 và dr-recovery-huy-24110227. Không đặt AWS keys. /run là bộ nhớ tạm, cần cấp lại file rồi restart sau mỗi lần boot. Unit đã enable, chỉ chạy được khi file này có mặt. Trước khi tạo AMI kiểm tra không có bí mật trên đĩa, file swap, lịch sử shell hoặc khóa SSH riêng.
4. Từ máy sinh viên chạy `ssh -i KEY.pem -N -L 8000:127.0.0.1:8000 ec2-user@PUBLIC_IP` với khóa vùng tương ứng. Mở http://127.0.0.1:8000. /health kiểm tra tiến trình, /ready thử SELECT và ListObjectsV2. Kiểm tra ghi và tải tệp nhỏ hơn 1 MiB riêng. Dùng một tệp nhỏ cho mỗi mốc, ghi UUID tệp vào ghi chú MySQL để đối chiếu.
5. Lưu /inventory trước sự cố và sau khi chuyển tunnel sang Recovery, trước khi ghi thêm. So sánh UUID, tải lại từng tệp và đối chiếu SHA-256 với danh mục nguồn. UTC là giờ ứng dụng trước lệnh ghi, cần ghi riêng thời điểm xác nhận thành công. Không dùng LastModified của bản sao để suy ra RPO. Chỉ kết thúc đo RTO khi cả đọc, ghi và kiểm tra tệp ở Recovery đều thành công.

## Kiểm thử cục bộ

Từ thư mục app trong môi trường ảo, chạy `python -m pip install -r requirements.txt` rồi `python -m unittest -v`. Test dùng mock MySQL và S3. Script smoke-test chỉ đọc và in kết quả, cần kiểm tra nội dung trước khi chia sẻ.
