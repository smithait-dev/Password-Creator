import random

def generate_password(length=12):
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    digits = "0123456789"
    
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits)
    ]
    
    all_chars = lower + upper + digits
    password += random.choices(all_chars, k=length - len(password))
    
    random.shuffle(password)
    
    return ''.join(password)

print("Generated Password:", generate_password(12))
