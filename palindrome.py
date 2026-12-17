# Palindrome Checker
# Digits-only


while True:

# get the user's input
    palindrome = input("Please enter a 3-digit-or-more number and we will check if it is a palindrome: ")

    # write a function to check whether the number the user has entered is a palindrome or not and return an answer
    def palindrome_check(palindrome):
    
        digitArray = []
    
        for digit in palindrome:
            digitArray.append(digit)
    
        # using pointers to compare digits from outside in
        left = 0
        right = len(digitArray) - 1
    
        while left < right:
            if digitArray[left] != digitArray[right]:
                answer = "This number is not a palindrome."
                return answer
            left += 1
            right -= 1
    
        answer = "This number is a palindrome."
        return answer

# check if it's a number first
    try:
        number = int(palindrome)
    except ValueError:
        print("Invalid Input! Please enter a valid number!")
        continue
    
# check for negative numbers
    if number < 0:
        print("Negative numbers cannot be palindromes!")
        continue

    else:
        # if it's a positive number, check the number of digits to ensure that it is greater than or equal 3
        if len(palindrome) == 3 or len(palindrome) > 3:
            print(palindrome_check(palindrome))
            

        else:
            print(f"Please enter a number with 3 digits or more!")
            continue

    

    # end of game menu and option to quit
    quit = input(f"Do you want to play again? (y/n): ")
    if quit.lower().startswith("n") == True: # so this game will stop when the answer is anything starting with "n" like "no", "Nope", "NaH"
        print(f"Thanks for playing! Bye bye.")
        break
    else:
        continue


        

        


            
        


        
