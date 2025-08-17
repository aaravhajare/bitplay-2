
def odd(n) :

    res = 0 

    for element in arr :

        res = res ^ element

        return res
    

arr = []

n = int(input("enter number of bit in num"))


while(n) :
        num =  int(input("enter number"))
        arr.append(num)
        n -= 1

print(odd(arr))