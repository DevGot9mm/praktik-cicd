import pytest
from kalkulator import tambah, kurang, kali, bagi

def test_tambah():
    assert tambah(3, 2) == 5
    assert tambah(-1, 1) == 0

def test_kurang():
    assert kurang(5, 2) == 3
    assert kurang(2, 5) == -3

def test_kali():
    assert kali(4, 3) == 12
    assert kali(5, 0) == 0

def test_bagi():
    assert bagi(10, 2) == 5
    assert bagi(7, 2) == 3.5

def test_bagi_nol():
    with pytest.raises(ValueError):
        bagi(10, 0)