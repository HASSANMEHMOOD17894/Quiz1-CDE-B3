def perform_operations(numbers):
    total = 0
    product = 1

    for num in numbers:
        total += num
        product *= num
        
    average = total / len(numbers)
    print("Total:", total)
    print("Product:", product)
    print("Average:", average)

numbers = [1, 2 , 3, 4 , 5 ]
perform_operations(numbers)
