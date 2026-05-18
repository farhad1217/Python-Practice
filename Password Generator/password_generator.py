import random, string

upper_case: str = string.ascii_uppercase
lower_case: str = string.ascii_lowercase
number: str = string.digits
symbolic: str = string.punctuation

total_char: set[str] = set()
total_count: int = 0

running: bool = True

while running:
    length:int = int(input("Enter length: "))
    if 4 <= length <= 32:
        running = False
    else:
        print("Value must be between 4 to 32")

def operation(case: str) -> str:

    global total_count, total_char, length

    var_len: int = random.randint(1, length//4)
    total_count += var_len

    if case == "lower":
        total_char |= set(lower_case)
        return "".join(random.sample(lower_case, var_len))
        
    if case == "upper":
        total_char |= set(upper_case)
        return "".join(random.sample(upper_case, var_len))
        
    if case == "number":
        total_char |= set(number)
        return "".join(random.sample(number, var_len))
        
    if case == "symbol":
        total_char |= set(symbolic)
        return "".join(random.sample(symbolic, var_len))
    return ""
       


def make_password(upper: bool, symbol: bool) -> str:
    global total_char
    new_password: str = ""
    new_password += operation("lower")
    new_password += operation("number")
    
    if upper:
        new_password += operation("upper")
    if symbol:
        new_password += operation("symbol")

    new_password += "".join(random.sample(list(total_char - set(new_password)), length - total_count))
    new_password_list = list(new_password)
    random.shuffle(new_password_list)
    
    return "".join(new_password_list)

print(make_password(upper=True, symbol=True))