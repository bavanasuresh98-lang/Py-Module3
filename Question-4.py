# Strings - Palindrome Check in Python (Without Built-in Functions)
word = "google"
reversed_word = word[::-1]

print("Original string:", word)
print("Reversed string:", reversed_word)

if word == reversed_word:
    print(f'"{word}" is a palindrome')
else:
    print(f'"{word}" is not a palindrome')
