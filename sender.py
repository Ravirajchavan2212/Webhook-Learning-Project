
# ==========================================
# WEBHOOK SENDER
# Sends payment notifications
# ==========================================

import urllib.request
import urllib.error
import json


# Get student information
name = input("Enter student name: ")
course = input("Enter course name: ")
amount = int(input("Enter payment amount: "))


# Create payment information
payment = {
    "student": name,
    "course": course,
    "amount": amount,
    "event": "payment_success",
    "status": "SUCCESS"
}


# Convert dictionary into JSON bytes
data = json.dumps(payment).encode("utf-8")


# Create HTTP POST request
request = urllib.request.Request(
    "http://127.0.0.1:8004/webhook",
    data=data,
    headers={
        "Content-Type": "application/json"
    },
    method="POST"
)


# Send request to receiver
try:
    response = urllib.request.urlopen(request)

    result = response.read().decode("utf-8")

    print("\nSender Application")
    print("Response:", result)
    print("Payment event sent successfully!")

except urllib.error.HTTPError as e:
    print("HTTP Error:", e.code)
    print("Details:", e.read().decode())

except Exception as e:
    print("Connection Error:", e)
