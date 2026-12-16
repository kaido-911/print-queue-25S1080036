GIA_TRANG = 1400
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi


def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True


def xem_hang_doi():
    tong_trang = 0
    for stt, lenh in enumerate(hang_doi, start=1):
        print(f"{stt}. {lenh['ma_sv']} - {lenh['so_trang']} trang")
        tong_trang += lenh["so_trang"]
    return tong_trang


def in_tiep():
    global giay_con
    if not hang_doi:
        return -1
    lenh_dau = hang_doi[0]
    if giay_con < lenh_dau["so_trang"]:
        return -1
    hang_doi.pop(0)
    giay_con -= lenh_dau["so_trang"]
    return lenh_dau["so_trang"] * GIA_TRANG


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
    print("Gửi lệnh SV1 (5 trang - hợp lệ):", gui_lenh_in("25S1080036", 5))
    print("Gửi lại SV1 (trùng hàng đợi):", gui_lenh_in("25S1080036", 3))
    print("Gửi SV2 (0 trang - không hợp lệ):", gui_lenh_in("25S1020001", 0))
    print("Gửi SV2 (25 trang - vượt tối đa):", gui_lenh_in("25S1020001", 25))
    print("Gửi lệnh SV2 (12 trang - hợp lệ):", gui_lenh_in("25S1020002", 12))
    tong_trang = xem_hang_doi()
    print("Tổng số trang đang chờ in:", tong_trang)

    print("In tiếp lần 1 (5 trang -> 7000):", in_tiep())
    print("In tiếp lần 2 (12 trang -> 16800):", in_tiep())
    print("In tiếp khi hàng đợi trống (-1):", in_tiep())
    print("Gửi lệnh SV3 (15 trang - hợp lệ):", gui_lenh_in("25S1020003", 15))
    print("In tiếp khi thiếu giấy (-1):", in_tiep())
    print("Số giấy còn lại (13):", giay_con)
    print("Số trang vẫn còn trong hàng đợi (15):", xem_hang_doi())