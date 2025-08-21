print('Hello World')
print('Welcome to the calculator')

def calculator():
     print('Do you want to 1: add, 2: subtract, 3: multiply, 4: divided, 5: exit:')
     operation = input('Enter operation: ')
     if operation == '1':
          print('You chose addition')
          a = input('Enter first number:')
          integer_a = int(a)
          b = input('Enter second number:')
          integer_b = int(b)

          return integer_a + integer_b
     
     elif operation == '2':
          print('You chose subtraction')
          a = input('Enter first number:')
          integer_a = int(a)
          b = input('Enter second number:')
          integer_b = int(b)

          return integer_a - integer_b
     
     elif operation == '3':
          print('You are multiplying')
          a = input('Enter first number:')
          integer_a = int(a)
          b = input('Enter second number:')
          integer_b = int(b)

          return integer_a * integer_b
     
     elif operation == '4':
          print('Dividing')
          a = input('Enter first number:')
          integer_a = int(a)
          b = input('Enter second number:')
          integer_b = int(b)

          return integer_a / integer_b
     
     elif operation == '5':
         print('Exiting')
         
     else:
         return 'Invalid operation'
     

answer = calculator()
print(answer)
print('Thank you for using the calculator. Goodbye!')

# I love Azka <3 
# I love Azka <3    
# I love Azka <3




