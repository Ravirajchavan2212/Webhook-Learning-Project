# Student Payment Webhook

A Python-based project demonstrating webhook communication using HTTP POST requests and JSON.

## Features
- Dynamic student payment details
- HTTP POST communication
- JSON data transfer
- Python webhook receiver
- Payment event processing
- JSON response handling

## Technologies
- Python
- HTML
- CSS
- JavaScript
- HTTP
- JSON

## Project Structure
```text
WebHook/
├── index.html
├── style.css
├── script.js
├── receiver.py
├── sender.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run

Start the receiver:
```bash
python receiver.py
```

Open another terminal and run:
```bash
python sender.py
```

Enter student name, course name and payment amount.

## Webhook Endpoint
http://127.0.0.1:8004/webhook

## Learning Outcomes
- Understanding webhooks
- HTTP POST requests
- JSON communication
- Client-server architecture

## Author
Raviraj Chavan

## Note
This is an educational payment simulation, not a real payment processing system.
