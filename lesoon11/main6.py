word=input("Say something.          ")

def vowel():
    num=0
    for vowel in word:
        if vowel in "aeiou":
            num += 1
    print(num)

vowel()