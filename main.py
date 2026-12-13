"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def view_templates(templates):
    """Chức năng 1: in từng mẫu kèm số thứ tự bắt đầu từ 1."""
    number = 0
    for template in templates:
        number += 1
        print(f"{number}. {template}")


def add_new_template(templates):
    """Chức năng 2: nhập mẫu mới; hợp lệ thì thêm, sai thì in lỗi và quay về menu."""
    text = input("Mẫu in: ")
    try:
        add_template(templates, text)
        print(f"Đã thêm mẫu {len(templates)}.")
    except ValueError as error:
        print("Lỗi: " + str(error))


def check_one_template():
    """Chức năng 3: menu phụ chọn cách kiểm tra, rồi nhập mẫu và báo kết quả."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    mode = input("Chọn cách kiểm tra: ").strip()
    if mode != "1" and mode != "2":
        # Menu phụ sai: báo rồi quay về menu chính, không hỏi mẫu
        print("Lựa chọn không hợp lệ.")
        return
    text = input("Mẫu in: ")
    try:
        text = clean(text)
    except ValueError as error:
        print("Lỗi: " + str(error))
        return
    if mode == "1":
        if is_balanced(text):
            print("Hợp lệ")
        else:
            print("Không hợp lệ")
    else:
        error_message = check_template(text)
        if error_message is None:
            print("Hợp lệ")
        else:
            print(error_message)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()
    running = True
    while running:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            view_templates(templates)
        elif choice == "2":
            add_new_template(templates)
        elif choice == "3":
            check_one_template()
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            running = False
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
