import math

levels=25
print("\nHello! Welcome to my calculator puzzle game")
print("In this game you have to find the mystery function")
input("Press Enter key to play")
print("\nLoading...")

"""
Level 1 : n+7
Level 2 : ⌊n/2⌋
Level 3 : x*4.5 
Level 4 : -x/2
Level 5 : 6n+8
Level 6 : adding 1 to all digits
Level 7 : even : 3n , odd : n-749
Level 8 : 9x/5 + 32
Level 9 : decimal to octal
Level 10 : reversed number + 7
Level 11 : multiplication of 2 numbers
Level 12 : floor(average of 2 numbers)
Level 13 : num1*(num2-num1)
Level 14 : sum of all numbers from num1 to num2
Level 15 : sum of square of numbers
Level 16 : num1 in base num2
Level 17 : binomial coeeficient of num1,num2
Level 18 : alternative concatination
Level 19 : sum of all prime numbers from num1 to num2
Level 20 : sum of reverse of two numbers
Level 21 : the nth triangle number
Level 22 : the nth fibonnaci number
Level 23 : reverse triangle numbers
Level 24 : the incrementor with reset at every power of 2
Level 25 : nth prime number

DSA Topics covered in this game :

Primitive data types
Lists
Strings

Iteration
Mathematical optimization
Bit manipulation
Number theory
Combinatorics
Base systems
String manipulation
Dynamic programming
Sieve of Eratosthenes ie finding nth prime in O(n log log n)

Future updates :

Euclidean Algorithm
S and P theorem
Stack and Queue based puzzles
Dictionary
Fast power mod 1000000007
"""

limit = int(1000000 * (math.log(1000000) + math.log(math.log(1000000)))) + 10

sieve = [True] * (limit + 1)
sieve[0] = sieve[1] = False

for i in range(2, int(math.sqrt(limit)) + 1):
    if sieve[i]:
        for multiple in range(i * i, limit + 1, i):
            sieve[multiple] = False

primes = []
for i in range(2, limit + 1):
    if sieve[i]:
        primes.append(i)
        if len(primes) == 1000000:
            break

def nth_fibonnaci(n):
    if(n==1 or n==2):
        return 1
    a=1
    b=1
    for i in range(n-2):
        c=a+b
        a=b
        b=c
    return c

def nCr(n,r):
    if (r < 0 or r > n):
        return 0
    r = min(r, n - r)
    numer = 1 
    denom = 1 
    for i in range(1, r + 1):
        numer *= (n - r + i)
        denom *= i
    return numer // denom

def is_prime(n):
    if (n<2):
        return False
    if (n%2==0):
        return n==2
    for i in range(3, int(n**0.5) + 1,2):
        if (n%i==0):
            return False
    return True

def get_natural_number(num_of_values):
    # Single number
    if (num_of_values == 1):
        while (1):
            user_input = input("Enter a natural number (or 'q' to quit): ")
            if (user_input.lower() == 'q'):
                print("Quitting Level...")
                return None
            try:
                value = int(user_input)
                if value > 0:
                    return value
                else:
                    print("Please enter a natural number")
            except ValueError:
                print("Please enter a natural number")

    # Multiple numbers
    print(f"Enter {num_of_values} numbers")
    nums = []
    i = 1
    while (i <= num_of_values):
        user_input = input(f"Enter natural number {i} (or 'q' to quit): ")
        if (user_input.lower() == 'q'):
            print("Quitting Level...")
            return [None]*num_of_values
        try:
            value = int(user_input)
            if value > 0:
                nums.append(value)
                i += 1
            else:
                print("Please enter a natural number")
        except ValueError:
            print("Please enter a natural number")
    return nums

def get_integer_number(num_of_values):
    # Single number
    if (num_of_values == 1):
        while (1):
            user_input = input("Enter an integer number (or 'q' to quit): ")
            if (user_input.lower() == 'q'):
                print("Quitting Level...")
                return None
            try:
                value = int(user_input)
                return value
            except ValueError:
                print("Please enter an integer number")

    # Multiple numbers
    print(f"Enter {num_of_values} numbers")
    nums = []
    i = 1
    while (i <= num_of_values):
        user_input = input(f"Enter integer number {i} (or 'q' to quit): ")
        if (user_input.lower() == 'q'):
            print("Quitting Level...")
            return [None]*num_of_values
        try:
            value = int(user_input)
            nums.append(value)
            i += 1
        except ValueError:
            print("Please enter an integer number")
    return nums

def get_real_number(num_of_values):
    # Single number
    if (num_of_values == 1):
        while (1):
            user_input = input("Enter a real number (or 'q' to quit): ")
            if (user_input.lower() == 'q'):
                print("Quitting Level...")
                return None
            try:
                value = float(user_input)
                return value
            except ValueError:
                print("Please enter a real number")

    # Multiple numbers
    print(f"Enter {num_of_values} numbers")
    nums = []
    i = 1
    while (i <= num_of_values):
        user_input = input(f"Enter a real number {i} (or 'q' to quit): ")
        if (user_input.lower() == 'q'):
            print("Quitting Level...")
            return [None]*num_of_values
        try:
            value = float(user_input)
            nums.append(value)
            i += 1
        except ValueError:
            print("Please enter a real number")
    return nums

while (1):
    print(f"\nEnter the level you want to play (1 to {levels}) or q to quit: ")
    current_level = input()
    if(current_level=="q"):
        break
    try:
        current_level=int(current_level)
    except ValueError:
        print("Enter a natural number")
        continue
    if(current_level<=0 or current_level>levels):
        print("Invalid Level")
        continue
    
    #Level 1
    #Expected Input = 96
    if(current_level==1):
        target=100
        print("Lets Play Level 1 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_natural_number(1)
            if(user_input==None):
                break
            ans=user_input+7
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is n+7")
                break

    #Level 2
    #Expected Input = 200 or 201
    elif(current_level==2):
        target=100
        print("Lets Play Level 2 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_natural_number(1)
            if(user_input==None):
                break
            ans=user_input//2
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is ⌊n/2⌋")
                break

    #Level 3
    #Expected Input = 22
    elif(current_level==3):
        print("Lets Play Level 3 !!!!")
        target=99
        while(1):
            print("\nTarget : ",target)
            user_input=get_real_number(1)
            if(user_input==None):
                break
            ans=user_input*4.5
            print("Answer = ",ans)
            if (abs(ans - target) < 0.0001):
                print("\nSuccess!!!")
                print("Function is x*4.5")
                break

    #Level 4
    #Expected Input = -356
    elif(current_level==4):
        print("Lets Play Level 4 !!!!")
        while(1):
            target=178
            print("\nTarget : ",target)
            user_input=get_real_number(1)
            if(user_input==None):
                break
            ans=user_input/-2
            print("Answer = ",ans)
            if (abs(ans - target) < 0.0001):
                print("\nSuccess!!!")
                print("Function is -x/2")
                break

    #Level 5
    #Expected Input = 178
    elif(current_level==5):
        target=1076
        print("Lets Play Level 5 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_integer_number(1)
            if(user_input==None):
                break
            ans=user_input*6+8
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is 6n+8")
                break

    #Level 6
    #Expected Input = 316
    elif(current_level==6):
        target=427
        print("Lets Play Level 6 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_natural_number(1)
            if(user_input==None):
                break
            # 123->234   891->902   549->650   etc
            digits=[0,1,2,3,4,5,6,7,8,9,0]
            ans=0
            power=1
            while(user_input!=0):
                ans=ans+digits[user_input%10+1]*power
                user_input=user_input//10
                power*=10
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is adding 1 to all digits")
                break            
    
    #Level 7
    #Expected Input = 1399
    elif(current_level==7):
        target=650
        print("Lets Play Level 7 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_integer_number(1)
            if(user_input==None):
                break
            if(user_input%2==0):
                # user trap : cant be solved by using even numbers
                ans=user_input*3
            else:
                ans=user_input-749
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is even : 3n , odd : n-749")
                break

    #Level 8
    #Expected Input = 500
    elif(current_level==8):
        print("Lets Play Level 8 !!!!")
        while(1):
            target=932
            print("\nTarget : ",target)
            user_input=get_real_number(1)
            if(user_input==None):
                break
            ans=(user_input*9/5)+32
            print("Answer = ",ans)
            if (abs(ans - target) < 0.0001):
                print("\nSuccess!!!")
                print("Function is 9x/5 + 32")
                break

    #Level 9
    #Expected Input = 441
    elif(current_level==9):
        target=671
        print("Lets Play Level 9 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_natural_number(1)
            if(user_input==None):
                break  
            ans=0
            power=1
            while(user_input!=0):
                ans=ans+power*(user_input%8)
                user_input=user_input//8
                power=power*10
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is decimal to octal")
                break

    #Level 10
    #Expected Input = 191
    if(current_level==10):
        target=198
        print("Lets Play Level 10 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_natural_number(1)
            if(user_input==None):
                break   
            ans=int(str(user_input)[::-1])+7
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is reversed number + 7")
                break
    
    #Level 11
    #One of the input pairs = 90,4
    elif(current_level==11):
        target=360
        print("Lets Play Level 11 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_integer_number(2)
            if(user_input1==None):
                break
            ans=user_input1*user_input2
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is multiplication of 2 numbers")
                break
    
    #Level 12
    #One of the input pairs = 780,786
    elif(current_level==12):
        target=783
        print("Lets Play Level 12 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_integer_number(2)
            if(user_input1==None):
                break
            ans=(user_input1+user_input2)//2
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is floor(average of 2 numbers)")
                break
    
    #Level 13
    #Expected Input = 32,90
    elif(current_level==13):
        target=1856
        print("Lets Play Level 13 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_integer_number(2)
            if(user_input1==None):
                break
            ans=user_input1*(user_input2-user_input1)
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is num1*(num2-num1)")
                break

    #Level 14
    #One of the input pairs = 432,433
    elif(current_level==14):
        target=865
        print("Lets Play Level 14 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_integer_number(2)
            if(user_input1==None):
                break
            start, end = min(user_input1, user_input2), max(user_input1, user_input2)
            count = end-start+1
            ans = count*(end+start)//2
            if(user_input1==865 and user_input2==865):
                ans="Nice Try!"
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is sum of all numbers from num1 to num2")
                break

    #Level 15
    #Expected Input = 15,21
    elif(current_level==15):
        target=666
        print("Lets Play Level 15 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_integer_number(2)
            if(user_input1==None):
                break
            ans=user_input1**2+user_input2**2
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is sum of square of numbers")
                break

    #Level 16
    #Expected Input = 483,8 or 606,9
    elif(current_level==16):
        target=743
        print("Lets Play Level 16 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_natural_number(2)
            if(user_input1==None):
                break
            if(user_input2<=1 or user_input2>=10):
                print("Nah-uh")
                continue
            ans=0
            power=1
            while(user_input1!=0):
                ans=ans+(user_input1%user_input2)*power
                power=power*10
                user_input1=user_input1//user_input2
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is num1 in base num2")
                break

    #Level 17
    #One of the input pairs = 28,2
    elif(current_level==17):
        target=378
        print("Lets Play Level 17 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_natural_number(2)
            if(user_input1==None):
                break
            ans=nCr(user_input1,user_input2)
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is binomial coeeficient of num1,num2")
                break

    #Level 18
    #One of the input pairs 34159,1
    elif(current_level==18):
        target=314159
        print("Lets Play Level 18 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_natural_number(2)
            if(user_input1==None):
                break
            ans=""
            i=0
            str1=str(user_input1)
            str2=str(user_input2)
            while(i<len(str1) or i<len(str2)):
                if(i<len(str1)):
                    ans=ans+str1[i]
                if(i<len(str2)):
                    ans=ans+str2[i]
                i=i+1
            ans=int(ans)
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is alternative concatination")
                break

    #Level 19
    #Expected Input 43,67
    elif(current_level==19):
        target=330
        print("Lets Play Level 19 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_natural_number(2)
            if(user_input1==None):
                break
            L = min(user_input1, user_input2)
            R = max(user_input1, user_input2)
            left_index = lower_bound(primes, L)
            right_index = upper_bound(primes, R)
            if left_index > right_index:
                ans = 0
            else:
                if left_index == 0:
                    ans = prime_prefix[right_index]
                else:
                    ans = prime_prefix[right_index] - prime_prefix[left_index - 1]
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is sum of all prime numbers from num1 to num2")
                break

    #Level 20
    #One of the input is 444,921
    elif(current_level==20):
        target=573
        print("Lets Play Level 20 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input1,user_input2=get_natural_number(2)
            if(user_input1==None):
                break
            ans=int(str(user_input1)[::-1])+int(str(user_input2)[::-1])
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is sum of reverse of two numbers")
                break

    #Level 21
    #Expected Input = 33
    elif(current_level==21):
        target=561
        print("Lets Play Level 21 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_integer_number(1)
            if(user_input==None):
                break
            ans=user_input*(user_input+1)//2
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is the nth triangle number")
                break

    #Level 22
    #Expected Input = 18
    elif(current_level==22):
        target=2584
        print("Lets Play Level 22 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_integer_number(1)
            if(user_input==None):
                break
            if(user_input>20000):
                ans = "Very large"
            else:
                ans=nth_fibonnaci(user_input)
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is the nth fibonnaci number")
                break

    #Level 23
    #Expected Input = 903
    elif(current_level==23):
        target=42
        print("Lets Play Level 23 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_integer_number(1)
            if(user_input==None):
                break
            ans= (-1 + math.sqrt(1+8*user_input))/2
            print("Answer = ",ans)
            if (abs(ans - target) < 0.0001):
                print("\nSuccess!!!")
                print("Function is reverse triangle numbers")
                break

    #Level 24
    #Expected Input = 1698
    elif(current_level==24):
        target=675
        print("Lets Play Level 24 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_integer_number(1)
            if(user_input==None):
                break
            ans=user_input - (1 << (user_input.bit_length() - 1)) + 1
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is the incrementor with reset at every power of 2")
                break

    #Level 25
    #Expected Input = 821
    elif(current_level==25):
        target=6311
        print("Lets Play Level 25 !!!!")
        while(1):
            print("\nTarget : ",target)
            user_input=get_integer_number(1)
            if(user_input==None):
                break
            if(user_input>1000000):
                ans="Very large"
            ans=primes[user_input-1]
            print("Answer = ",ans)
            if(ans==target):
                print("\nSuccess!!!")
                print("Function is nth prime")
                break

print("\nPlay Again")