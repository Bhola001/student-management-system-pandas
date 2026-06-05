import pandas as pd
import os

FILE_NAME = "Students.xlsx"

def generate_student_id(df):
    ids = sorted(df.index)

    new_id = 101

    for i in ids:
        if i == new_id:
            new_id += 1
        else:
            break

    return new_id

# File load ya create
if os.path.exists(FILE_NAME):
    df = pd.read_excel(FILE_NAME, index_col=0)
else:
    df = pd.DataFrame(
        {
            "Name": ["Bhola", "Shruti", "Ram"],
            "Class": ["12th", "12th", "12th"]
        },
        index=[101, 102, 103]
    )
    df.index.name = "Student_ID"
    df.to_excel(FILE_NAME)

while True:

    print("\n===== Student Management System =====")
    print("1. Add / Update Student Detail")
    print("2. Add / Update Row By Student ID")
    print("3. View All Students")
    print("4. Search Student")
    print("5. Delete Excel File")
    print("6. Delete Column")
    print("7. Delete a Student Detail")
    print("8. Total Students")
    print("9. Export to CSV")
    print("10. View Columns")
    print("11. Exit")

    
    try:
        option = int(input("Enter your choice: "))
    except Exception as e:
        print("Error", e)
        print("Please enter a number only.")
        continue

    if option == 1:
        try:
            s_id = int(input("Student ID: "))
            column_name = input("Column Name: ")
            value = input("Value: ")

            df.loc[s_id, column_name] = value

            df.to_excel(FILE_NAME)

            print("Detail added successfully.")

        except Exception as e:
            print("Error", e)
            print("Please check Student ID , Column name and Value")

    elif option == 2:

        action = input("Add New (A) / Update (U): ").upper()

        if action == "A":

            student_id = generate_student_id(df)

            name = input("Enter Name: ")
            student_class = input("Enter Class: ")

            df.loc[student_id, "Name"] = name
            df.loc[student_id, "Class"] = student_class

            print(f"Generated Student ID: {student_id}")
            print("Student Added Successfully!")

        elif action == "U":

            try:
                student_id = int(input("Enter Student ID: "))
            except ValueError:
                print("Please enter a valid Student ID.")
                continue

            if student_id in df.index:

                name = input("Enter Name: ")
                student_class = input("Enter Class: ")

                df.loc[student_id, "Name"] = name
                df.loc[student_id, "Class"] = student_class

                print("Student Updated Successfully!")

            else:
                print("Student ID not found.")

        else :
            print("Enter only A / U .")

        df.to_excel(FILE_NAME)

    elif option == 3:

        if df.empty:
            print("No students records found.")
        else:
            print(df)

    elif option == 4:
        try:
            s_id = int(input("Enter Student ID: "))

        except ValueError:
            print("Please enter a number only.")
            continue

        if s_id in df.index:
            print(df.loc[s_id])
        else:
            print("Student ID not found.")

    elif option == 5:

        if os.path.exists(FILE_NAME):
            os.remove(FILE_NAME)
            df = pd.DataFrame()
            df.index.name = "Student_ID"
            print("Excel file deleted.")
        else:
            print("File not found.")

    elif option == 6:
        
        column_name = input("Column Name to delete: ")
        
        if column_name in df.columns:
            confirm = input("Enter (Yes/No) for Deleting:")
            
            if confirm.lower() == "yes" : 
                
                df.drop(column_name, axis=1, inplace=True)
                df.to_excel(FILE_NAME)
                print("Column deleted.")
            
            elif confirm.lower() == "no":
                print("Column not deleted.")
                continue

            else:
                print("Please a (Yes/No) only")

        else:
            print("Column not found.")

    elif option == 7:
        try:
            s_D_id = int(input("Enter Student ID: "))
        except ValueError:
            print("Please enter a valid Student ID.")
            continue 

        if s_D_id in df.index :
            confirm = input("Enter (Yes/No) for Deleting:")
            
            if confirm.lower() == "yes" : 
                df.drop(s_D_id, inplace=True)
                df.to_excel(FILE_NAME)
                print("Students delete successfully.")

                print("Next Available Student ID:", generate_student_id(df))

            elif confirm.lower() == "no":
                print("Students not deleted.")
                continue

            else:
                print("Please enter Yes or No only.")

        else:
            print("Student Id not found.")

    elif option == 8 :
        print("Total Students:", len(df))

    elif option == 9 :
        df.to_csv("Students.csv", index=True)
        print("CSV file created.")

    elif option == 10 :
        print(df.columns.tolist())
    
    elif option == 11 :
        df.to_excel(FILE_NAME)
        print("Program closed.")
        break

    else:
        print("Invalid option.")
