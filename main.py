employees=[]

while True:
    print("========================================")
    print("    QUẢN LÝ NHÂN SỰ - STAFF MANAGER"     )
    print("========================================")
    print("""    1. Thêm nhân viên mới
    2. Danh sách nhân viên
    3. Xóa nhân viên khỏi hệ thống
    4. Thoát chương trình""")
    print("========================================")
    choice = int(input("Chọn chức năng(1-4): "))
    match choice:
        case 1:
            while True:
                val1,val2=True,True
                empID=employees[-1]["id"] + 1 if len(employees)>0 else 101
                empName=input("Nhập tên nhân viên: ").strip()
                empSalary=int(input("Nhập lương nhân viên: "))
                if len(empName)==0:
                    print("Tên nhân viên không được để trống")
                    val1=False
                if empSalary <= 0:
                    print("Lương của nhân viên phải lớn hơn 0")
                    val2=False
                if val1 and val2:
                    break
                else:
                    print("Vui lòng nhập lại!")
            employees.append({
                "id": empID,
                "name": empName,
                "salary": empSalary
            })
            print(f"Thêm nhân viên thành công! ID: {empID}")
            input("Nhấn Enter để tiếp tục...")
        case 2:
            if len(employees) == 0:
                print("Chưa có dữ liệu nhân sự!")
            else:
                print(f'{"ID":<10}|{"Tên nhân viên":<30}|{"Lương":<15}')
                print("-"*60)
                for emp in employees:
                    print(f'{emp["id"]:<10}|{emp["name"]:<30}|{emp["salary"]:<15,}')
            input("Nhấn Enter để tiếp tục...")
        case 3:
            delID=int(input("Nhập ID nhân viên cần xóa: "))
            for emp in employees:
                if emp["id"] == delID:
                    employees.remove(emp)
                    print(f"Đã xóa nhân viên ID {delID} thành công!")
                    break
            else:
                print("Không tìm thấy nhân viên để xóa!")
            input("Nhấn Enter để tiếp tục...")
        case 4:
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")