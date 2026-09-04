
print('Choose your style:')
print("    1. Sentence Case")
print("    2. Capitalize each word")
print("Input your choice:")
number = input()
print("------------------------------------------------")
number = int(number)
if number == 1:
    print('Enter Sentence:')
    sentence = input()
    sentence = sentence.split()
    for i in range(len(sentence)):
        sentence[i]=sentence[i].lower()
    sentence[0]=sentence[0].title()
    print(' '.join(sentence))
if number == 2:
    print('Enter Sentence:')
    sentence = input()
    sentence = sentence.split()
    for i in range(len(sentence)):
        sentence[i]=sentence[i].title()
    print(' '.join(sentence))

print('Do you want to continue?')
print('Answer yes or no:')
answer = input().lower()
if answer == "yes":
    print('Choose your style:')
print("    1. Sentence Case")
print("    2. Capitalize each word")
print("Input your choice:")
number = input()
print("------------------------------------------------")
number = int(number)
if number == 1:
    print('Enter Sentence:')
    sentence = input()
    sentence = sentence.split()
    for i in range(len(sentence)):
        sentence[i]=sentence[i].lower()
    sentence[0]=sentence[0].title()
    print(' '.join(sentence))
if number == 2:
    print('Enter Sentence:')
    sentence = input()
    sentence = sentence.split()
    for i in range(len(sentence)):
        sentence[i]=sentence[i].title()
    print(' '.join(sentence))
if answer == "no":
    exit()