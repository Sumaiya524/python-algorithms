counter = 0
def fibo(n):
    global counter
    counter += 1
    if n<0:
        return "Error: negative number"
    elif n==0:
        return 0
    elif n==1:
        fibo(0)
        return 1
    else:
        temp = fibo(n-1)+fibo(n-2)
        return temp


numbers = int(input("Enter number of terms : "))
itemlist = []
for i in range(numbers):
    itemlist.append(fibo(i))
print("Fibonacci Series (recursive technique)")
print(itemlist)
print("Total recursive call ", counter)