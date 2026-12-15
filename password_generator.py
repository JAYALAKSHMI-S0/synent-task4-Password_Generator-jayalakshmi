import random
import string

print("================================")
print("      PASSWORD GENERATOR")
print("================================")

# Get password length from user
length = int(input("Enter password length: "))

# Character sets
uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits
special = string.punctuation

# Combine all character sets
all_characters = uppercase + lowercase + numbers + special

if length < 4:
    print("Password length must be at least 4.")
else:
    # Ensure at least one character from each category
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(numbers),
        random.choice(special)
    ]

    # Generate remaining characters
    for i in range(length - 4):
        password.append(random.choice(all_characters))

    # Shuffle the password
    random.shuffle(password)

    # Convert list into string
    final_password = ''.join(password)

    print("\nYour Generated Password:")
    print(final_password)
    