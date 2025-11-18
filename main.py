class BankAccount:
    """Bank hisob raqami uchun asosiy klass (superklass)."""
    def __init__(self, owner, initial_balance=0.0):
        self._owner = owner  
        self.__balance = initial_balance  

    def deposit(self, amount):
        """Hisobga pul qo'yish."""
        if amount > 0:
            self.__balance += amount
            print(f"✅ {amount} qo'shildi. Yangi balans: {self.get_balance()} so'm.")
            return True
        return False

    def withdraw(self, amount):
        """Hisobdan pul yechish (subklasslar tomonidan qayta yoziladi - Polimorfizm)."""
        if self.__balance >= amount:
            self.__balance -= amount
            print(f"✅ {amount} yechildi. Yangi balans: {self.get_balance()} so'm.")
            return True
        else:
            print("❌ Balans yetarli emas.")
            return False

    def get_balance(self):
        """Maxfiy balansni ko'rsatish metodi."""
        return self.__balance

    def get_owner(self):
        """Hisob egasini qaytarish."""
        return self._owner

class SavingsAccount(BankAccount):
    """Jamg'arma hisob raqami (foiz qo'shish qoidasi)."""
    def __init__(self, owner, initial_balance=0.0, interest_rate=0.01):
        super().__init__(owner, initial_balance)
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        """Jamg'arma hisobidan pul yechish (foizlar bilan)."""
        # Oddiylik uchun foizni faqat yechishda hisoblaymiz
        interest = self.get_balance() * self.interest_rate
        print(f"➕ Jamg'arma foizi hisoblandi: {interest:.2f} so'm.")
        self.deposit(interest) 

        return super().withdraw(amount)

class CheckingAccount(BankAccount):
    """Hozirgi hisob raqami (overdraft imkoniyati)."""
    def __init__(self, owner, initial_balance=0.0, overdraft_limit=500.0):
        super().__init__(owner, initial_balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        """Hozirgi hisobdan pul yechish (overdraft ruxsati bilan)."""
        max_withdrawal = self.get_balance() + self.overdraft_limit

        if amount <= max_withdrawal:
            current_balance = self.get_balance()
            if current_balance >= amount:
                 print(f"✅ {amount} yechildi. Yangi balans: {current_balance - amount} so'm.")
            else:
                 overdraft_used = amount - current_balance
                 print(f"⚠️ {amount} yechildi (Overdraft ishlatildi: {overdraft_used} so'm). Yangi balans: {current_balance - amount} so'm.")
            
            setattr(self, '_BankAccount__balance', current_balance - amount)
            return True
        else:
            print(f"❌ Yechish mumkin emas. Limit: {max_withdrawal} so'm.")
            return False


print("--- Bank Hisoblarida Polimorfizm ---")
accounts = [
    SavingsAccount("Ali", 1000, 0.05),
    CheckingAccount("Vali", 500, 100)
]

for account in accounts:
    print(f"\n👤 {account.get_owner()} hisobi (Turi: {type(account).__name__})")
    print(f"💳 Boshlang'ich balans: {account.get_balance()} so'm")

    if account.withdraw(100):
        print(f"💰 Qoldiq: {account.get_balance()} so'm")

print("\n--- Overdraftni sinash (CheckingAccount) ---")
accounts[1].withdraw(550)
accounts[1].withdraw(500)
