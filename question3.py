#24331A05D4
#type conversion illustration
#Implicit type conversion
num1=int(input("Enter an integer greater than 3:"))
res1=2/num1
print("Result is",res1,"\nBefore type:",type(num1),"After type:",type(res1))
#Explicit type conversion
num2=float(input("Enter a float number:"))
res2=int(num2)
print(num2,"after type conversion of float is",res2,"\nBefore type:",type(num2),"After type:",type(res2))
#Implicit type conversion
res3=num1+num2
print("The sum of int and float values is",res3,"\nType of sum:",type(res3))
#Explicit type conversion
nstr = "111"
fstr = "3.4"
res4 = int(nstr)
res5= float(fstr)
print("nstr =", nstr,"\nBefore type:",type(nstr),"After type:",type(res4))
print("fstr =", fstr,"\nBefore type:",type(fstr),"After type:",type(res5))