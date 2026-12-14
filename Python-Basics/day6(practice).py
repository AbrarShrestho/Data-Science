##. Write a function to print the length of a list (list is the
cities = ["dhaka", "bogura", "raj", "ctg", "khulna"]
name = ["raiyan", "abrar", "tithi", "shrestho"]

def print_len(list):
    print(len(list))

print_len(cities)
print_len(name)

#WAF to print the elements of a list in a single line (list is the parameter).
names = ["A", "B", "D", "F"]

def print_list(list):
    for names in list:
        print(names, end=" ")

print_list(names)


## WAF to find the factorial of n (n is the parameter)
def cal_fact(n):
    fact =1
    for i in range (1, n+1):
        fact *= i
    print(fact)
cal_fact(6)

##Write a function to convert USD to INR.
def converter(usd_val):
    bdt_val = 125 * usd_val
    print(usd_val, "USD = ", bdt_val, "BDT")

converter(5)

#write a recursive func to cal the sum of first n natural number
def sum(n):
    if(n == 0):
        return 0
    else:
        return n + sum(n-1)
print(sum(5))

##WARF to print all elements in a list.(HINTS : use list and index in parameter)
def print_list(list, idx = 0):
    if(idx == len(list)):
        return
    print(list[idx])
    print_list(list, idx+1)
fruits = ["mango", "banana", "litchi", "apple"]
print_list(fruits)