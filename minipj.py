import logging


def show_devices(devices):
    if not devices:
        print("HỆ THỐNG CHƯA CÓ THIẾT BỊ GIÁM SÁT.")
        return

    print(f"{'ID':<6} | {'LOCATION':<20} | {'OLD':<10} | {'NEW':<10} | {'STATUS':<10}")
    print("-" * 65)
    for d in devices:
        print(
            f"{d['id']:<6} | {d['location']:<20} | "
            f"{d['old_index']:<10} | {d['new_index']:<10} | {d['status']:<10}"
        )


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip().upper()

    for d in devices:
        if d["id"] == device_id:
            while True:
                try:
                    old_index = int(input("Nhập chỉ số cũ: "))
                    new_index = int(input("Nhập chỉ số mới: "))

                    if new_index < old_index:
                        print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ.")
                        continue

                    d["old_index"] = old_index
                    d["new_index"] = new_index
                    logging.info(f"Updated indices for device {device_id}")
                    print("CẬP NHẬT CHỈ SỐ THÀNH CÔNG.")
                    return
                except ValueError:
                    print("Dữ liệu không hợp lệ, vui lòng nhập số.")

    print("ERR-E01: Không tìm thấy mã thiết bị.")


def activate_overload(devices):
    device_id = input("Nhập mã thiết bị: ").strip().upper()

    for d in devices:
        if d["id"] == device_id:
            if d["status"] == "Overload":
                print("ERR-E04: Thiết bị đã ở trạng thái Overload.")
                return

            consumption = d["new_index"] - d["old_index"]
            if consumption > 5000:
                d["status"] = "Overload"
                logging.warning(f"Device {device_id} entered OVERLOAD state")
                print("CẢNH BÁO: Thiết bị đã chuyển sang trạng thái Overload.")
            else:
                print("Thiết bị chưa vượt ngưỡng quá tải.")
            return

    print("ERR-E01: Không tìm thấy mã thiết bị.")


def calculate_energy_financials(devices):
    total_kwh = sum(d["new_index"] - d["old_index"] for d in devices)
    unit_price = 3000
    total_cost = total_kwh * unit_price

    discount = 3 if total_kwh >= 50000 else 0
    final_cost = total_cost * (1 - discount / 100)

    return total_kwh, discount, final_cost


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]

    while True:
        print("""
========= ENERGY MONITORING SYSTEM =========
1. Xem danh sách thiết bị
2. Cập nhật chỉ số điện
3. Kích hoạt cảnh báo quá tải
4. Tính tổng điện năng & chi phí
5. Thoát
""")
        try:
            choice = int(input("Chọn chức năng: "))

            match choice:
                case 1:
                    show_devices(devices)

                case 2:
                    update_indices(devices)

                case 3:
                    activate_overload(devices)

                case 4:
                    total_kwh, discount, final_cost = calculate_energy_financials(devices)
                    print(f"Tổng điện tiêu thụ: {total_kwh} kWh")
                    print(f"Chiết khấu áp dụng: {discount}%")
                    print(f"Tổng tiền sau chiết khấu: {final_cost:,.0f} VND")

                case 5:
                    print("Kết thúc chương trình. Tạm biệt!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ.")

        except ValueError:
            print("Vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()