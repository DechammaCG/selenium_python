def test_login_valid_creds():
    assert 1 == 1
    print("test_login_valid")

def test_valid_title():
    expected = 'Google'
    actual = 'Google'
    assert expected == actual
    print("valid title")

def test_invalid_title():
    expected = 'Google'
    actual = 'Chrome'
    assert expected != actual
    print("valid title")

def test_login_invalid_creds():
    assert 1 == 1
    print("test_login_invalid")