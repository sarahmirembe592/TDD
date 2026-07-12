import unittest
from bank_account import BankAccount

class BankingTest(unittest.TestCase):
      def test_account_starts_with_correct_opening_balance(self):
        account = BankAccount(500)
        self.assertEqual(account.balance, 500)

      def test_opening_must_not_be_negative(self):
        with self.assertRaises(ValueError):
            BankAccount(-100)

    # Deposit
      def test_deposit_valid_increases_balance(self):
          account = BankAccount(500)
          account.deposit(200)
          self.assertEqual(account.balance, 700) 

      def test_deposit_invalid(self):
          account = BankAccount(500)
          with self.assertRaises(ValueError):
             account.deposit(-100)
       
      def test_deposit_equal_or_less_than_zero(self):
          account = BankAccount(500)
          with self.assertRaises(ValueError):
              account.deposit(0)
      
    # Withdraw
      
      def test_withdraw_valid_decreases_balance(self):
          account = BankAccount(500)
          account.withdraw(300)
          self.assertEqual(account.balance, 200)

      
      def test_withdraw_negative_amount(self):
          account = BankAccount(500)
          with self.assertRaises(ValueError):
              account.withdraw(-100)


      def test_withdraw_zero(self):
          account = BankAccount(500)
          with self.assertRaises(ValueError):
              account.withdraw(0)

      
      def test_withdraw_more_than_balance(self):
          account = BankAccount(500)
          with self.assertRaises(ValueError):
              account.withdraw(800)

      
      def test_withdraw_full_balance(self):
          account = BankAccount(500)
          account.withdraw(500)
          self.assertEqual(account.balance, 0)
          
      

      