#name: Kroekrit Lueanloi
#Student ID: 6406021622087

def insertion_sort(a):
    print(f"Original: {a}")
    for p in range(1, len(a)):
        tmp = a[p]
        j = p
        
        moves = 0
        while j > 0 and tmp < a[j-1]:
            a[j] = a[j-1]
            j -= 1
            moves += 1
        a[j] = tmp
        print(f"After p={p}: {a} | Position Move: {moves}")
    print(f"Result : {a}\n")

insertion_sort([34, 8, 64, 51, 32, 21])