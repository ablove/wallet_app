import unittest
import os
import json
from wallet_logic import WalletManager


class TestWalletManager(unittest.TestCase):
    """Test cases for WalletManager."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.test_file = "test_wallet_data.json"
        self.wallet = WalletManager(self.test_file)
    
    def tearDown(self):
        """Clean up after tests."""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
    
    # User Registration Tests
    def test_register_user_success(self):
        """Test successful user registration."""
        success, message, user = self.wallet.register_user("John Doe", "1234567890", "password123", 1000)
        self.assertTrue(success)
        self.assertEqual(user['name'], "John Doe")
        self.assertEqual(user['phone'], "1234567890")
        self.assertEqual(user['balance'], 1000)
    
    def test_register_user_invalid_name(self):
        """Test registration with invalid name."""
        success, message, user = self.wallet.register_user("J", "1234567890", "password123")
        self.assertFalse(success)
        self.assertIn("Name", message)
    
    def test_register_user_invalid_phone(self):
        """Test registration with invalid phone."""
        success, message, user = self.wallet.register_user("John Doe", "123", "password123")
        self.assertFalse(success)
        self.assertIn("phone", message.lower())
    
    def test_register_user_weak_password(self):
        """Test registration with weak password."""
        success, message, user = self.wallet.register_user("John Doe", "1234567890", "123")
        self.assertFalse(success)
        self.assertIn("Password", message)
    
    def test_register_user_duplicate_phone(self):
        """Test registration with duplicate phone."""
        self.wallet.register_user("John Doe", "1234567890", "password123")
        success, message, user = self.wallet.register_user("Jane Doe", "1234567890", "password456")
        self.assertFalse(success)
        self.assertIn("already", message.lower())
    
    def test_register_user_negative_balance(self):
        """Test registration with negative balance."""
        success, message, user = self.wallet.register_user("John Doe", "1234567890", "password123", -100)
        self.assertFalse(success)
    
    # Login Tests
    def test_login_success(self):
        """Test successful login."""
        self.wallet.register_user("John Doe", "1234567890", "password123")
        success, message, user = self.wallet.login("1234567890", "password123")
        self.assertTrue(success)
        self.assertEqual(user['name'], "John Doe")
    
    def test_login_user_not_found(self):
        """Test login with non-existent user."""
        success, message, user = self.wallet.login("9999999999", "password123")
        self.assertFalse(success)
        self.assertIn("not found", message.lower())
    
    def test_login_wrong_password(self):
        """Test login with wrong password."""
        self.wallet.register_user("John Doe", "1234567890", "password123")
        success, message, user = self.wallet.login("1234567890", "wrongpassword")
        self.assertFalse(success)
        self.assertIn("Incorrect", message)
    
    # Money Transfer Tests
    def test_send_money_success(self):
        """Test successful money transfer."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        self.wallet.register_user("Jane Doe", "2222222222", "pass2", 500)
        
        success, message = self.wallet.send_money("1111111111", "2222222222", 100)
        self.assertTrue(success)
        
        john = self.wallet.get_user_info("1111111111")
        jane = self.wallet.get_user_info("2222222222")
        
        self.assertEqual(john['balance'], 900)
        self.assertEqual(jane['balance'], 600)
    
    def test_send_money_insufficient_balance(self):
        """Test transfer with insufficient balance."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 100)
        self.wallet.register_user("Jane Doe", "2222222222", "pass2", 500)
        
        success, message = self.wallet.send_money("1111111111", "2222222222", 200)
        self.assertFalse(success)
        self.assertIn("Insufficient", message)
    
    def test_send_money_invalid_amount(self):
        """Test transfer with invalid amount."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        self.wallet.register_user("Jane Doe", "2222222222", "pass2", 500)
        
        success, message = self.wallet.send_money("1111111111", "2222222222", -50)
        self.assertFalse(success)
        
        success, message = self.wallet.send_money("1111111111", "2222222222", 0)
        self.assertFalse(success)
    
    def test_send_money_to_self(self):
        """Test transfer to self."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        
        success, message = self.wallet.send_money("1111111111", "1111111111", 100)
        self.assertFalse(success)
        self.assertIn("Cannot send", message)
    
    def test_send_money_receiver_not_found(self):
        """Test transfer to non-existent receiver."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        
        success, message = self.wallet.send_money("1111111111", "9999999999", 100)
        self.assertFalse(success)
        self.assertIn("not found", message.lower())
    
    def test_send_money_creates_transaction(self):
        """Test that transactions are recorded."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        self.wallet.register_user("Jane Doe", "2222222222", "pass2", 500)
        
        self.wallet.send_money("1111111111", "2222222222", 100)
        
        txns = self.wallet.get_user_transactions("1111111111")
        self.assertEqual(len(txns), 1)
        self.assertEqual(txns[0]['amount'], 100)
        self.assertEqual(txns[0]['status'], 'completed')
    
    # Transaction History Tests
    def test_get_user_transactions(self):
        """Test retrieving user transactions."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        self.wallet.register_user("Jane Doe", "2222222222", "pass2", 500)
        self.wallet.register_user("Bob Smith", "3333333333", "pass3", 300)
        
        self.wallet.send_money("1111111111", "2222222222", 100)
        self.wallet.send_money("2222222222", "1111111111", 50)
        self.wallet.send_money("3333333333", "2222222222", 75)
        
        john_txns = self.wallet.get_user_transactions("1111111111")
        jane_txns = self.wallet.get_user_transactions("2222222222")
        
        # John sent 1 and received 1
        self.assertEqual(len(john_txns), 2)
        
        # Jane sent 1 and received 2
        self.assertEqual(len(jane_txns), 3)
    
    def test_get_empty_transaction_history(self):
        """Test retrieving transactions for user with no transactions."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        
        txns = self.wallet.get_user_transactions("1111111111")
        self.assertEqual(len(txns), 0)
    
    # Balance Tests
    def test_get_balance(self):
        """Test retrieving user balance."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1500)
        
        balance = self.wallet.get_balance("1111111111")
        self.assertEqual(balance, 1500)
    
    def test_get_balance_nonexistent_user(self):
        """Test retrieving balance for non-existent user."""
        balance = self.wallet.get_balance("9999999999")
        self.assertIsNone(balance)
    
    # Statistics Tests
    def test_get_statistics(self):
        """Test getting user statistics."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        self.wallet.register_user("Jane Doe", "2222222222", "pass2", 500)
        
        self.wallet.send_money("1111111111", "2222222222", 100)
        self.wallet.send_money("1111111111", "2222222222", 50)
        self.wallet.send_money("2222222222", "1111111111", 75)
        
        stats = self.wallet.get_statistics("1111111111")
        
        self.assertEqual(stats['balance'], 925)
        self.assertEqual(stats['transactions_count'], 3)
        self.assertEqual(stats['sent_count'], 2)
        self.assertEqual(stats['received_count'], 1)
        self.assertEqual(stats['total_sent'], 150)
        self.assertEqual(stats['total_received'], 75)
    
    # Data Persistence Tests
    def test_save_and_load_data(self):
        """Test saving and loading data."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        self.wallet.register_user("Jane Doe", "2222222222", "pass2", 500)
        self.wallet.send_money("1111111111", "2222222222", 100)
        
        # Create new wallet and load data
        wallet2 = WalletManager(self.test_file)
        
        john = wallet2.get_user_info("1111111111")
        jane = wallet2.get_user_info("2222222222")
        txns = wallet2.get_user_transactions("1111111111")
        
        self.assertEqual(john['balance'], 900)
        self.assertEqual(jane['balance'], 600)
        self.assertEqual(len(txns), 1)
    
    def test_data_file_created(self):
        """Test that data file is created."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 1000)
        
        self.assertTrue(os.path.exists(self.test_file))
        
        with open(self.test_file, 'r') as f:
            data = json.load(f)
            self.assertIn('users', data)
            self.assertIn('transactions', data)
    
    # Edge Cases
    def test_multiple_transfers(self):
        """Test multiple transfers."""
        users = [
            ("Alice", "1111111111", "pass1", 1000),
            ("Bob", "2222222222", "pass2", 1000),
            ("Carol", "3333333333", "pass3", 1000),
        ]
        
        for name, phone, password, balance in users:
            self.wallet.register_user(name, phone, password, balance)
        
        # Alice sends to Bob
        self.wallet.send_money("1111111111", "2222222222", 100)
        # Bob sends to Carol
        self.wallet.send_money("2222222222", "3333333333", 50)
        # Carol sends to Alice
        self.wallet.send_money("3333333333", "1111111111", 75)
        
        alice = self.wallet.get_user_info("1111111111")
        bob = self.wallet.get_user_info("2222222222")
        carol = self.wallet.get_user_info("3333333333")
        
        self.assertEqual(alice['balance'], 975)  # -100 + 75
        self.assertEqual(bob['balance'], 950)    # +100 - 50
        self.assertEqual(carol['balance'], 975)  # +50 - 75
    
    def test_large_transaction_amount(self):
        """Test large transaction amounts."""
        self.wallet.register_user("John Doe", "1111111111", "pass1", 999999)
        self.wallet.register_user("Jane Doe", "2222222222", "pass2", 0)
        
        success, message = self.wallet.send_money("1111111111", "2222222222", 999999)
        self.assertTrue(success)
        
        john = self.wallet.get_user_info("1111111111")
        jane = self.wallet.get_user_info("2222222222")
        
        self.assertEqual(john['balance'], 0)
        self.assertEqual(jane['balance'], 999999)
    
    def test_user_id_generation(self):
        """Test user ID generation."""
        user1 = self.wallet.register_user("User 1", "1111111111", "pass1")
        user2 = self.wallet.register_user("User 2", "2222222222", "pass2")
        user3 = self.wallet.register_user("User 3", "3333333333", "pass3")
        
        self.assertEqual(user1[2]['user_id'], "USR0001")
        self.assertEqual(user2[2]['user_id'], "USR0002")
        self.assertEqual(user3[2]['user_id'], "USR0003")


if __name__ == '__main__':
    unittest.main()