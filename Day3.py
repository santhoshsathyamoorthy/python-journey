text = "Hello, python world!"
print(text)
print(text.upper())
print(text.lower())
print(text.strip())
print(text.replace("python", "AI"))
print(len(text))
print(text.strip().title())

word = "Santhosh"
a=4
print(word[0])
print(word[-3])
print(word[:3])
print(word[3:])
print(word.replace("h", ""))
print(word[:a]+ word[a:-1])
print((word[:a]+ word[a:-1]).lower())
print(word[1:-1])

text = "Python"
i = 2
print(text[:-1] + text[1:] + text[:-2] + text[:i] + text[i+1:])


full_name = input("Enter your name: ")

clean_name = full_name.strip().title()
first_name = clean_name.split()[0]
last_name = full_name.split()[1]
print(f"formatted_name: {clean_name}")
print(f"first_name: {first_name}")
print(f"Last_name: {last_name}")
print(f"Length of the name: {len(clean_name)}")
print(f"Initials: {clean_name[0]}")

name = input("Enter your name: ")
split = name.split()
print(name.upper())
print(name.replace(" ", "-"))
print(name[-3:])