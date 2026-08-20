

from DigitalWallet import DigitalWallet



def test_normal_transaction():

    wallet = DigitalWallet()

    wallet.create_account("A001", "Karthi", "1234")

    wallet.deposit("A001", 10000, "1234", "T001")

    transaction = wallet.withdraw(
        "A001",
        2000,
        "1234",
        "T002"
    )

    assert transaction["status"] == "SUCCESS"
    assert wallet.get_balance("A001") == 8000

    print("PASS - Normal transaction")



def test_insufficient_balance():

    wallet = DigitalWallet()

    wallet.create_account("A002", "User2", "1234")

    wallet.deposit("A002", 5000, "1234", "T003")

    try:

        wallet.withdraw(
            "A002",
            10000,
            "1234",
            "T004"
        )

        assert False

    except ValueError as e:

        assert str(e) == "Insufficient balance"

    print("PASS - Insufficient balance")



def test_daily_limit():

    wallet = DigitalWallet(daily_limit=10000)

    wallet.create_account("A003", "User3", "1234")

    wallet.deposit(
        "A003",
        8000,
        "1234",
        "T005"
    )

    try:

        wallet.deposit(
            "A003",
            3000,
            "1234",
            "T006"
        )

        assert False

    except ValueError as e:

        assert str(e) == "Daily transaction limit exceeded"

    print("PASS - Daily transaction limit")




def test_multiple_failed_pins():

    wallet = DigitalWallet()

    wallet.create_account("A004", "User4", "1234")

    for i in range(3):

        try:

            wallet.deposit(
                "A004",
                1000,
                "9999",
                "PIN" + str(i)
            )

        except ValueError:
            pass

    assert wallet.accounts["A004"]["failed_pins"] == 3

    print("PASS - Multiple failed PIN attempts")



def test_suspicious_transaction():

    wallet = DigitalWallet(
        large_transaction_limit=10000
    )

    wallet.create_account(
        "A005",
        "User5",
        "1234"
    )

    wallet.deposit(
        "A005",
        50000,
        "1234",
        "T010"
    )

    transaction = wallet.withdraw(
        "A005",
        20000,
        "1234",
        "T011"
    )

    assert transaction["status"] == "SUSPICIOUS"

    print("PASS - Suspicious transaction")




def test_duplicate_transaction():

    wallet = DigitalWallet()

    wallet.create_account(
        "A006",
        "User6",
        "1234"
    )

    wallet.deposit(
        "A006",
        5000,
        "1234",
        "T012"
    )

    try:

        wallet.deposit(
            "A006",
            1000,
            "1234",
            "T012"
        )

        assert False

    except ValueError as e:

        assert str(e) == "Duplicate transaction"

    print("PASS - Duplicate transaction rejected")




def test_negative_amount():

    wallet = DigitalWallet()

    wallet.create_account(
        "A007",
        "User7",
        "1234"
    )

    try:

        wallet.deposit(
            "A007",
            -500,
            "1234",
            "T013"
        )

        assert False

    except ValueError as e:

        assert str(e) == "Amount must be positive"

    print("PASS - Negative amount rejected")




def test_concurrent_transactions():

    wallet = DigitalWallet()

    wallet.create_account(
        "A008",
        "User8",
        "1234"
    )

    wallet.deposit(
        "A008",
        10000,
        "1234",
        "T014"
    )

    

    transaction1 = wallet.withdraw(
        "A008",
        6000,
        "1234",
        "T015"
    )

    try:

        transaction2 = wallet.withdraw(
            "A008",
            6000,
            "1234",
            "T016"
        )

        assert False

    except ValueError as e:

        assert str(e) == "Insufficient balance"

    assert wallet.get_balance("A008") == 4000

    print("PASS - Concurrent transaction balance protection")



print("\n===== DIGITAL WALLET QA TESTS =====\n")

test_normal_transaction()
test_insufficient_balance()
test_daily_limit()
test_multiple_failed_pins()
test_suspicious_transaction()
test_duplicate_transaction()
test_negative_amount()
test_concurrent_transactions()

print("\n===== ALL TESTS PASSED =====")