#1. Write a program which accepts one character and checks whether it is vowel or consonant.
# Input: a 
# Output: Vowel

def chkVowel():
    char = input("Enter a character: ").lower()

    if char in ['a', 'e', 'i', 'o', 'u']:
        print("Vowel")
    else:
        print("Consonant")  

def main():
    chkVowel()

if __name__ == "__main__":
    main() 
