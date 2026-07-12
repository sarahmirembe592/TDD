BankAccount System

Over view
This project is a simple system developed using TDD with python's unittest framework.

Features
Create a BankAccount 

Account starts with an opening balance.
Opening balance cannot be negative.
Allow valid deposits.
Reject zero or negative deposits.
Allow valid withdrawals.
Reject withdrawals greater than the available balance.
Reject zero or negative withdrawals.
Failed transactions must not change the account balance.
Required Tests
Account starts with correct opening balance.
Zero opening balance is allowed.
Negative opening balance raises ValueError.
Valid deposit increases balance.
Zero deposit raises ValueError.
Negative deposit raises ValueError.
Failed deposit does not change balance.
Valid withdrawal reduces balance.
Withdrawal of full balance succeeds.
Withdrawal above balance raises ValueError.
Failed withdrawal does not change balance.
Zero withdrawal raises ValueError.
Negative withdrawal raises ValueError.

Technologies used
Python 3
pytest
unittest

Running the tests

Run the following command in your terminal
pytest -v

Tests 

Valid and invalid account creation
Valid and invalid deposits
Valid and invalid withdraw
Full balance withdraw
Insufficient balance handling


