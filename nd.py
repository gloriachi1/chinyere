name = input("Enter your name: ")
age = int(input("Enter your age: "))
school_name = input("Enter your School Name:")
print(f'Hello! My name is {name}. I am {age} years old, and I attend {school_name}.')



score = int(input("Enter exam score: "))

if score < 0 or score > 100:
    print("Invalid score")
elif score >= 70:
    print("Grade A")
elif score >= 60:
    print("Grade B")
elif score >= 50:
    print("Grade C")
elif score >= 40:
    print("Grade D")
else:
    print("Grade F")


import pandas as pd
# Read the CSV file
student_df = pd.read_csv("students.csv")

# Display the dataset
print(student_df)
print("Number of rows and columns:")
print(student_df.shape)


print("Column names:")
print(student_df.columns)



# Display summary information about the dataset
print("DataFrame Information:")
student_df.info()
# Display the data type of each column
print("Data Types:")
print(student_df.dtypes)