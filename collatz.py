# Choose any positive integer. If the integer is even, divide by 2; if the integer is odd, multiply by 3 and add 1
# Repeat this process until you reach 1
# Calculate how many steps it takes to reach 1


def get_range():
    while True:
        first = int(input("This is the Collatz Conjecture Calculator. Enter the first positive integer in the range you want to calculate: "))
        last = int(input("Now enter the last positive integer in the range: "))

        if first > 0 and last >= first:
            return first, last

        print("Invalid numbers. Enter again.")

def collatz(first, last):
    for i in range(first, last + 1):
        current_num = i
        highest_num = current_num
        steps = 0

        while current_num != 1:
            if current_num % 2 == 0:
                current_num = current_num // 2

            else:
                current_num = 3*current_num + 1

            steps += 1
            highest_num = max(highest_num, current_num)

        print(f"The number of steps for {i} is {steps}. The highest number it reaches is {highest_num}.")

if __name__ == "__main__":
    first, last = get_range()
    collatz(first, last)