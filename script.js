
const paymentForm = document.getElementById("paymentForm");
const result = document.getElementById("result");
const sendButton = document.getElementById("sendButton");

// Get the webhook activity section
const webhookData = document.getElementById("webhookData");

paymentForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    // Get student information
    const name = document.getElementById("student").value.trim();
    const course = document.getElementById("course").value.trim();
    const amount = Number(document.getElementById("amount").value);

    // Create payment information
    const payment = {
        student: name,
        course: course,
        amount: amount,
        event: "payment_success",
        status: "SUCCESS"
    };

    sendButton.disabled = true;
    sendButton.textContent = "Sending...";

    result.textContent = "Sending notification...";
    result.className = "";

    try {

        // Send POST request to Python server
        const response = await fetch("/webhook", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payment)
        });

        // Read server response
        const message = await response.text();

        if (!response.ok) {
            throw new Error(message);
        }

        // Display success message
        result.textContent = "Success! " + message;
        result.className = "success";

        // Display received payment on website
        const record = document.createElement("div");
        record.className = "payment-record";

        record.innerHTML = `
            <h3>Payment Received!</h3>
            <p>Student: ${payment.student}</p>
            <p>Course: ${payment.course}</p>
            <p>Amount: ₹${payment.amount}</p>
            <p>Event: ${payment.event}</p>
            <p>Status: ${payment.status}</p>
        `;

        // Add newest payment at the top
        webhookData.prepend(record);

        // Reset form
        paymentForm.reset();

    }

    catch(error) {

        result.textContent = "Error: " + error.message;
        result.className = "error";

    }

    finally {

        sendButton.disabled = false;
        sendButton.textContent = "Send Notification";

    }

});
