raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:

    print("""
    ===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====
    1. Hiển thị chuỗi mã vạch gốc
    2. Giải mã, làm sạch và in báo cáo kiểm kê
    3. Tra cứu nhanh theo đuôi Serial
    4. Thoát chương trình
    """)

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if not choice.isdigit():
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
        continue

    choice = int(choice)

    match choice:

        case 1:
            print("\n===== DỮ LIỆU GỐC =====")
            print(raw_batch)

        case 2:

            print("\n===== BÁO CÁO KIỂM KÊ =====")

            print(f"{'MÃ SP':<10} {'XUẤT XỨ':<10} {'NĂM SX':<10} {'SERIAL':<10} {'TRẠNG THÁI'}")

            products = raw_batch.strip().split(";")

            total_products = len(products)
            valid_products = 0

            for product in products:

                product = product.strip().upper()

                info = product.split("-")

                product_type = info[0]
                country = info[1]
                year = "20" + info[2]
                serial = info[3]

                if serial.isdigit():
                    status = "Pass"
                    valid_products += 1
                else:
                    status = "Lỗi Serial - Reject"

                print(f"{product_type:<10} {country:<10} {year:<10} {serial:<10} {status}")

            print(f"\nĐã giải mã thành công {valid_products} sản phẩm hợp lệ / Tổng số {total_products} sản phẩm.")

        case 3:

            search_serial = input("Nhập 2 số cuối serial cần tìm: ").strip()

            products = raw_batch.strip().split(";")

            found = False

            for product in products:

                product = product.strip().upper()

                info = product.split("-")

                product_type = info[0]
                country = info[1]
                year = "20" + info[2]
                serial = info[3]

                if serial[-2:] == search_serial:

                    print("\n===== THÔNG TIN SẢN PHẨM =====")
                    print(f"Mã SP: {product_type}")
                    print(f"Xuất xứ: {country}")
                    print(f"Năm SX: {year}")
                    print(f"Serial: {serial}")

                    found = True

            if not found:
                print("Không tìm thấy sản phẩm phù hợp")

        case 4:
            print("Đóng ca kiểm kho. Chào tạm biệt!")
            break

        case _:
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")