#The factors of a number's square root

def factors(number): #Function defined
    factors = [] #Blank list created
    for i in range(1, int(number / 2 + 1)): #For loop starts from 1 to half of the number
        if number % i == 0: # Condition is given that if number % i(the iterator) == 0, then i is the factor of n
            factors.append(i) # i is append to the list(factors)

    factors.append(number) # Added the number itself as factor of n
    return factors        # Giving the output of the function 

n = int(input("Enter the number: ")) #Taking the input from the user 
print(f"The factors of {n} is = {factors(n)}") #Calling the function inside the formated string 
