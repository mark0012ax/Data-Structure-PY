#name: Kroekrit Lueanloi
#Student ID: 6406021622087

def bubble_sort(arr):
    n = len(arr)
    print(f"Original: {arr}")
    
    for i in range(n-1):
        swapped_in_pass = False
        print(f"For loop i = {i}:")
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                print(f"Swap {arr[j]} and {arr[j+1]}")
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped_in_pass = True
        
        print(f"Current array after pass {i}: {arr}")
        if not swapped_in_pass:
            break
            
    print(f"Result : {arr}")

bubble_sort([5, 1, 4, 2, 8])