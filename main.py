"""Chương trình menu dòng lệnh xếp hạng tài xế Lalamove. Chạy: python main.py"""
from xep_hang_tai_xe import make_drivers, parse_number, slow_ranks, fast_ranks, ranking, add_driver, compare, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LALAMOVE - XẾP HẠNG TÀI XẾ THEO SỐ CHUYẾN =====")
    print("1. Xem bảng xếp hạng")
    print("2. Thêm tài xế")
    print("3. Đối chiếu bản cũ và bản mới")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu dùng bản mới; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    drivers = make_drivers()
    codes = {code for code, _ in drivers}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                for rank, code, count in ranking(drivers):
                    print(f"Hạng {rank} | {code} | {count} chuyến")
                print(f"Có {len(drivers)} tài xế")
            elif choice == "2":
                code = input("Mã tài xế (LAxxx): ")
                count_text = input("Số chuyến: ")
                added_code, added_count = add_driver(drivers, codes, code, count_text)
                print(f"Đã thêm {added_code}: {added_count} chuyến")
            elif choice == "3":
                seed = parse_number(input("Hạt giống: "), 0, 9999, "Hạt giống")
                rounds = parse_number(input("Số bộ: "), 1, 5000, "Số bộ")
                diff, first_diff = compare(slow_ranks, fast_ranks, seed, rounds)
                if diff == 0:
                    print(f"Hạt giống {seed}: bản mới khớp bản cũ ở cả {rounds} bộ")
                else:
                    print(f"Hạt giống {seed}: lệch {diff}/{rounds} bộ, bộ lệch đầu tiên {first_diff}")
            elif choice == "4":
                print("n | bản cũ (ms) | bản mới (ms)")
                for n, t_old, t_new in benchmark():
                    print(f"n={n} | {t_old:.1f} | {t_new:.2f}")
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
