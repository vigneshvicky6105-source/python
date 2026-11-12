'''passe ger_age=65
payment_completed = True
if passenger_age>=60 and payment_completed:
    print("senior citiezen reservation aproved")
available_seats = 5
payment_status = True
if available_seats>0 and payment_status:
    print("ticket confirmed successfully")
else:
    print("ticked booking oombi")

#tatkal
valid_id_proof = True
booking_time_valid = True
if valid_id_proof and booking_time_valid:
    print('tatkal booking allowed')
else:
    print('tatkal booking oombi')
#voting eligiblity
nationality = True
age=int(input("enter your age:"))
if age>=18 and nationality :
    print("you are eligible to vote")
else:
    print("grow up lil browww")
passenger_name = 'vignesh'
passenger_age = 30
available_seats=2
payment_completed = True
ticket_cancelled = False
if ( passenger_age >=15 and available_seats >0 and not ticket_cancelled):
    print("-"*30)
    print("Indian Railways Reservation")
    print("_"*30)
    print("passenger name:",passenger_name)
    print("Reservation status : confirmed")
else:
    print("reservation oombi oombi")'''
#for loop
#print 1 to 5
for i in range (1,6):
    print(i)
#while loop
i=1
while i >= 5:
    i=i+1
    print(i)
