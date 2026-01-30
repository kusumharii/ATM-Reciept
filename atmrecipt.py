import webbrowser
from datetime import datetime
import smtplib
from email.message import EmailMessage

def send_email(withdraw_amount, balance):
    sender_email = "shravantihari1@gmail.com"
    receiver_email = "shravantihari1@gmail.com"
    app_password = "rmmrvdsjpnhdbwye" 
    msg = EmailMessage()
    msg["Subject"] = "ATM Withdrawal Alert"
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg.set_content(
        f"Dear Customer,\n\n"
        f"₹{withdraw_amount} has been withdrawn successfully from your account.\n"
        f"Available Balance: ₹{balance}.\n\n"
        f"Thank you for banking with ABC Bank."
    )
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, app_password)
        server.send_message(msg)

VALID_ACCOUNT = "123456"
VALID_PIN = "1234"
BALANCE = 5000
login_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>ATM Login</title>

<style>
* {{
    box-sizing: border-box;
}}

body {{
    font-family: "Segoe UI", Arial, Helvetica, sans-serif;
    background-color: #f2f2f2;
}}

.box {{
    width: 300px;
    margin: 80px auto;
    background: white;
    padding: 20px;
    border-radius: 10px;
    box-shadow: 0 0 10px gray;
}}

h2 {{
    font-size: 20px;      
    margin-bottom: 15px;
    text-align: left;      
    font-weight: 600;
}}

input, button {{
    width: 100%;
    padding: 10px;
    margin: 10px 0;
    font-size: 14px;
}}

button {{
    background: #007BFF;
    color: white;
    border: none;
    cursor: pointer;
}}
</style>
<script>
function validateLogin() {{
    let account = document.getElementById("account").value;
    let pin = document.getElementById("pin").value;
    let email = document.getElementById("email").value;

    if (account.length !== 6 || isNaN(account)) {{
        alert("Account Number must be exactly 6 digits");
        return false;
    }}

    if (pin.length !== 4 || isNaN(pin)) {{
        alert("PIN must be exactly 4 digits");
        return false;
    }}

    if (!email.includes("@")) {{
        alert("Please enter a valid email address");
        return false;
    }}

    return true;
}}
</script>
</head>
<body>
<div class="box">
<h2>ATM Login</h2>
<form action="withdraw.html" onsubmit="return validateLogin()">
    <input type="text" id="account" placeholder="6-digit Account" required>
    <input type="password" id="pin" placeholder="4-digit PIN" required>
    <input type="email" id="email" placeholder="Registered Email" required>
    <button type="submit">Login</button>
</form>
</div>
</body>
</html>
"""
with open("login.html", "w", encoding="utf-8") as f:
    f.write(login_html)
withdraw_html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Withdraw</title>
<style>
* {
    box-sizing: border-box;
}

body {
    font-family: Arial;
    background-color: #f2f2f2;
}

.box {
    width: 300px;
    margin: 80px auto;
    background: white;
    padding: 20px;
    border-radius: 10px;
    box-shadow: 0 0 10px gray;
}

input, button {
    width: 100%;
    padding: 10px;
    margin: 10px 0;
    font-size: 14px;
}

button {
    background: green;
    color: white;
    border: none;
    cursor: pointer;
}
</style>
</head>
<body>
<div class="box">
<h2 style="text-align:center;">Withdraw Amount</h2>
<form action="receipt.html">
    <input type="number" placeholder="Enter Amount" required>
    <button type="submit">Withdraw</button>
</form>
</div>
</body>
</html>
"""
with open("withdraw.html", "w", encoding="utf-8") as f:
    f.write(withdraw_html)
date_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")
withdraw_amount = 1000
balance_after = BALANCE - withdraw_amount
send_email(withdraw_amount, balance_after)
receipt_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>ATM Receipt</title>
<style>
body {{
    background-color: #f2f2f2;
    font-family: Arial, sans-serif;
}}
.receipt {{
    width: 420px;
    margin: 60px auto;
    background: #ffffff;
    padding: 25px;
    border-radius: 12px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}}
h2 {{ text-align: center; }}
h3 {{ text-align: center; font-weight: normal; }}
hr {{ border: none; border-top: 1px solid #ccc; }}
.row {{ margin: 8px 0; font-size: 16px; }}
.label {{ font-weight: bold; }}
.center {{
    text-align: center;
    font-weight: bold;
    margin-top: 15px;
}}
</style>
<script>
window.onload = function() {{
    alert("₹{withdraw_amount} withdrawn successfully.\\nEmail sent to your registered email.");
}};
</script>
</head>
<body>
<div class="receipt">
    <h2>ABC Bank</h2>
    <h3>Main Branch</h3>
    <hr>
    <div class="row"><span class="label">Date & Time:</span> {date_time}</div>
    <div class="row"><span class="label">Account No:</span> XXXXXXX256</div>
    <div class="row"><span class="label">Name:</span> Customer</div>
    <hr>
    <div class="row"><span class="label">Transaction:</span> Withdrawal</div>
    <div class="row"><span class="label">Withdrawal Amount:</span> ₹{withdraw_amount}</div>
    <div class="row"><span class="label">Available Balance:</span> ₹{balance_after}</div>
    <hr>
    <div class="center">Thank you for banking with us</div>
</div>
</body>
</html>
"""
with open("receipt.html", "w", encoding="utf-8") as f:
    f.write(receipt_html)

webbrowser.open("login.html")
