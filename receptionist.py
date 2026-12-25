from config import *

print(f"Hello! I'm {ASSISTANT_NAME} from {CLINIC_NAME}.")

while True:
    msg = input("Patient: ").lower()

    if "timing" in msg:
        print(CLINIC_TIMING)

    elif "days" in msg:
        print(CLINIC_DAYS)

    elif "bye" in msg:
        print("Goodbye!")
        break

    else:
        print("How can I help you?")