def print_number(n):
    if n == 0:
        return
    print_number(n - 1)
    print(n,end="")

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

def sum_of_n(n):
    if n == 0:
        return 0 
    return n + sum_of_n(n-1)

def reverse_string(s):
    if s == "":
        return s 
    return reverse_string(s[1:])+s[0]

def find_max(arr,n):
    if n == 1:
        return arr[0]
    return max(arr[n-1],find_max(arr,n - 1))

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n - 2)

n = 5
arr = [12,5,9,21,3]
text = "SPACE"

print("Print Numbers: ")
print_number(n)

print(f"\n\nFatorial of {n} : {factorial(n)}")

print(f"Sum of first {n} numbers: {sum_of_n(n)}")

print(f"Reversed String {reverse_string(text)}")

print(f"Maximum slement in array: {find_max(arr,len(arr))}")

print(f"Finonacci of {n}: {fibonacci(n)}")