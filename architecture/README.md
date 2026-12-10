# Kiến trúc hệ thống mục tiêu

Chiến lược Backup & Restore. Vùng dự phòng chưa có EC2/RDS chạy thường trực. Đây là sơ đồ thiết kế, không phải bằng chứng triển khai hoàn tất.

```mermaid
flowchart TB
  U["Người dùng / máy kiểm thử"] --> DNS["Route 53 / mô phỏng failover"]
  subgraph EAST["Vùng chính · us-east-1"]
    subgraph V1["VPC 10.10.0.0/16 · 2 AZ"]
      E1["EC2 Flask · subnet công khai"]
      D1["RDS MySQL · subnet riêng tư"]
      E1 -->|"TCP 3306"| D1
    end
    S1["S3 nguồn · Versioning"]
    B1["AWS Backup · kho nguồn"]
  end
  subgraph WEST["Vùng dự phòng · us-west-2"]
    subgraph V2["VPC 10.20.0.0/16 · 2 AZ"]
      E2["EC2 khôi phục từ AMI"]
      D2["RDS khôi phục từ snapshot"]
      E2 -->|"TCP 3306"| D2
    end
    S2["S3 đích · Versioning"]
    B2["AWS Backup · kho dự phòng"]
  end
  DNS --> E1
  DNS -. "Failover sau khi sẵn sàng" .-> E2
  E1 -. "AMI Copy" .-> E2
  D1 -. "Snapshot Copy" .-> D2
  S1 -. "S3 CRR" .-> S2
  B1 -. "Backup Copy" .-> B2
  E1 --> S1
  E2 --> S2
  CW["CloudWatch · giám sát"] -.-> E1
  CF["CloudFormation · tái tạo khi cần"] -.-> E2
```

Tệp chỉnh sửa: [DR_Architecture.drawio](DR_Architecture.drawio). Có thể mở bằng diagrams.net. Các đường sao chép biểu diễn cơ chế dịch vụ AWS, không phải kết nối mạng trực tiếp.
