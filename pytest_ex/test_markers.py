import pytest


def test_login_valid_creds():
    assert 1 == 1
    print("test_login_valid")

@pytest.mark.regression
def test_valid_title():
    expected = 'Google'
    actual = 'Google'
    assert expected == actual
    print("valid title")

@pytest.mark.regression
@pytest.mark.sanity
def test_invalid_title():
    expected = 'Google'
    actual = 'Chrome'
    assert expected != actual
    print("valid title")

@pytest.mark.sanity
def test_login_invalid_creds():
    assert 1 == 1
    print("test_login_invalid")