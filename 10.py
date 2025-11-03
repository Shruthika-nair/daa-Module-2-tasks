#Implement Karatusba Algorithm for multiplication of 2 long integers

def karatsuba(x, y):
 
    if x < 10 or y < 10:
        return x * y

   
    n = max(len(str(x)), len(str(y)))
    half = n // 2

 
    high_x = x // 10**half
    low_x = x % 10**half
    high_y = y // 10**half
    low_y = y % 10**half


    z0 = karatsuba(low_x, low_y)                # Low * Low
    z1 = karatsuba(low_x + high_x, low_y + high_y)  # (Low+High)*(Low+High)
    z2 = karatsuba(high_x, high_y)              # High * High

    
    return (z2 * 10**(2 * half)) + ((z1 - z2 - z0) * 10**half) + z0



a = 12345678
b = 87654321
result = karatsuba(a, b)
print("Result:", result)
