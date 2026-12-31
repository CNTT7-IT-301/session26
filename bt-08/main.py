"""Chương trình menu dòng lệnh tìm thời lượng xem phổ biến nhất trên VieON. Chạy: python main.py"""
from muc_pho_bien import make_minutes, parse_number, choose, property_check, benchmark

NAMES = {"1": "giải pháp 1", "2": "giải pháp 2", "3": "bản nháp"}


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIEON - THỜI LƯỢNG XEM PHỔ BIẾN NHẤT =====")
    print("1. Xem các lượt xem")
    print("2. Chọn giải pháp")
    print("3. Tìm thời lượng phổ biến nhất")
    print("4. Thêm lượt xem")
    print("5. Kiểm chứng theo tính chất")
    print("6. Đo so sánh hai giải pháp")
    print("7. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    minutes = make_minutes()
    key = "2"
    solve = choose(key)
    while True:
        show_menu()
        try:
            option = input("Chọn chức năng (1-7): ").strip()
            if option == "1":
                print("Số phút đã xem: " + ", ".join(str(value) for value in minutes))
                print("Có %d lượt xem" % len(minutes))
            elif option == "2":
                text = input("Chọn giải pháp (1-3): ").strip()
                solve = choose(text)  # nhập sai thì giữ nguyên giải pháp cũ
                key = text
                print("Đang dùng %s" % NAMES[key])
            elif option == "3":
                best = solve(list(minutes))
                if best is None:
                    print("Chưa có lượt xem nào")
                else:
                    print("Phổ biến nhất: %d phút, %d lượt (%s)" % (best, minutes.count(best), NAMES[key]))
            elif option == "4":
                value = parse_number(input("Số phút (1-45): "), 1, 45, "Số phút")
                minutes.append(value)
                print("Đã thêm lượt xem thứ %d: %d phút" % (len(minutes), value))
            elif option == "5":
                seed = parse_number(input("Hạt giống (0-9999): "), 0, 9999, "Hạt giống")
                rounds = parse_number(input("Số bộ (1-5000): "), 1, 5000, "Số bộ")
                failed_count, first_case, found = property_check(solve, seed, rounds)
                if failed_count == 0:
                    print("Hạt giống %d: %s đạt mọi tính chất trên %d bộ" % (seed, NAMES[key], rounds))
                else:
                    print("Hạt giống %d: %s vi phạm ở %d/%d bộ, bộ đầu tiên %s: %s"
                          % (seed, NAMES[key], failed_count, rounds, first_case, ", ".join(found)))
            elif option == "6":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for size, time_v1, time_v2 in benchmark():
                    print("n=%d | %.1f | %.2f" % (size, time_v1, time_v2))
            elif option == "7":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.")
        except ValueError as error:
            print("Lỗi: %s" % error)
        except (EOFError, KeyboardInterrupt):  # hết dữ liệu nhập hoặc bấm Ctrl+C
            print()
            print("Tạm biệt!")
            break


if __name__ == "__main__":
    main()
