from flask import Flask, render_template, request, redirect, url_for, abort
from collections import deque
from datetime import datetime

app = Flask(__name__)

# Module 1: Priority Queue (FIFO) and History Stack (LIFO)
bill_queue = deque() 
undo_stack = []      

@app.route('/')
def login_page():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    # Step 2: Basic Authentication [6]
    user = request.form.get("username")
    pw = request.form.get("password")
    if user == "admin" and pw == "1234":
        return redirect(url_for('dashboard'))
    return abort(401) 

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/add_bill', methods=['GET', 'POST'])
def add_bill():
    if request.method == 'POST':
        # Simple data structure: name, amount, date [6]
        bill = {
            'name': request.form.get("card_name"),
            'amount': request.form.get("amount"),
            'date': request.form.get("due_date")
        }
        bill_queue.append(bill)
        return redirect(url_for('dashboard'))
    return render_template('add_bill.html')

@app.route('/view_bills')
def view_bills():
    return render_template('view_bills.html', bills=bill_queue)

@app.route('/pay_bill')
def pay_bill():
    if bill_queue:
        paid = bill_queue.popleft() # Dequeue (FIFO) [4], [5]
        undo_stack.append(paid)     # Push to Stack (LIFO) [3], [7]
        return "Success! <a href='/dashboard'>Back</a>"
    return "No bills to pay."

@app.route('/undo')
def undo():
    if undo_stack:
        restored = undo_stack.pop() # Pop from Stack [3], [7]
        bill_queue.appendleft(restored) # Restore to front [8]
        return redirect(url_for('view_bills'))
    return "Nothing to undo."

if __name__ == '__main__':
    app.run(debug=True)
    