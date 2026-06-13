
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

ERR_E01 = "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!"
ERR_E02 = "[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!"
ERR_E03 = "[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!"
ERR_E04 = "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!"
ERR_E05 = "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"


def find_device_by_id(devices_list, device_id):

    for device in devices_list:
        if device["id"] == device_id:
            return device
    return None


def show_devices(devices_list):

    logger.debug(f"Showing {len(devices_list)} devices")

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print("\n" + "=" * 95)
    print(
        f"{'MÃ THIẾT BỊ':<15}"
        f"{'VỊ TRÍ PHÂN XƯỞNG':<30}"
        f"{'CHỈ SỐ CŨ':>15}"
        f"{'CHỈ SỐ MỚI':>15}"
        f"{'TRẠNG THÁI':>20}"
    )
    print("=" * 95)

    for device in devices_list:
        print(
            f"{device['id']:<15}"
            f"{device['location']:<30}"
            f"{device['old_index']:>15,.2f}"
            f"{device['new_index']:>15,.2f}"
            f"{device['status']:>20}"
        )

    print("=" * 95)


def input_valid_index(message):

    while True:
        try:
            value = float(input(message))

            if value < 0:
                print(ERR_E03)
                logger.error(ERR_E03)
                continue

            return value

        except ValueError:
            print(ERR_E03)
            logger.error(ERR_E03)


def update_indices(devices_list):

    logger.debug("Starting update_indices")

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    device_id = input("Nhập mã thiết bị cần cập nhật chỉ số: ").strip()

    device = find_device_by_id(devices_list, device_id)

    if device is None:
        print(ERR_E01)
        logger.error(ERR_E01)
        return

    old_index = input_valid_index("Nhập chỉ số cũ: ")

    while True:
        new_index = input_valid_index("Nhập chỉ số mới: ")

        if new_index < old_index:
            print(ERR_E02)
            logger.error(ERR_E02)
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logger.info(
        f"[Thành công]: Đã check-in số liệu cho thiết bị {device_id}"
    )

    print(
        f"[Thành công]: Đã cập nhật chỉ số điện cho thiết bị {device_id}"
    )


def trigger_overload_alert(devices_list):

    logger.debug("Starting trigger_overload_alert")

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    device_id = input(
        "Nhập mã thiết bị cần kích hoạt cảnh báo: "
    ).strip()

    device = find_device_by_id(devices_list, device_id)

    if device is None:
        print(ERR_E01)
        logger.error(ERR_E01)
        return

    consumption = (
        device["new_index"] - device["old_index"]
    )

    if consumption <= 5000:
        print(
            "[Thông báo]: Thiết bị chưa vượt ngưỡng 5000 kWh."
        )
        return

    if device["status"] == "Overload":
        print(ERR_E04)
        logger.error(ERR_E04)
        return

    device["status"] = "Overload"

    logger.warning(
        f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng "
        f"tiêu thụ an toàn, chuyển sang OVERLOAD!"
    )

    print(
        f"[Thành công]: Thiết bị {device_id} đã được chuyển "
        f"sang trạng thái OVERLOAD"
    )


def calculate_energy_financials(devices_list):
    """
    Calculate energy financials.

    Returns:
        tuple:
        (
            total_kwh,
            discount_percent,
            final_cost
        )
    """
    logger.debug(
        f"Đang tính toán chi phí năng lượng cho "
        f"{len(devices_list)} thiết bị"
    )

    if not devices_list:
        return 0.0, 0.0, 0.0

    total_kwh = 0.0

    for device in devices_list:
        total_kwh += (
            device["new_index"] - device["old_index"]
        )

    unit_price = 3000

    total_cost = total_kwh * unit_price

    discount_percent = 3.0 if total_kwh >= 50000 else 0.0

    discount_amount = (
        total_cost * discount_percent / 100
    )

    final_cost = total_cost - discount_amount

    return (
        total_kwh,
        discount_percent,
        final_cost
    )


def display_financial_report(devices_list):
    total_kwh, discount_percent, final_cost = (
        calculate_energy_financials(devices_list)
    )

    print("\n===== BÁO CÁO NĂNG LƯỢNG =====")
    print(f"Tổng điện tiêu thụ: {total_kwh:,.2f} kWh")
    print(f"Chiết khấu: {discount_percent:.1f}%")
    print(f"Tổng tiền sau chiết khấu: {final_cost:,.0f} VND")


def show_menu():

    print("\n" + "=" * 40)
    print("      SMART ENERGY MONITOR")
    print("=" * 40)
    print("1. Xem danh sách thiết bị")
    print("2. Cập nhật chỉ số điện")
    print("3. Kích hoạt cảnh báo quá tải")
    print("4. Tính tổng điện & chi phí")
    print("5. Thoát")
    print("=" * 40)


def main():
    devices_list = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 10000,
            "new_index": 13000,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Electrical Shop B",
            "old_index": 15000,
            "new_index": 22000,
            "status": "Normal"
        },
        {
            "id": "M03",
            "location": "Assembly Shop C",
            "old_index": 5000,
            "new_index": 8000,
            "status": "Normal"
        }
    ]

    while True:
        show_menu()

        try:
            choice = int(input("Nhập lựa chọn: "))

            if choice == 1:
                show_devices(devices_list)

            elif choice == 2:
                update_indices(devices_list)

            elif choice == 3:
                trigger_overload_alert(devices_list)

            elif choice == 4:
                display_financial_report(devices_list)

            elif choice == 5:
                print("Thoát chương trình...")
                logger.info("Application terminated")
                break

            else:
                print(ERR_E05)
                logger.error(ERR_E05)

        except ValueError:
            print(ERR_E05)
            logger.error(ERR_E05)


if __name__ == "__main__":
    main()
