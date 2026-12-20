from solution import Bank


def make_bank():
    b = Bank()
    for i, acc in enumerate(["acc3", "acc1", "acc2", "acc4"]):
        b.create_account(i + 1, acc)
    b.deposit(10, "acc1", 1000)
    b.deposit(11, "acc2", 1000)
    b.deposit(12, "acc3", 1000)
    return b


def test_top_spenders_basic():
    b = make_bank()
    b.transfer(20, "acc1", "acc2", 300)
    b.transfer(21, "acc2", "acc3", 100)
    b.transfer(22, "acc1", "acc3", 50)
    assert b.top_spenders(30, 2) == ["acc1(350)", "acc2(100)"]


def test_top_spenders_ties_and_zero():
    b = make_bank()
    b.transfer(20, "acc2", "acc1", 100)
    b.transfer(21, "acc1", "acc2", 100)
    assert b.top_spenders(30, 4) == ["acc1(100)", "acc2(100)", "acc3(0)", "acc4(0)"]


def test_top_spenders_n_larger_than_accounts():
    b = make_bank()
    assert b.top_spenders(30, 10) == ["acc1(0)", "acc2(0)", "acc3(0)", "acc4(0)"]


def test_failed_transfer_not_counted():
    b = make_bank()
    b.transfer(20, "acc4", "acc1", 5)   # acc4 has no money
    assert b.top_spenders(30, 1) == ["acc1(0)"]
