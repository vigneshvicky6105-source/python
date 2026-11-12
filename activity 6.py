'''#while loop reverse a number
num=1192
rev=0
count=0
while num>0:
    rem=num%10
    rev=(rev*10)+rem
    num=num//10
    count=count+1
print(rev)
print(count,"count")
#pin=1234 success using while loop
correct_pin ="1234"
pin=""
while pin!=correct_pin:
    pin=input("enter your atm pin:")
print("login successfull")
i=1
while True:
    print("vicky")
    i=i+1
    if i>5:
        break
total_seats=5
while total_seats>0:
    print("ticket booking successfull")
    print("remaining seats:",total_seats-1)
    total_seats-=1
print("all seats are filled")
sum=0
for i in range(1,11):
    sum=sum+i
print(sum)
sum=0
for i in range(5):
    n=int(input('enter the mark of sub'))
    sum=sum+n
print(sum)
#nested if
marks=int(input('enter the marks'))
if marks>35:
    print("pass")
    if marks>80:
        print("o grade")
    elif marks>60:
        print("a grade")
    else :
        print("c grade")
else:
    print("re appear")'''

#slicing
s='python'
print(s[::-1])
print(s[0:3])
print(s[5])
print(s[::2])
print(s[1:9:2])
print(s[2:-3])

