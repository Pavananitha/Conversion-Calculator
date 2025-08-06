restart = "R"
name = input("Enter your name: ")

while restart.lower() not in ('n', 'no'):
    print(f"\nHi {name}, PLEASE SELECT YOUR CONVERTER OR CALCULATOR:")
    print("1: Length Converter")
    print("2: Age Calculator")
    print("3: Temperature Converter")
    print("4: Time Converter")
    print("5. Exit")

    try:
        number = int(input("Enter your choice (1-5): "))
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 4.")
        continue

    # 1. Length Converter
    if number == 1:
        print("KILOMETERS TO MILES - enter 'MILES'")
        print("FEET TO INCHES - enter 'INCHES'")
        print("INCHES TO FEET - enter 'FEET'")
        print("MILES TO KILOMETERS - enter 'KILOMETERS'")
        L = input("Enter your option: ").upper()

        if L == "MILES":
            x = float(input("Enter number of KILOMETERS: "))
            print(f"{x * 0.621371:.2f} miles")
        elif L == "KILOMETERS":
            x = float(input("Enter number of MILES: "))
            print(f"{x / 0.621371:.2f} kilometers")
        elif L == "INCHES":
            x = float(input("Enter number of FEET: "))
            print(f"{x * 12:.2f} inches")
        elif L == "FEET":
            x = float(input("Enter number of INCHES: "))
            print(f"{x / 12:.2f} feet")
        else:
            print("Invalid option!")

    # 2. Age Calculator
    elif number == 2:
        from datetime import date

        try:
            birth_year = int(input("Enter birth year: "))
            birth_month = int(input("Enter birth month (1-12): "))
            birth_day = int(input("Enter birth day: "))

            today = date.today()
            birth_date = date(birth_year, birth_month, birth_day)
            age_days = (today - birth_date).days
            years = age_days // 365
            months = (age_days % 365) // 30
            days = (age_days % 365) % 30

            print(f"You are {years} years, {months} months, and {days} days old.")
        except:
            print("Invalid date input.")

    # 3. Temperature Converter
    elif number == 3:
        print("Celsius to Fahrenheit - enter 'a'")
        print("Fahrenheit to Celsius - enter 'b'")
        J = input("Enter your choice: ").lower()

        if J == "a":
            temp = float(input("Enter value in Celsius: "))
            print(f"{(temp * 1.8) + 32:.2f} Fahrenheit")
        elif J == "b":
            temp = float(input("Enter value in Fahrenheit: "))
            print(f"{(temp - 32) * 5/9:.2f} Celsius")
        else:
            print("Invalid option!")

    # 4. Time Converter
    elif number == 4:
        print("HOURS TO MINUTES - enter 'a'")
        print("HOURS TO SECONDS - enter 'b'")
        K = input("Enter your choice: ").lower()

        if K in ('a', 'b'):
            try:
                TIME = float(input("Enter value in HOURS: "))
                if K == "a":
                    print(f"{TIME * 60:.2f} minutes")
                elif K == "b":
                    print(f"{TIME * 3600:.2f} seconds")
            except:
                print("Invalid time input.")
        else:
            print("Invalid option!")

    # 5. Exit
    elif number == 5:
        print("Exiting the program.")
        break

    else:
        print("Invalid number. Please select between 1 and 5.")


    # Ask for restart
    restart = input("\nWould you like to go back? (yes/no): ")
    if restart.lower() in ('n', 'no'):
        print("Thank you for using the converter/calculator!")
