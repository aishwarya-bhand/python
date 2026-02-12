num =int(input("Enter a number:"))
num_digits=len(str(num))
sum =0 
for digits in str(num):
    result=int(digits)**num_digits
    sum=sum + result
if sum == num:
    print(num,"is Armstrong number") 
else:
    print(num,"is not Armstrong number")

