"""
Chương trình chọn hạng thẻ thành viên phòng gym.
Nhập hạng thẻ và số tháng tập, chương trình tính tổng tiền.
"""


# ----- Hàm 1: Hiển thị bảng giá -----
def hien_thi_bang_gia():
    """In bảng giá các hạng thẻ ra màn hình.

    Args:
        Không có.

    Returns:
        None
    """
    print("===== BẢNG GIÁ THẺ PHÒNG GYM =====")
    print("1. Đồng : 300000 VNĐ/tháng (tập gym)")
    print("2. Bạc  : 500000 VNĐ/tháng (gym + lớp yoga)")
    print("3. Vàng : 800000 VNĐ/tháng (gym + yoga + xông hơi)")


# ----- Hàm 2: Chọn hạng thẻ -----
def chon_hang_the():
    """Yêu cầu người dùng chọn hạng thẻ cho đến khi chọn đúng.

    Args:
        Không có.

    Returns:
        str: Lựa chọn "1", "2" hoặc "3".
    """
    lua_chon = input("Chọn hạng thẻ (1/2/3): ")
    while lua_chon != "1" and lua_chon != "2" and lua_chon != "3":
        lua_chon = input("Sai rồi, hãy nhập 1, 2 hoặc 3: ")
    return lua_chon


# ----- Hàm 3: Nhập số tháng -----
def nhap_so_thang():
    """Yêu cầu người dùng nhập số tháng là số nguyên lớn hơn 0.

    Args:
        Không có.

    Returns:
        int: Số tháng đăng ký.
    """
    so_thang = input("Nhập số tháng muốn đăng ký: ")
    while not so_thang.isdecimal() or int(so_thang) == 0:
        so_thang = input("Sai rồi, hãy nhập số nguyên lớn hơn 0: ")
    return int(so_thang)


# ----- Hàm 4: Lấy thông tin hạng thẻ -----
def lay_thong_tin_the(lua_chon):
    """Lấy tên và giá của hạng thẻ đã chọn.

    Args:
        lua_chon (str): "1", "2" hoặc "3".

    Returns:
        tuple: (tên hạng thẻ, giá một tháng).
    """
    if lua_chon == "1":
        return "Đồng", 300000
    elif lua_chon == "2":
        return "Bạc", 500000
    else:
        return "Vàng", 800000


# ----- Hàm 5: Tính tổng tiền -----
def tinh_tong_tien(gia_thang, so_thang):
    """Tính tổng tiền phải trả.

    Args:
        gia_thang (int): Giá thẻ một tháng.
        so_thang (int): Số tháng đăng ký.

    Returns:
        int: Tổng tiền (VNĐ).
    """
    return gia_thang * so_thang


# ----- Hàm 6: In hóa đơn -----
def in_hoa_don(ten_the, so_thang, tong_tien):
    """In hóa đơn đăng ký.

    Args:
        ten_the (str): Tên hạng thẻ.
        so_thang (int): Số tháng đăng ký.
        tong_tien (int): Tổng tiền (VNĐ).

    Returns:
        None
    """
    print("===== HÓA ĐƠN =====")
    print("Hạng thẻ :", ten_the)
    print("Số tháng :", so_thang)
    print("Tổng tiền:", tong_tien, "VNĐ")


# ----- Hàm chính -----
def main():
    """Chạy chương trình theo từng bước.

    Args:
        Không có.

    Returns:
        None
    """
    hien_thi_bang_gia()
    lua_chon = chon_hang_the()
    so_thang = nhap_so_thang()
    ten_the, gia_thang = lay_thong_tin_the(lua_chon)
    tong_tien = tinh_tong_tien(gia_thang, so_thang)
    in_hoa_don(ten_the, so_thang, tong_tien)


if __name__ == "__main__":
    main()
