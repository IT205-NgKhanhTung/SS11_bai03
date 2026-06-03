import os

products = [
    {"product_id": "P001", "product_name": "Ao polo nam", "size": "L", "quantity": 10},
    {"product_id": "P002", "product_name": "Quan jean nu", "size": "M", "quantity": 15},
    {"product_id": "P003", "product_name": "Vay hoa nhi", "size": "S", "quantity": 5}
]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt).strip())
            if value > 0:
                return value
            print("=> Hệ thống phát báo lỗi và không thực hiện thao tác...")
            print("Lỗi: Số lượng phải lớn hơn 0!")
        except ValueError:
            print("=> Hệ thống phát báo lỗi và không thực hiện thao tác...")
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")

def view_products():
    if not products:
        print("\n=> Danh sách sản phẩm hiện đang trống.")
        return False
    
    print("\n--- DANH SÁCH SẢN PHẨM YODY ---")
    print(f"{'STT':<5} | {'MÃ SP':<8} | {'TÊN SẢN PHẨM':<20} | {'SIZE':<5} | {'SỐ LƯỢNG':<10}")
    print("-" * 60)
    for idx, prod in enumerate(products, start=1):
        print(f"{idx:<5} | {prod['product_id']:<8} | {prod['product_name']:<20} | {prod['size']:<5} | {prod['quantity']:<10}")
    print(f"Tổng số loại sản phẩm trong kho: {len(products)}")
    return True

def add_product():
    while True:
        print("\n--- CHỨC NĂNG 2: THÊM SẢN PHẨM ---")
        print("1. Tiến hành nhập thông tin sản phẩm")
        print("2. Quay lại menu chính")
        
        choice = input("Mời bạn chọn (1-2): ").strip()
        
        if choice == '1':
            pid = input("Nhập mã sản phẩm: ").strip().upper()
            if not pid:
                print("Lỗi: Mã sản phẩm không được để trống!")
                continue
                
            found = False
            for prod in products:
                if prod["product_id"] == pid:
                    print(f"Sản phẩm [{pid}] đã tồn tại trong hệ thống.")
                    qty_add = get_positive_int("Nhập số lượng muốn cộng thêm: ")
                    prod["quantity"] += qty_add
                    print("Đã cập nhật cộng dồn số lượng thành công!")
                    found = True
                    break
            
            if found:
                continue

            name = input("Nhập tên sản phẩm: ").strip()
            size = input("Nhập size (S/M/L/XL): ").strip().upper()
            qty = get_positive_int("Nhập số lượng kho: ")
            
            products.append({
                "product_id": pid,
                "product_name": name,
                "size": size,
                "quantity": qty
            })
            print(f"Đã thêm thành công sản phẩm mới [{pid}] vào danh sách.")
            
        elif choice == '2':
            break
        else:
            print("=> Hệ thống phát báo lỗi và không thực hiện thao tác...")
            print("Lỗi: Lựa chọn không hợp lệ! Vui lòng chọn 1 hoặc 2.")

def update_product():
    if not view_products():
        return
        
    while True:
        print("\n--- CHỨC NĂNG 3: CẬP NHẬT SỐ LƯỢNG ---")
        print("1. Tiến hành nhập mã sản phẩm cần cập nhật")
        print("2. Quay lại menu chính")
        
        choice = input("Mời bạn chọn (1-2): ").strip()
        
        if choice == '1':
            if not products:
                print("\n=> Danh sách sản phẩm hiện đang trống.")
                break
                
            pid = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            found = False
            for prod in products:
                if prod["product_id"] == pid:
                    new_qty = get_positive_int(f"Nhập số lượng kho mới cho [{pid}]: ")
                    prod["quantity"] = new_qty
                    print("Cập nhật số lượng mới thành công!")
                    found = True
                    break
            
            if not found:
                print("=> Hệ thống phát báo lỗi và không thực hiện thao tác...")
                print("Lỗi: Mã sản phẩm không tồn tại trong danh sách kho.")
                
        elif choice == '2':
            break
        else:
            print("=> Hệ thống phát báo lỗi và không thực hiện thao tác...")
            print("Lỗi: Lựa chọn không hợp lệ! Vui lòng chọn 1 hoặc 2.")

def delete_product():
    if not view_products():
        return
        
    while True:
        print("\n--- CHỨC NĂNG 4: XÓA SẢN PHẨM ---")
        print("1. Tiến hành nhập mã sản phẩm cần xóa")
        print("2. Quay lại menu chính")
        
        choice = input("Mời bạn chọn (1-2): ").strip()
        
        if choice == '1':
            if not products:
                print("\n=> Danh sách sản phẩm hiện đang trống.")
                break
                
            pid = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            found = False
            for prod in products:
                if prod["product_id"] == pid:
                    confirm = input(f"Bạn có chắc muốn xóa sản phẩm [{prod['product_name']}]? (Y/N): ").strip().upper()
                    if confirm == 'Y':
                        products.remove(prod)
                        print("Hệ thống đã gỡ bỏ sản phẩm khỏi danh sách thành công!")
                    else:
                        print("Đã hủy thao tác xóa.")
                    found = True
                    break
            
            if not found:
                print("=> Hệ thống phát báo lỗi và không thực hiện thao tác...")
                print("Lỗi: Mã sản phẩm không tồn tại trong danh sách kho.")
                
        elif choice == '2':
            break
        else:
            print("=> Hệ thống phát báo lỗi và không thực hiện thao tác...")
            print("Lỗi: Lựa chọn không hợp lệ! Vui lòng chọn 1 hoặc 2.")

def main():
    while True:
        print("\n=============================================")
        print("          YODY PRODUCT MANAGEMENT            ")
        print("=============================================")
        print("1. Xem chi tiết danh sách sản phẩm")
        print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
        print("3. Cập nhật số lượng của một sản phẩm")
        print("4. Xóa sản phẩm khỏi danh sách")
        print("5. Thoát chương trình")
        print("=============================================")
        
        choice = input("Mời bạn chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            view_products()
        elif choice == '2':
            add_product()
        elif choice == '3':
            update_product()
        elif choice == '4':
            delete_product()
        elif choice == '5':
            print("\nThoát chương trình thành công, hẹn gặp lại!")
            break
        else:
            print("=> Hệ thống phát báo lỗi và không thực hiện thao tác...")
            print("Lỗi: Lựa chọn menu không hợp lệ! Vui lòng chỉ nhập từ 1 đến 5.")
        
        input("\nNhấn Enter để quay lại Menu chính...")
        clear_screen()

if __name__ == "__main__":
    main()
