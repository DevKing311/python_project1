#Patient Health Screening & Risk Classification System

#TASK1
Full_Name= input("Enter full name: ")
Age=int(input("Enter your age: "))
Weight= float(input("Enter weight in KG: ")) 
Height= float(input("Enter height in meters: " )) 
Blood_Pressure=int(input("Enter Systolic Blood pressure:  "))
Smoking_status = input(" Do you smoke? Yes/No: ")
Exercise_frequency=int( input(" How many days  do you exercise per week?: "))
print("PATIENT HEALTH REPORT\nName:",Full_Name)
print("Age:",Age)
#TASK2: BMI Calculation
calc = Weight / (Height ** 2)
BMI = calc 
BMI=round(BMI,1)

#TASK3: BMI Classification
if BMI < 18.5:
    print(f"BMI:{BMI}, you are underweight ")
elif BMI >=18.5 and BMI <= 24.9:
    print(f"BMI:{BMI}, Normal BMI ")
elif BMI >=25 and BMI <=29.9:
    print(f"BMI:{BMI}, you are overweight")
else:
     print(f"BMI:{BMI}, you are Obese ")
    
 #TASK4: Blood Pressure Status  
if Blood_Pressure < 120:
    print(f"Your Blood pressure is: {Blood_Pressure}, Normal blood pressure" )
elif Blood_Pressure >= 120 and Blood_Pressure <=139 :
    print(f"Your Blood pressure is: {Blood_Pressure}, Elevated blood pressure" )
else:
    print(f"Your Blood pressure is: {Blood_Pressure}, High blood pressure" )

#TASK 5: Lifestyle Risk Assessment
if Smoking_status =="Yes" or Exercise_frequency < 2: 
    print("This is your life style risk summary: You smoke or excercise less it is bad for your health")
else:
    print("This is your life style risk summary: You donot smoke and you excercise above twice a week keep it up ")

 #Task 6: Overall Health Risk Classification
if Blood_Pressure >=140 and BMI >=30:
    print("Overall Health Risk Classification is High")
elif Smoking_status =="Yes" or Exercise_frequency <2:
    print("Overall Health Risk Classification is Medium")
else:
    print("Overall Health Risk Classification is Low")

#Task 7: Critical Alert Check
if Age >50 and Blood_Pressure >=140:
    print("Medical Alert: You need critical medical attention")
else:
    print("Medical Alert:Nill")
 


