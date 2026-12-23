def cheapest_k(prices, k):
    # Trả về k giá thấp nhất, tăng dần, cho dải "Giá tốt".
    # Chỉ chạy tối đa k lượt Selection sort trên bản sao để không sửa list gốc.
    if k <= 0 or not prices:
        return []
    work = prices[:]
    total_items = len(work)
    limit = min(k, total_items)
    # Chỉ cần tối đa total_items - 1 lượt khi limit == total_items
    passes = min(limit, total_items - 1)
    for i in range(passes):
        min_index = i
        for j in range(i + 1, total_items):
            if work[j] < work[min_index]:
                min_index = j
        work[i], work[min_index] = work[min_index], work[i]
    return work[:limit]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
