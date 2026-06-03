product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

# product_list = []

while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
==========================================
Nhập chức năng(1-5):""")
    match (choice):
        case '1':
            if (len(product_list) == 0):
                print('Danh sách trống')
            else:
                print('Danh sách sản phẩm hiện tại:')
                for i in range(len(product_list)):
                    print(f"{i}. Mã SP: {product_list[i].get("product_id")} | Tên: {product_list[i].get("product_name")} | Giá: {product_list[i].get("price")} | Số lượng: {product_list[i].get("quantity")}")
        case '2':
            print('====== Thêm sản phẩm mới ======')
            product_id = input('Nhập mã sản phẩm:').strip().upper()
            product_name = input('Nhập tên sản phẩm:')
            price = int(input('Nhập giá sản phẩm:'))
            if price < 0:
                print('Dữ liệu không hợp lệ')
                continue
            quantity = int(input('Nhập số lượng sản phẩm:'))
            if quantity <= 0 :
                print('Dữ liệu không hợp lệ')
                continue

            flag = 0
            for i in range(len(product_list)):
                if(product_id == product_list[i].get("product_id") ):
                    flag = 1
            
            if flag == 0:
                product_list.append({"product_id" : product_id, "product_name" : product_name, "price" : price,"quantity" : quantity })
                print("Đã thêm sản phẩm mới vào danh sách!")
                        
            
            
        case '3':
            print('====== Cập nhật thông tin sản phẩm ======')
            product_id = input('Nhập mã sản phẩm cần cập nhật: ').strip().upper()
            
            found = False
            for i in range(len(product_list)):
                if product_list[i].get("product_id") == product_id:
                    found = True
                    print(f"Tìm thấy sản phẩm! Đang cập nhật cho mã: {product_id}")
                    
                    # Nhập thông tin mới
                    new_name = input('Nhập tên sản phẩm mới: ')
                    new_price = int(input('Nhập giá sản phẩm mới: '))
                    if new_price < 0:
                        print('Dữ liệu không hợp lệ (Giá không được âm)!')
                        break
                        
                    new_quantity = int(input('Nhập số lượng sản phẩm mới: '))
                    if new_quantity <= 0:
                        print('Dữ liệu không hợp lệ (Số lượng phải lớn hơn 0)!')
                        break
                    
                    # Tiến hành cập nhật thông tin
                    product_list[i]["product_name"] = new_name
                    product_list[i]["price"] = new_price
                    product_list[i]["quantity"] = new_quantity
                    print("Cập nhật thông tin sản phẩm thành công!")
                    break  # Thoát vòng lặp khi đã tìm thấy và cập nhật xong
            
            if not found:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")

        case '4':
            print('====== Xóa sản phẩm theo mã ======')
            product_id = input('Nhập mã sản phẩm cần xóa: ').strip().upper()
            
            found = False
            for i in range(len(product_list)):
                if product_list[i].get("product_id") == product_id:
                    found = True
                    # Tiến hành xóa sản phẩm khỏi danh sách bằng hàm pop() hoặc del
                    product_list.pop(i)
                    print(f"Đã xóa thành công sản phẩm có mã: {product_id}")
                    break  # Thoát vòng lặp ngay sau khi xóa xong
                    
            if not found:
                print("Không tìm thấy mã sản phẩm cần xoá!")
                
        case '5':
            break
