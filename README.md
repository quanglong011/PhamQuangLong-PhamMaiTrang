## Thành viên nhóm
Phạm Quang Long (MSV:261021004168)

Phạm Mai Trang (MSV:261021005135)

# # Chọn hạng thẻ thành viên phòng gym

## 2. Mô tả bài toán
Chương trình giúp khách chọn hạng thẻ và tính tiền đăng ký.

**Nhận vào:**
- Hạng thẻ: 1 (Đồng), 2 (Bạc) hoặc 3 (Vàng)
- Số tháng đăng ký: số nguyên lớn hơn 0

**Trả ra:** hóa đơn gồm hạng thẻ, số tháng và tổng tiền.

| Hạng | Giá mỗi tháng | Quyền lợi |
|------|---------------|-----------|
| Đồng | 300.000 VNĐ | Tập gym |
| Bạc  | 500.000 VNĐ | Gym + yoga |
| Vàng | 800.000 VNĐ | Gym + yoga + xông hơi |

## 3. Sơ đồ gọi hàm
```
main()
├── hien_thi_bang_gia()
├── chon_hang_the()
├── nhap_so_thang()
├── lay_thong_tin_the(lua_chon)
├── tinh_tong_tien(gia_thang, so_thang)
└── in_hoa_don(ten_the, so_thang, tong_tien)
```

## 4. Cách chạy
```
python main.py
```

