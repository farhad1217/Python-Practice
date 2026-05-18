import random, two, os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def func():
    print(f"You have {wrong_guess} guesses left.")
    print(das)
    input_value = input("Enter a charecter: ").lower()
    clear_screen()
    return input_value

clear_screen()
name = random.choice(two.animals)
unchanged_name = name

das = " ".join("-" * len(name))
name = " ".join(name)

wrong_guess = int(input("How many attempt do you want? "))
clear_screen()

is_running = True
while is_running:
    if "-" not in das:
        clear_screen()
        print(das)
        print("You win!")
        is_running = False
        continue
    input_value = func()

    if len(input_value) != 1 or not input_value.isalpha():
        print("Invalid input. Please enter a single alphabetic character.")
        continue
    if input_value in name:
        print("Correct guess!!!")
        index = name.index(input_value)
        das = das[:index] + name[index] + das[index + 1:]
        name = name[:index] + "-" + name[index + 1:]
    else:
        wrong_guess -= 1
        if wrong_guess == 0:
            print("You lose!\nThe word was:", unchanged_name)
            is_running = False
        else:
            print("Wrong!!!")