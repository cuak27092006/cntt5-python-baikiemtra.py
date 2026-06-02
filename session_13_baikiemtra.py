staff_list = []

next_id = 101

while True:

    print("\n=====  QUẢN LÝ NHÂN SỰ - STAFF MANAGER =====")
    print("1. Thêm nhân viên mới")
    print("2. Hiển thị danh sách nhân viên")
    print("3. Tìm kiếm nhân viên (theo ID)")
    print("4. Xóa nhân viên")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    match choice:

        case 1:

            while True:
                name = input("Nhập tên nhân viên: ").strip()

                if name == "":
                    print("Tên nhân viên không được để trống!")
                else:
                    break

            while True:
                salary = input("Nhập mức lương: ")

                if not salary.isdigit():
                    print("Lương phải là số!")
                    continue

                salary = float(salary)

                if salary <= 0:
                    print("Lương phải lớn hơn 0!")
                else:
                    break

            staff_list.append({
                "id": next_id,
                "name": name,
                "salary": salary
            })

            print(f"Thêm nhân viên thành công! ID: {next_id}")

            next_id += 1

        case 2:

            if len(staff_list) == 0:
                print("Chưa có dữ liệu nhân sự!")
            else:

                print("ID|Tên nhân viên|Lương")

                for staff in staff_list:

                    print(
                        staff["id"],
                        staff["name"],
                        staff["salary"]
                    )

        case 3:

            search_id = input("Nhập ID cần tìm: ")

            if not search_id.isdigit():
                print("ID không hợp lệ!")
                continue

            search_id = int(search_id)

            found = False

            for staff in staff_list:

                if staff["id"] == search_id:

                    print(staff)

                    found = True
                    break

            if not found:
                print(f"Không tìm thấy nhân viên có ID {search_id}!")

        case 4:

            delete_id = input("Nhập ID cần xóa: ")

            if not delete_id.isdigit():
                print("ID không hợp lệ!")
                continue

            delete_id = int(delete_id)

            found = False

            for staff in staff_list:

                if staff["id"] == delete_id:

                    staff_list.remove(staff)

                    print(f"Đã xóa nhân viên ID {delete_id} thành công!")

                    found = True
                    break

            if not found:
                print(f"Không tìm thấy nhân viên ID {delete_id}")

        case 5:

            print("Thoát chương trình!")
            break

        case _:

            print("Lựa chọn không hợp lệ!")