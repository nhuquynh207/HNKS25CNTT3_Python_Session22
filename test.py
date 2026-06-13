
from mini import calculate_energy_financials


def test_empty_devices_list():
    devices = []

    expected = (0.0, 0.0, 0.0)

    assert calculate_energy_financials(devices) == expected


def test_financials_with_discount():
    devices = [
        {
            "old_index": 0,
            "new_index": 30000
        },
        {
            "old_index": 0,
            "new_index": 25000
        }
    ]

    result = calculate_energy_financials(devices)

    total_kwh = 55000
    discount_percent = 3.0
    final_cost = 55000 * 3000 * 0.97

    assert result[0] == total_kwh
    assert result[1] == discount_percent
    assert result[2] == final_cost


def test_financials_no_discount():
    devices = [
        {
            "old_index": 0,
            "new_index": 20000
        }
    ]

    expected = (
        20000,
        0.0,
        60000000
    )
    assert calculate_energy_financials(devices) == expected


if __name__ == "__main__":
    test_empty_devices_list()
    print("test_empty_devices_list PASSED")

    test_financials_with_discount()
    print("test_financials_with_discount PASSED")

    test_financials_no_discount()
    print("test_financials_no_discount PASSED")

    print("\nAll tests passed!")