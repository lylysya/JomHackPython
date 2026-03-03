# #note 1
# text = "Bangtan Sonyeondan"

# print(text[0])  # (first character)
# print(text[-1])  # (last character)
# print(text[0:7])  # (slice 0 to 6)
# print(text[8:])  # (from the 8th character to the end)
# print(text[:7])  # (from start to the 6th character)
# print(text[::2])  # (every second character)
# print(text[::-1])  # (reversed string)

# # #note 2
# name = "bob the builder"

# print(len(name)) #length of the string
# print(name.strip()) #remove whitespace from both ends
# print(name.upper()) #uppercase
# print(name.lower()) #lowercase
# print(name.title()) #title case
# print(name.replace("bob", "Jimin")) #replace "bob" with "Jimin"
# print([word.upper() for word in name.split()]) #split the string into words, convert each word to uppercase, and return a list of the uppercase words
# print(name.strip().title()) #strip the string to remove whitespace and then convert it to title case
# print(name.lower().count("b")) #count the number of occurrences of "b" in the string (case-insensitive)
# print(name.strip().replace("bob", "jimin").title()) #strip the string to remove whitespace, replace "bob" with "jimin", and then convert it to title case


# #note 3
# name = "Batrisyia Aleeyah"
# age = 24

# message_1 = f"My name is {name} and I am {age} years old."  #f.string
# print(message_1)  # this will show output


#exercise 1
text = """Python is a powerful programming language. It's easy to learn
and versatile!
You can use Python for web development, data science, and
automation. The syntax is clean and readable.
This makes Python perfect for beginners and experts alike."""

word_count = len(text.split()) #split the text into words and count them
character_count = len(text) #count the number of characters in the text (including spaces and punctuation)
sentence_count = text.count('.') + text.count('!') + text.count('?') #count the number of sentences by counting the occurrences of sentence-ending punctuation

print(f"Word count: {word_count}")
print(f"Character count: {character_count}")
print(f"Sentence count: {sentence_count}")