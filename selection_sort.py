#name: Kroekrit Lueanloi
#Student ID: 6406021622087

def selection_sort(arr):
    n = len(arr)
    print(f"Original: {arr}")
    for i in range(n):
        min_idx = i
        swaps = 0
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps = 1
        print(f"For i={i}, j={n-1}: {arr} | min_idx: {min_idx} | swap: {swaps}")
    print(f"Result : {arr}\n")

selection_sort([64, 25, 12, 22, 11])