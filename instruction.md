Modify the existing Python program at /app/reconcile.py.

Your program must:

1. Read a CSV file containing the columns tx_id, timestamp, amount, and status.
2. Count a transaction as valid only when its status is "valid" and its amount is a valid finite number.
3. Count every other transaction as failed, including invalid or missing amounts.
4. Calculate total_valid_amount using accurate Decimal arithmetic.
5. Generate a JSON summary containing:
   - total_valid_amount
   - valid_count
   - failed_count
6. Print the JSON summary and write it to an output file.
7. Keep the implementation under 90 lines.
8. Use clear comments and simple Python code.

Run the program using:

python /app/reconcile.py transactions.csv summary.json

If no input file is supplied, use transactions.csv.
If no output file is supplied, use summary.json.
