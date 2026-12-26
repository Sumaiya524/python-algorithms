counter = 0
memo= [] # initially list is empty
def fibonacci_memo(n):
    global counter
    global memo
    counter += 1
    # Check if the value is already stored in the memo list
    if n in range(len(memo)):
        return memo[n]
    # Base cases
    if n <= 1:
        result = n # 0 or 1
        memo.insert(n, result)
        return result
    else:
        # Recursive calls and store the result in memo
        if n-1 in range(len(memo)):
            temp1 = memo[n-1]
        else:
            temp1 = fibonacci_memo(n-1)
        if n-2 in range(len(memo)):
            temp2 = memo[n - 2]
        else:
            temp2 = fibonacci_memo(n - 2)
        result = temp1 + temp2
        memo.insert(n,result)
        return result
    


# Number of terms to print
n_terms = int(input("Enter number of terms : "))
# Generate the series
for i in range(n_terms):
    fibonacci_memo(i)
print(f"Fibonacci Series (first {n_terms} terms):")
print(memo) # print the memo list
print("Total recursive call ", counter)