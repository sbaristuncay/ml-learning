from solution import Bank


def test_create_account():
    b = Bank()
    assert b.create_account(1, "acc1") is True
    assert b.create_account(2, "acc1") is False
    assert b.create_account(3, "acc2") is True


def test_deposit():
    b = Bank()
    b.create_account(1, "acc1")
    assert b.deposit(2, "acc1", 100) == 100
    assert b.deposit(3, "acc1", 50) == 150
    assert b.deposit(4, "missing", 10) is None


def test_transfer_success():
    b = Bank()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "a", 500)
    assert b.transfer(4, "a", "b", 200) == 300
    assert b.deposit(5, "b", 0 + 1) == 201


def test_transfer_failures_change_nothing():
    b = Bank()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "a", 100)
    assert b.transfer(4, "a", "b", 101) is None      # insufficient
    assert b.transfer(5, "a", "a", 10) is None       # same account
    assert b.transfer(6, "a", "zzz", 10) is None     # missing target
    assert b.transfer(7, "zzz", "a", 10) is None     # missing source
    assert b.deposit(8, "a", 1) == 101
    assert b.deposit(9, "b", 1) == 1


def test_transfer_exact_balance():
    b = Bank()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "a", 100)
    assert b.transfer(4, "a", "b", 100) == 0
