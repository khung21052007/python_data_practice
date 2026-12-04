def find_second_largest(numbers):
    unique_nums = sorted(set(numbers), reverse=True)
    if len(unique_nums) < 2:
        return None
    return unique_nums[1]


test_cases = [
    [10, 5, 8, 20, 15],
    [7, 7, 5, 3, 7],   
    [4, 4, 4],        
    [9]               
]

for arr in test_cases:
    result = find_second_largest(arr)
    if result is None:
        print(f"{arr} -> Khong co so lon thu hai (it hon 2 gia tri phan biet)")
    else:
        print(f"{arr} -> So lon thu hai la: {result}")