from bank_system import BankAccount

def test_deposit():
    acc = BankAccount("A", 100)
    assert acc.deposit(50) == 150

def test_invalid_deposit():
    acc = BankAccount("A", 100)
    assert acc.deposit(-10) == "Invalid deposit"

def test_withdraw_success():
    acc = BankAccount("A", 100)
    assert acc.withdraw(40) == 60

def test_withdraw_fail():
    acc = BankAccount("A", 50)
    assert acc.withdraw(100) == "Insufficient funds"

def test_transfer_success():
    acc1 = BankAccount("A", 100)
    acc2 = BankAccount("B", 50)
    assert acc1.transfer(acc2, 50) == "Transfer successful"
    assert acc2.balance == 100

def test_transfer_fail():
    acc1 = BankAccount("A", 30)
    acc2 = BankAccount("B", 50)
    assert acc1.transfer(acc2, 100) == "Transfer failed"