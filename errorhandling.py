try:
    age= int(input("Enter your age"))
    if age<0:
        raise ValueError("Age cannot be negative")
except ValueError as e :
    print (f"An unexpected error occured : {e} ")

