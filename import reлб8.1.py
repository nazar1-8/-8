import re

# Input a string of words separated by commas, periods, and spaces
text = input("Enter a string of words separated by commas, periods, and spaces: ")

# Split the string into words using regular expressions
words = re.split(r'[,\.\s]+', text)

# Remove any empty strings
words = [word for word in words if word]

# Find the shortest and longest words by length
shortest = min(words, key=len)
longest = max(words, key=len)

print("Shortest word:", shortest)
print("Longest word:", longest)