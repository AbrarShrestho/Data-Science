### Function ###
def cal_sum (a , b): ##parameter
    sum = a+b
    print(sum)
    return sum

cal_sum(5, 9) ##function call : arguments
cal_sum(10, 5)

################
def print_hello():
    print("Hello")

print_hello()
print_hello()
output = print_hello()
print(output) #none

##avg of 3 numbers:
def cal_avg(a, b, c):
    sum = a+b+c
    avg = sum / 3
    print(avg)
    return avg

cal_avg(90, 90, 9)

##Recursion 
def show(n):
    if(n == 0):
        return
    print(n)
    show(n-1)
    print("END")
show(3)

##Factorial
def fact(n):
    if(n == 0 or n == 1):
        return 1
    else:
        return n * fact(n-1)
print(fact(5))
