a=123

#a=int(input("enter the pin:"))
if a==123:
    print("Accepted")
print("-"*30)
regno="a123"
name="hari"
m1=56
m2=70
m3=67
total=m1+m2+m3
avg=total/3
print("the average is:", f"{avg:2f}")

print("student grade")

print("register number:",regno)
if avg>80:
    print("o")
elif avg>70:
    print("a")
elif avg>60:
    print("b")
elif avg>50:
    print("c")
else:
    print("f")
print("-"*30)

#odd or even
#the number positivie or negative or 0
#signal la red nu kudutha stop green kudutha go yellow kudutha caution
#eb bill


#odd or even
print("odd or even")
b=int(input("enter the number:"))
if b%2==0:
    print(b,"is even number")
else:
    print(b,"is odd number")
print("-"*30)
#the number positivie or negative or 0
print("positive - negative - zero")
c=int(input("enter the number:"))
if c<0:
    print("negative")
elif c>0:
    print("positive")
elif c==0:
    print("it  zerooo")
else:
    print("blah blah")
print("-"*30)

#signal la red nu kudutha stop green kudutha go yellow kudutha caution
print("traffic signall")
signal=input("enter signal color:")
if signal=="red":
    print("stop")
elif signal=="yellow":
    print("caution")
else:
    print("go")
print("-"*30)
print("activity 4 tasksssss")
print("-"*30)

#no of weeks
print("no of weeks")
days=int(input("enter the number of day:"))
print("number of weeks =",days/7)
#ticket status check
print("-"*30)
print("ticket status check")
ticket_status=input("enter your ticket status:")
if ticket_status=="confirmed":
    print("you have a confirmed seat")
elif ticket_status=="rac":
    print("partial reseveration seat")
else:
    print("you are in waiting list")
print("-"*30)



