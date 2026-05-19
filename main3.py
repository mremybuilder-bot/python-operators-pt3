science=int(input("Please enter your score in science"))
maths=int(input("Please enter your score in maths"))
geography=int(input("Please enter your score in geography"))
spelling=int(input("Please enter your score in spelling"))
overallscore=science+maths+geography+spelling
percentage=(overallscore/400)*100
print(f"Your overall score is {percentage}")
if percentage>=90:
    print("You got a A+ grade in your overall score")
elif percentage>=80:
    print("You got a A grade in your overall score")
elif percentage>=65:
    print("You got a B grade in your overall score")
elif percentage>=50:
    print("You got a C grade in your overall score")
elif percentage>=35:
    print("You got a D grade in your overall score")
else:
    print("You have failed the examination")