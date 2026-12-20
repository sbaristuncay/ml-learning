from solution import Bank


def test_payment_ids_and_missing_account():
    b = Bank()
    b.create_account(1, "a")
    assert b.schedule_payment(2, "missing", 10, 5) is None
    assert b.schedule_payment(3, "a", 10, 5) == "payment1"
    assert b.schedule_payment(4, "a", 10, 5) == "payment2"


def test_payment_executes_before_operation_at_same_time():
    b = Bank()
    b.create_account(1, "a")
    b.deposit(2, "a", 100)
    b.schedule_payment(3, "a", 40, 7)          # due at 10
    assert b.deposit(9, "a", 0 + 5) == 105     # not yet
    assert b.deposit(10, "a", 5) == 70         # 105 - 40 + 5


def test_payment_skipped_when_insufficient():
    b = Bank()
    b.create_account(1, "a")
    b.deposit(2, "a", 30)
    b.schedule_payment(3, "a", 50, 2)          # due at 5, can't afford
    assert b.deposit(6, "a", 100) == 130
    assert b.top_spenders(7, 1) == ["a(0)"]


def test_payment_order_and_outgoing():
    b = Bank()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "a", 100)
    b.schedule_payment(4, "a", 70, 10)         # payment1 due 14
    b.schedule_payment(5, "a", 50, 9)          # payment2 due 14, scheduled later
    # at 14: payment1 runs (100 -> 30), payment2 skipped (30 < 50)
    assert b.deposit(20, "a", 0 + 1) == 31
    assert b.top_spenders(21, 2) == ["a(70)", "b(0)"]


def test_cancel_payment():
    b = Bank()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "a", 100)
    pid = b.schedule_payment(4, "a", 60, 10)   # due 14
    assert b.cancel_payment(5, "b", pid) is False       # wrong account
    assert b.cancel_payment(6, "a", "payment99") is False
    assert b.cancel_payment(7, "a", pid) is True
    assert b.cancel_payment(8, "a", pid) is False       # already cancelled
    assert b.deposit(20, "a", 0 + 1) == 101


def test_cannot_cancel_executed_payment():
    b = Bank()
    b.create_account(1, "a")
    b.deposit(2, "a", 100)
    pid = b.schedule_payment(3, "a", 10, 2)    # due 5
    assert b.cancel_payment(5, "a", pid) is False   # executes first at 5
