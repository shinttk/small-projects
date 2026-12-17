# Slot Machine
# Learnt from a tutorial on YouTube 
# How This Will Work


# The user will deposit a certain amount of money. We're then going to allow them to bet on either one, two or three lines of the slot machine, just to keep it pretty simple. And then we're going to determine if they won. So if they got any lines , we're going to multiply their bet by the value of the line, add that to their balance, and then allow them to keep playing until they want to cash out or until they run out of money. We need to do a lot of things. We need to collect the users deposit, we need to add that to their balance. We need to allow them to bet on a line or on multiple lines. We then need to see if they actually got any of those lines. We then need to spin the slot machine or we would have done that before, right? We need to generate the different items that are going to be in the slot machine on the different reels and then we need to add whatever they won back to their balance. 

import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbol_count = {
    "A": 5,
    "B": 6,
    "C": 6,
    "D": 8
}

symbol_value = {                    # Value (what * multiplier are each symbol)
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}

def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet 
            winning_lines.append(line + 1)

    return winnings, winning_lines


def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):                   # Underscore is like an anonymous variable.
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns

def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:                  #len(columns) - 1 is the maximum index of a list.
                print(column[row], end=" | ")
            else:
                print(column[row], end="")

        print()

                                                          


def deposit():
    while True:
        amount = input("What would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enteer a number.")

    return amount 

def get_number_of_lines():
    while True:
            lines = input(f"Enter the number of lines to bet on (1-{MAX_LINES})? ")
            if lines.isdigit():
                lines = int(lines)
                if 1 <= lines <= MAX_LINES:
                    break
                else:
                    print("Enter a valid number of lines.")
            else:
                print("Please enteer a number.")

    return lines


def get_bet():
    while True:
            amount = input("What would you like to bet? $")
            if amount.isdigit():
                amount = int(amount)
                if MIN_BET <= amount <= MAX_BET:
                    break
                else:
                    print(f"Amount must be between ${MIN_BET} - ${MAX_BET}.")
            else:
                print("Please enteer a number.")

    return amount

def spin(balance):
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = bet * lines
    
        if total_bet > balance:
            print(
                f"You do not have enough to bet that amount, your current balance is {balance}. ")
    
        else:
            break
    
    
    print(
        f"You are betting ${bet} on {lines} lines. Total bet is equal to ${total_bet}.")
    
    
    slots = get_slot_machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slots)
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)
    print(f"You won ${winnings}.")
    print(f"You won on lines:", *winning_lines)
    return winnings - total_bet

def main():
    balance = deposit()
    while True:
        print(f"Current balance is ${balance}.")
        answer = input("Press enter to play (q to quit).")
        if answer == "q":
            break
        balance += spin(balance)


    print(f"You left with ${balance}.")


main()
