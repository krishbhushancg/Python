def swap_elements(arr, i, j):
    if 0 <= i < len(arr) and 0 <= j < len(arr):
        arr[i], arr[j] = arr[j], arr[i]
    return arr

i=1
j=2
arr = [7, 10, 4, 3, 20, 15]

print(swap_elements(arr,i,j))