import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from wallet_logic import WalletManager
from typing import Optional, Dict
import os


class WalletApp:
    """Modern Money Transfer & Wallet Application with beautiful UI."""
    
    # Color scheme - Professional Fintech Design
    PRIMARY_COLOR = "#0066FF"      # Bright blue
    SECONDARY_COLOR = "#00D4AA"    # Teal accent
    DARK_BG = "#0F1419"            # Dark background
    CARD_BG = "#1A1F2E"            # Card background
    TEXT_PRIMARY = "#FFFFFF"       # White text
    TEXT_SECONDARY = "#A0A9B8"     # Gray text
    SUCCESS_COLOR = "#00D4AA"      # Success green
    ERROR_COLOR = "#FF4444"        # Error red
    BORDER_COLOR = "#2A3142"       # Border color
    
    def __init__(self, root: tk.Tk):
        """Initialize the application."""
        self.root = root
        self.root.title("Money Transfer & Wallet App")
        self.root.geometry("900x700")
        self.root.configure(bg=self.DARK_BG)
        
        # Configure style
        self.setup_styles()
        
        # Initialize wallet manager
        self.wallet = WalletManager()
        self.current_user: Optional[Dict] = None
        
        # Create main frame
        self.create_login_screen()
    
    def setup_styles(self) -> None:
        """Setup custom tkinter styles."""
        style = ttk.Style()
        
        # Configure theme
        style.theme_use('clam')
        
        # Configure colors for various elements
        style.configure('TButton', font=('Segoe UI', 10), relief='flat', padding=10)
        style.configure('TLabel', background=self.DARK_BG, foreground=self.TEXT_PRIMARY)
        style.configure('TFrame', background=self.DARK_BG)
        style.configure('Title.TLabel', font=('Segoe UI', 24, 'bold'), 
                       background=self.DARK_BG, foreground=self.TEXT_PRIMARY)
        style.configure('Subtitle.TLabel', font=('Segoe UI', 12), 
                       background=self.DARK_BG, foreground=self.TEXT_SECONDARY)
        style.configure('Stats.TLabel', font=('Segoe UI', 11, 'bold'),
                       background=self.CARD_BG, foreground=self.TEXT_PRIMARY)
    
    def create_login_screen(self) -> None:
        """Create beautiful login/register screen."""
        # Clear root
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.DARK_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.DARK_BG)
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        title = tk.Label(header_frame, text="💳 Wallet", font=('Segoe UI', 32, 'bold'),
                        bg=self.DARK_BG, fg=self.PRIMARY_COLOR)
        title.pack(side=tk.LEFT)
        
        subtitle = tk.Label(header_frame, text="Money Transfer App", 
                           font=('Segoe UI', 12), bg=self.DARK_BG, fg=self.TEXT_SECONDARY)
        subtitle.pack(side=tk.LEFT, padx=(10, 0), pady=(10, 0))
        
        # Notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Login tab
        login_frame = tk.Frame(notebook, bg=self.DARK_BG)
        notebook.add(login_frame, text="Login")
        self.create_login_tab(login_frame)
        
        # Register tab
        register_frame = tk.Frame(notebook, bg=self.DARK_BG)
        notebook.add(register_frame, text="Register")
        self.create_register_tab(register_frame)
    
    def create_login_tab(self, parent: tk.Frame) -> None:
        """Create login tab."""
        frame = tk.Frame(parent, bg=self.CARD_BG, relief='flat', highlightthickness=1,
                        highlightbackground=self.BORDER_COLOR)
        frame.pack(padx=30, pady=30, fill=tk.BOTH, expand=True)
        
        # Add padding
        padding = tk.Frame(frame, bg=self.CARD_BG)
        padding.pack(padx=30, pady=30, fill=tk.BOTH, expand=True)
        
        # Phone
        tk.Label(padding, text="Phone Number", font=('Segoe UI', 10, 'bold'),
                bg=self.CARD_BG, fg=self.TEXT_PRIMARY).pack(anchor='w', pady=(0, 5))
        phone_entry = tk.Entry(padding, font=('Segoe UI', 11), width=40,
                              bg='#2A3142', fg=self.TEXT_PRIMARY, relief='flat',
                              insertbackground=self.PRIMARY_COLOR, bd=1)
        phone_entry.pack(fill=tk.X, pady=(0, 20))
        
        # Password
        tk.Label(padding, text="Password", font=('Segoe UI', 10, 'bold'),
                bg=self.CARD_BG, fg=self.TEXT_PRIMARY).pack(anchor='w', pady=(0, 5))
        password_entry = tk.Entry(padding, font=('Segoe UI', 11), width=40,
                                 bg='#2A3142', fg=self.TEXT_PRIMARY, relief='flat',
                                 show='•', insertbackground=self.PRIMARY_COLOR, bd=1)
        password_entry.pack(fill=tk.X, pady=(0, 30))
        
        # Demo users info
        info_text = "Demo: Phone: 1234567890, Pass: 1234\n      Phone: 9876543210, Pass: pass"
        tk.Label(padding, text=info_text, font=('Segoe UI', 9),
                bg=self.CARD_BG, fg=self.TEXT_SECONDARY, justify=tk.LEFT).pack(anchor='w', pady=(0, 20))
        
        # Login button
        login_btn = tk.Button(padding, text="LOGIN", font=('Segoe UI', 12, 'bold'),
                             bg=self.PRIMARY_COLOR, fg='white', relief='flat',
                             cursor='hand2', padx=20, pady=10,
                             command=lambda: self.login_user(phone_entry.get(), password_entry.get()))
        login_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Demo button
        demo_btn = tk.Button(padding, text="Load Demo Data", font=('Segoe UI', 11),
                            bg=self.SECONDARY_COLOR, fg='#000000', relief='flat',
                            cursor='hand2', padx=20, pady=8,
                            command=self.load_demo_data)
        demo_btn.pack(fill=tk.X)
    
    def create_register_tab(self, parent: tk.Frame) -> None:
        """Create registration tab."""
        frame = tk.Frame(parent, bg=self.CARD_BG, relief='flat', highlightthickness=1,
                        highlightbackground=self.BORDER_COLOR)
        frame.pack(padx=30, pady=30, fill=tk.BOTH, expand=True)
        
        padding = tk.Frame(frame, bg=self.CARD_BG)
        padding.pack(padx=30, pady=30, fill=tk.BOTH, expand=True)
        
        # Name
        tk.Label(padding, text="Full Name", font=('Segoe UI', 10, 'bold'),
                bg=self.CARD_BG, fg=self.TEXT_PRIMARY).pack(anchor='w', pady=(0, 5))
        name_entry = tk.Entry(padding, font=('Segoe UI', 11), width=40,
                             bg='#2A3142', fg=self.TEXT_PRIMARY, relief='flat',
                             insertbackground=self.PRIMARY_COLOR, bd=1)
        name_entry.pack(fill=tk.X, pady=(0, 15))
        
        # Phone
        tk.Label(padding, text="Phone Number", font=('Segoe UI', 10, 'bold'),
                bg=self.CARD_BG, fg=self.TEXT_PRIMARY).pack(anchor='w', pady=(0, 5))
        phone_entry = tk.Entry(padding, font=('Segoe UI', 11), width=40,
                              bg='#2A3142', fg=self.TEXT_PRIMARY, relief='flat',
                              insertbackground=self.PRIMARY_COLOR, bd=1)
        phone_entry.pack(fill=tk.X, pady=(0, 15))
        
        # Password
        tk.Label(padding, text="Password", font=('Segoe UI', 10, 'bold'),
                bg=self.CARD_BG, fg=self.TEXT_PRIMARY).pack(anchor='w', pady=(0, 5))
        password_entry = tk.Entry(padding, font=('Segoe UI', 11), width=40,
                                 bg='#2A3142', fg=self.TEXT_PRIMARY, relief='flat',
                                 show='•', insertbackground=self.PRIMARY_COLOR, bd=1)
        password_entry.pack(fill=tk.X, pady=(0, 15))
        
        # Initial Balance
        tk.Label(padding, text="Initial Balance ($)", font=('Segoe UI', 10, 'bold'),
                bg=self.CARD_BG, fg=self.TEXT_PRIMARY).pack(anchor='w', pady=(0, 5))
        balance_entry = tk.Entry(padding, font=('Segoe UI', 11), width=40,
                                bg='#2A3142', fg=self.TEXT_PRIMARY, relief='flat',
                                insertbackground=self.PRIMARY_COLOR, bd=1)
        balance_entry.insert(0, "1000")
        balance_entry.pack(fill=tk.X, pady=(0, 25))
        
        # Register button
        register_btn = tk.Button(padding, text="CREATE ACCOUNT", font=('Segoe UI', 12, 'bold'),
                                bg=self.SUCCESS_COLOR, fg='#000000', relief='flat',
                                cursor='hand2', padx=20, pady=10,
                                command=lambda: self.register_user(
                                    name_entry.get(), phone_entry.get(),
                                    password_entry.get(), balance_entry.get()))
        register_btn.pack(fill=tk.X)
    
    def load_demo_data(self) -> None:
        """Load demo users for testing."""
        demo_users = [
            ("Alice Johnson", "1234567890", "1234", 2500),
            ("Bob Smith", "9876543210", "pass", 3200),
            ("Carol White", "5555555555", "test", 1800),
        ]
        
        for name, phone, password, balance in demo_users:
            self.wallet.register_user(name, phone, password, balance)
        
        messagebox.showinfo("Success", "Demo users loaded!\n\nTry logging in with:\nPhone: 1234567890, Password: 1234")
    
    def login_user(self, phone: str, password: str) -> None:
        """Handle user login."""
        if not phone or not password:
            messagebox.showerror("Error", "Please enter phone and password")
            return
        
        success, message, user = self.wallet.login(phone, password)
        if success:
            self.current_user = user
            self.create_dashboard()
        else:
            messagebox.showerror("Login Failed", message)
    
    def register_user(self, name: str, phone: str, password: str, balance: str) -> None:
        """Handle user registration."""
        try:
            balance_float = float(balance)
        except ValueError:
            messagebox.showerror("Error", "Invalid balance amount")
            return
        
        success, message, user = self.wallet.register_user(name, phone, password, balance_float)
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Registration Failed", message)
    
    def create_dashboard(self) -> None:
        """Create main dashboard after login."""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        main_frame = tk.Frame(self.root, bg=self.DARK_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header with user info
        header_frame = tk.Frame(main_frame, bg=self.DARK_BG)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title = tk.Label(header_frame, text=f"Welcome, {self.current_user['name']}!", 
                        font=('Segoe UI', 24, 'bold'), bg=self.DARK_BG, fg=self.PRIMARY_COLOR)
        title.pack(side=tk.LEFT)
        
        logout_btn = tk.Button(header_frame, text="Logout", font=('Segoe UI', 10),
                              bg=self.ERROR_COLOR, fg='white', relief='flat',
                              cursor='hand2', padx=15, pady=5,
                              command=self.logout)
        logout_btn.pack(side=tk.RIGHT)
        
        # Balance card
        balance_frame = tk.Frame(main_frame, bg=self.CARD_BG, relief='flat',
                                highlightthickness=1, highlightbackground=self.BORDER_COLOR)
        balance_frame.pack(fill=tk.X, pady=(0, 20))
        
        balance_inner = tk.Frame(balance_frame, bg=self.CARD_BG)
        balance_inner.pack(padx=20, pady=20, fill=tk.X)
        
        tk.Label(balance_inner, text="AVAILABLE BALANCE", font=('Segoe UI', 10),
                bg=self.CARD_BG, fg=self.TEXT_SECONDARY).pack(anchor='w')
        
        balance_text = tk.Label(balance_inner, text=f"${self.current_user['balance']:.2f}", 
                               font=('Segoe UI', 32, 'bold'), bg=self.CARD_BG, 
                               fg=self.SECONDARY_COLOR)
        balance_text.pack(anchor='w', pady=(5, 0))
        
        # Notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Transfer tab
        transfer_frame = tk.Frame(notebook, bg=self.DARK_BG)
        notebook.add(transfer_frame, text="Send Money")
        self.create_transfer_tab(transfer_frame, balance_text)
        
        # History tab
        history_frame = tk.Frame(notebook, bg=self.DARK_BG)
        notebook.add(history_frame, text="Transaction History")
        self.create_history_tab(history_frame)
        
        # Users tab
        users_frame = tk.Frame(notebook, bg=self.DARK_BG)
        notebook.add(users_frame, text="All Users")
        self.create_users_tab(users_frame)
        
        # Stats tab
        stats_frame = tk.Frame(notebook, bg=self.DARK_BG)
        notebook.add(stats_frame, text="Statistics")
        self.create_stats_tab(stats_frame)
    
    def create_transfer_tab(self, parent: tk.Frame, balance_label: tk.Label) -> None:
        """Create money transfer tab."""
        frame = tk.Frame(parent, bg=self.CARD_BG, relief='flat', highlightthickness=1,
                        highlightbackground=self.BORDER_COLOR)
        frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        inner = tk.Frame(frame, bg=self.CARD_BG)
        inner.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # Receiver phone
        tk.Label(inner, text="Receiver Phone Number", font=('Segoe UI', 10, 'bold'),
                bg=self.CARD_BG, fg=self.TEXT_PRIMARY).pack(anchor='w', pady=(0, 5))
        receiver_entry = tk.Entry(inner, font=('Segoe UI', 11), width=50,
                                 bg='#2A3142', fg=self.TEXT_PRIMARY, relief='flat',
                                 insertbackground=self.PRIMARY_COLOR, bd=1)
        receiver_entry.pack(fill=tk.X, pady=(0, 20))
        
        # Amount
        tk.Label(inner, text="Amount ($)", font=('Segoe UI', 10, 'bold'),
                bg=self.CARD_BG, fg=self.TEXT_PRIMARY).pack(anchor='w', pady=(0, 5))
        amount_entry = tk.Entry(inner, font=('Segoe UI', 11), width=50,
                               bg='#2A3142', fg=self.TEXT_PRIMARY, relief='flat',
                               insertbackground=self.PRIMARY_COLOR, bd=1)
        amount_entry.pack(fill=tk.X, pady=(0, 25))
        
        # Send button
        def send_transfer():
            try:
                amount = float(amount_entry.get())
                success, message = self.wallet.send_money(
                    self.current_user['phone'],
                    receiver_entry.get(),
                    amount
                )
                
                if success:
                    messagebox.showinfo("Success", message)
                    self.current_user = self.wallet.get_user_info(self.current_user['phone'])
                    balance_label.config(text=f"${self.current_user['balance']:.2f}")
                    receiver_entry.delete(0, tk.END)
                    amount_entry.delete(0, tk.END)
                else:
                    messagebox.showerror("Transfer Failed", message)
            except ValueError:
                messagebox.showerror("Error", "Invalid amount")
        
        send_btn = tk.Button(inner, text="SEND MONEY", font=('Segoe UI', 12, 'bold'),
                            bg=self.PRIMARY_COLOR, fg='white', relief='flat',
                            cursor='hand2', padx=20, pady=12,
                            command=send_transfer)
        send_btn.pack(fill=tk.X)
    
    def create_history_tab(self, parent: tk.Frame) -> None:
        """Create transaction history tab."""
        frame = tk.Frame(parent, bg=self.DARK_BG)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Listbox with scrollbar
        listbox_frame = tk.Frame(frame, bg=self.DARK_BG)
        listbox_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(listbox_frame, bg=self.BORDER_COLOR)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        listbox = tk.Listbox(listbox_frame, font=('Courier', 10), bg=self.CARD_BG,
                            fg=self.TEXT_PRIMARY, relief='flat', bd=0,
                            yscrollcommand=scrollbar.set, highlightthickness=0)
        listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        
        txns = self.wallet.get_user_transactions(self.current_user['phone'])
        
        if not txns:
            listbox.insert(tk.END, "No transactions yet")
        else:
            for txn in txns:
                direction = "→ SENT" if txn['sender_phone'] == self.current_user['phone'] else "← RECEIVED"
                other_party = txn['receiver_name'] if direction == "→ SENT" else txn['sender_name']
                amount_display = f"-${txn['amount']:.2f}" if direction == "→ SENT" else f"+${txn['amount']:.2f}"
                
                line = f"{direction:12} {amount_display:>12}   {other_party:20} {txn['timestamp']}"
                listbox.insert(tk.END, line)
    
    def create_users_tab(self, parent: tk.Frame) -> None:
        """Create all users tab."""
        frame = tk.Frame(parent, bg=self.DARK_BG)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        listbox_frame = tk.Frame(frame, bg=self.DARK_BG)
        listbox_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(listbox_frame, bg=self.BORDER_COLOR)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        listbox = tk.Listbox(listbox_frame, font=('Courier', 10), bg=self.CARD_BG,
                            fg=self.TEXT_PRIMARY, relief='flat', bd=0,
                            yscrollcommand=scrollbar.set, highlightthickness=0)
        listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        
        users = self.wallet.get_all_users()
        listbox.insert(tk.END, f"{'Name':25} {'Phone':15} {'Balance':>12}")
        listbox.insert(tk.END, "-" * 55)
        
        for user in users:
            line = f"{user['name']:25} {user['phone']:15} ${user['balance']:>11.2f}"
            listbox.insert(tk.END, line)
    
    def create_stats_tab(self, parent: tk.Frame) -> None:
        """Create statistics tab."""
        frame = tk.Frame(parent, bg=self.CARD_BG, relief='flat', highlightthickness=1,
                        highlightbackground=self.BORDER_COLOR)
        frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        inner = tk.Frame(frame, bg=self.CARD_BG)
        inner.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        stats = self.wallet.get_statistics(self.current_user['phone'])
        
        # Create grid of stats
        stat_data = [
            ("Current Balance", f"${stats['balance']:.2f}", self.SECONDARY_COLOR),
            ("Total Transactions", str(stats['transactions_count']), self.PRIMARY_COLOR),
            ("Money Sent", f"${stats['total_sent']:.2f}", self.ERROR_COLOR),
            ("Money Received", f"${stats['total_received']:.2f}", self.SUCCESS_COLOR),
        ]
        
        for i, (label, value, color) in enumerate(stat_data):
            col = i % 2
            row = i // 2
            
            stat_frame = tk.Frame(inner, bg=self.DARK_BG, relief='flat', 
                                 highlightthickness=1, highlightbackground=self.BORDER_COLOR)
            stat_frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew', ipadx=15, ipady=15)
            
            tk.Label(stat_frame, text=label, font=('Segoe UI', 10),
                    bg=self.DARK_BG, fg=self.TEXT_SECONDARY).pack(anchor='w')
            tk.Label(stat_frame, text=value, font=('Segoe UI', 20, 'bold'),
                    bg=self.DARK_BG, fg=color).pack(anchor='w', pady=(5, 0))
        
        inner.grid_columnconfigure(0, weight=1)
        inner.grid_columnconfigure(1, weight=1)
    
    def logout(self) -> None:
        """Logout user."""
        self.current_user = None
        self.create_login_screen()


def main():
    root = tk.Tk()
    app = WalletApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()