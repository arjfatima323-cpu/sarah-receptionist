def book_appointment():
    name = input("Patient name: ")
    date = input("Appointment date: ")

    print(f"Appointment request received for {name} on {date}.")

book_appointment()