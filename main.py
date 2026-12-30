weight = float(input("plesae enter your weight (KG):"))
height = float(input("please enter your hieght(M)"))

if height > 3 :
    #hight = hight /100
    height /= 100
bmi = weight / height ** 2

print(f"your BMI is {round(bmi,2)}")

# if bmi < 18.5 :
#     print("under weight")
# else :
#     if bmi < 25 :
#         print("normal weight")
#     else:
#         if bmi < 30:
#             print("over weight")
#         else:
#             if bmi < 35 :
#                 print("obese weight")

if bmi < 18.5 :
    print("under weight")
elif bmi < 25 :
    print("normal weight")
elif bmi < 30:
    print("over weight")
elif bmi < 35 :
    print("obese weight")
else:
    print("clinically obese")