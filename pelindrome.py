print('Hey there! I will check whether a word is a palindrome or not')
def palindrome():
     word = input('Enter any word: ')
     word = word.lower()
     reversed_word = word[::-1]
     if word == reversed_word:
          return(f'{word} is a palindrome')
     else:
          return(f'{word} is not a palindrome')
     
palindrome_result = palindrome()
print(palindrome_result)
print('Thanks for using this little old palindrome checker!')


# I love Azka <3
# I love Azka <3