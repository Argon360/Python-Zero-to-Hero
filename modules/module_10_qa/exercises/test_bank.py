# Exercise 1: Testing a Bank Account
import pytest

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

# TODO: Write tests for this class
# 1. Test initial balance
# 2. Test successful deposit
# 3. Test successful withdraw
# 4. Test that overdrawing raises ValueError (use pytest.raises)

def test_initial_balance():
    pass
