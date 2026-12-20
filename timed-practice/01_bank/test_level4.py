from solution import Bank


def test_merge_basic():
    b = Bank()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.create_account(3, "c")
    b.deposit(4, "a", 100)
    b.deposit(5, "b", 200)
    b.transfer(6, "b", "c", 50)
    assert b.merge_accounts(7, "a", "a") is False
    assert b.merge_accounts(8, "a", "zzz") is False
    assert b.merge_accounts(9, "a", "b") is True
    assert b.deposit(10, "b", 5) is None              # b no longer exists
    assert b.deposit(11, "a", 0 + 1) == 251           # 100 + 150 + 1
    assert b.top_spenders(12, 2) == ["a(50)", "c(0)"]


def test_merge_moves_pending_payments():
    b = Bank()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "b", 100)
    pid = b.schedule_payment(4, "b", 30, 10)          # due 14
    b.merge_accounts(5, "a", "b")
    assert b.cancel_payment(6, "b", pid) is False
    pid2 = b.schedule_payment(7, "a", 20, 3)          # due 10
    assert b.cancel_payment(8, "a", pid2) is True
    assert b.deposit(15, "a", 0 + 1) == 71            # 100 - 30 + 1


def test_get_balance_history():
    b = Bank()
    b.create_account(5, "a")
    b.deposit(10, "a", 100)
    b.deposit(20, "a", 50)
    assert b.get_balance(30, "a", 4) is None          # before creation
    assert b.get_balance(31, "a", 5) == 0
    assert b.get_balance(32, "a", 10) == 100
    assert b.get_balance(33, "a", 15) == 100
    assert b.get_balance(34, "a", 20) == 150
    assert b.get_balance(35, "missing", 20) is None


def test_get_balance_with_payments_and_merge():
    b = Bank()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "b", 100)
    b.schedule_payment(4, "b", 40, 6)                 # due 10
    b.merge_accounts(20, "a", "b")
    assert b.get_balance(25, "b", 9) == 100
    assert b.get_balance(26, "b", 10) == 60           # payment ran at 10
    assert b.get_balance(27, "b", 20) is None         # merged away at 20
    assert b.get_balance(28, "a", 19) == 0
    assert b.get_balance(29, "a", 20) == 60
