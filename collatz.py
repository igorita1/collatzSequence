def collatzCheck(number):
    if number % 2 == 0: 
        return(number // 2)
    elif number % 2 ==1:
        return (3 * number + 1)

#Function made to print collatz sequence
def collatzSequence(number):
    print(number)
    try:
        if number != 1 and number > 0: #Avoiding an infinite loop by checking for negative numbers or zero            
            col = collatzCheck(number)
            print(col)
            while col != 1:
                col = collatzCheck(col)
                print(col)
    except TypeError:
        print(f"Error: {number} is not a number")