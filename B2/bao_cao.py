def total_revenue(orders):
    total = 0
    steps = 1
    for order in orders:
        total += order["amount"]
        steps += 1
    steps += 1
    return total, steps


def count_big_orders(orders, threshold):
    count = 0
    steps = 1
    for order in orders:
        steps += 1
        if order["amount"] >= threshold:
            count += 1
            steps += 1
    steps += 1
    return count, steps


COMPLEXITY = {
    "total_revenue": "O(n)",
    "count_big_orders": "O(n)",
}


if __name__ == "__main__":
    orders = [
        {"code": "DH2001", "amount": 120000},
        {"code": "DH2002", "amount": 560000},
        {"code": "DH2003", "amount": 500000},
        {"code": "DH2004", "amount": 89000},
        {"code": "DH2005", "amount": 1250000},
    ]
    print("Tổng doanh thu:", total_revenue(orders))
    print("Đơn từ 500.000đ:", count_big_orders(orders, 500000))

    small = [{"code": "DH", "amount": 100000}] * 1000
    big = [{"code": "DH", "amount": 600000}] * 1000
    print("1.000 đơn, tổng doanh thu:", total_revenue(small)[1], "bước")
    print("1.000 đơn nhỏ, đếm đơn lớn:", count_big_orders(small, 500000)[1], "bước")
    print("1.000 đơn lớn, đếm đơn lớn:", count_big_orders(big, 500000)[1], "bước")
    print("Big-O:", COMPLEXITY)
