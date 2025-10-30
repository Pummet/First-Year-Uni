# Exercise 1

def calculator():
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operator = input("Enter an operator (+, -, *, /, %, >, >=, <, <=): ")

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            print("You cannot divide by 0!")
            return
        result = num1 / num2
    elif operator == "%":
        result = num1 % num2
    elif operator == ">":
        result = num1 > num2
    elif operator == ">=":
        result = num1 >= num2
    elif operator == "<":
        result = num1 < num2
    elif operator == "<=":
        result = num1 <= num2
    else:
        print("Incorrect operator entered.")

    print("Result:", result)

# calculator()


# Exercise 2

def max_of_three():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    num3 = int(input("Enter the third number: "))

    if (num1 > num2) and (num1 > num3):
        print (f"{num1} is the biggest number!")

    elif (num2 > num3) and (num2 > num3):
        print(f"{num2} is the biggest number!")

    else:
        print(f"{num3} is the biggest number!")

# max_of_three()


# Exercise 3

def winning_numbers():
    winning_list = [5, 7, 14]
    
    guess1 = int(input("Enter first number: "))
    guess2 = int(input("Enter second number: "))
    guess3 = int(input("Enter third number: "))

    matches = 0

    if guess1 == winning_list[0] or guess1 == winning_list[1] or guess1 == winning_list[2]:
        matches += 1

    if guess2 == winning_list[0] or guess2 == winning_list[1] or guess2 == winning_list[2]:
        matches += 1

    if guess3 == winning_list[0] or guess3 == winning_list[1] or guess3 == winning_list[2]:
        matches += 1

    if matches == 3:
        print("First!")
    elif matches == 2:
        print("Second!")
    elif matches == 1:
        print("Third!")
    else:
        print("None!")

# winning_numbers()


# Exercise 4:

def sum_of_evens():
    num1 = int(input("Enter First Number: "))
    num2 = int(input("Enter Second Number: "))

    total = 0
    for i in range (num1, num2 + 1):
        if i % 2 == 0:
            total += i
    
    print (total)

# sum_of_evens()


# Exercise 5:

def calculate_average():
    nums = [1,4,5,6]
    length = 0
    total = 0

    for i in nums:
        length += 1
        total += i

    print (f"The average of this list is {total/length}!")

# calculate_average()


# Exercise 6:

def calculate_weekly_pay():
    overtime = 0
    hours = int(input("Please Enter Your Hours Worked: "))
    
    if hours > 35:
        overtime = hours - 35
        hours = 35
    
    wage = (hours * 12) + (overtime * 18)

    print (f"Your weekly pay is: {wage}")

#calculate_weekly_pay()


# Exercise 7: NOT DONE

def is_prime():
    num = int(input("Enter a number: "))

    if (num % num) == 1:
        return True
    else:
        return False

# is_prime()


# Exercises 8:

def are_anagrams():
    word_one = sorted(input("Enter a word: ").lower())
    word_two = sorted(input("Enter the second word: ").lower())

    if word_one == word_two:
        print(f"{True}, these words are anagrams!")
    else:
        print(f"{False}, these words are not anagrams.")

# are_anagrams()


# Exercise 9:

def count_vowels():
    vowels = ("a", "e", "i", "o", "u")
    word = input("Please enter a word: ")
    vowel_count = 0

    


count_vowels()