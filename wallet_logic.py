import json
import os
from datetime import datetime
from typing import List, Dict, Tuple, Optional
import hashlib


class WalletManager:
    """Manages user wallets, transactions, and money transfers."""
    
    def __init__(self, data_file: str = "wallet_data.json"):
        """Initialize wallet manager with data persistence."""
        self.data_file = data_file
        self.users: List[Dict] = []
        self.transactions: List[Dict] = []
        self.load_data()
    
    def generate_user_id(self) -> str:
        """Generate unique user ID."""
        return f"USR{len(self.users) + 1:04d}"
    
    def generate_transaction_id(self) -> str:
        """Generate unique transaction ID."""
        return f"TXN{len(self.transactions) + 1:06d}"
    
    def hash_password(self, password: str) -> str:
        """Hash password using SHA256."""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, name: str, phone: str, password: str, initial_balance: float = 1000.0) -> Tuple[bool, str, Optional[Dict]]:
        """
        Register a new user.
        
        Args:
            name: User's full name
            phone: User's phone number (unique identifier)
            password: User's password
            initial_balance: Starting balance (default $1000)
        
        Returns:
            Tuple of (success, message, user_dict)
        """
        # Validate inputs
        if not name or len(name.strip()) < 2:
            return False, "Name must be at least 2 characters", None
        
        if not phone or len(phone) < 10:
            return False, "Invalid phone number", None
        
        if len(password) < 4:
            return False, "Password must be at least 4 characters", None
        
        if initial_balance < 0:
            return False, "Balance cannot be negative", None
        
        # Check if phone already exists
        if any(user['phone'] == phone for user in self.users):
            return False, "Phone number already registered", None
        
        # Create new user
        user = {
            'user_id': self.generate_user_id(),
            'name': name.strip(),
            'phone': phone,
            'password_hash': self.hash_password(password),
            'balance': float(initial_balance),
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.users.append(user)
        self.save_data()
        return True, f"User {name} registered successfully!", user
    
    def login(self, phone: str, password: str) -> Tuple[bool, str, Optional[Dict]]:
        """
        Authenticate user login.
        
        Args:
            phone: User's phone number
            password: User's password
        
        Returns:
            Tuple of (success, message, user_dict)
        """
        user = next((u for u in self.users if u['phone'] == phone), None)
        
        if not user:
            return False, "Phone number not found", None
        
        if user['password_hash'] != self.hash_password(password):
            return False, "Incorrect password", None
        
        return True, "Login successful!", user
    
    def send_money(self, sender_phone: str, receiver_phone: str, amount: float) -> Tuple[bool, str]:
        """
        Transfer money from sender to receiver.
        
        Args:
            sender_phone: Sender's phone number
            receiver_phone: Receiver's phone number
            amount: Amount to transfer
        
        Returns:
            Tuple of (success, message)
        """
        # Validate amount
        if amount <= 0:
            return False, "Amount must be greater than 0"
        
        # Find users
        sender = next((u for u in self.users if u['phone'] == sender_phone), None)
        receiver = next((u for u in self.users if u['phone'] == receiver_phone), None)
        
        if not sender:
            return False, "Sender not found"
        
        if not receiver:
            return False, "Receiver phone number not found"
        
        if sender_phone == receiver_phone:
            return False, "Cannot send money to yourself"
        
        if sender['balance'] < amount:
            return False, f"Insufficient balance. Your balance: ${sender['balance']:.2f}"
        
        # Process transaction
        sender['balance'] -= amount
        receiver['balance'] += amount
        
        transaction = {
            'transaction_id': self.generate_transaction_id(),
            'sender_phone': sender_phone,
            'sender_name': sender['name'],
            'receiver_phone': receiver_phone,
            'receiver_name': receiver['name'],
            'amount': float(amount),
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'status': 'completed'
        }
        
        self.transactions.append(transaction)
        self.save_data()
        return True, f"Sent ${amount:.2f} to {receiver['name']} successfully!"
    
    def get_user_transactions(self, phone: str) -> List[Dict]:
        """Get all transactions (sent and received) for a user."""
        user_txns = []
        for txn in self.transactions:
            if txn['sender_phone'] == phone or txn['receiver_phone'] == phone:
                user_txns.append(txn)
        return sorted(user_txns, key=lambda x: x['timestamp'], reverse=True)
    
    def get_balance(self, phone: str) -> Optional[float]:
        """Get user's current balance."""
        user = next((u for u in self.users if u['phone'] == phone), None)
        return user['balance'] if user else None
    
    def get_user_info(self, phone: str) -> Optional[Dict]:
        """Get user information."""
        return next((u for u in self.users if u['phone'] == phone), None)
    
    def get_all_users(self) -> List[Dict]:
        """Get list of all users (excluding passwords)."""
        return [{k: v for k, v in user.items() if k != 'password_hash'} for user in self.users]
    
    def get_statistics(self, phone: str) -> Dict:
        """Get transaction statistics for a user."""
        user = self.get_user_info(phone)
        if not user:
            return {}
        
        txns = self.get_user_transactions(phone)
        
        sent_count = sum(1 for t in txns if t['sender_phone'] == phone)
        received_count = sum(1 for t in txns if t['receiver_phone'] == phone)
        sent_amount = sum(t['amount'] for t in txns if t['sender_phone'] == phone)
        received_amount = sum(t['amount'] for t in txns if t['receiver_phone'] == phone)
        
        return {
            'balance': user['balance'],
            'transactions_count': len(txns),
            'sent_count': sent_count,
            'received_count': received_count,
            'total_sent': sent_amount,
            'total_received': received_amount,
            'created_at': user['created_at']
        }
    
    def save_data(self) -> None:
        """Save all data to JSON file."""
        data = {
            'users': self.users,
            'transactions': self.transactions
        }
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_data(self) -> None:
        """Load data from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.users = data.get('users', [])
                    self.transactions = data.get('transactions', [])
            except json.JSONDecodeError:
                self.users = []
                self.transactions = []
        else:
            self.users = []
            self.transactions = []