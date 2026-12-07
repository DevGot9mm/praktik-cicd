from kalkulator import tambah, kurang

def test_tambah():
    assert tambah(3, 2) == 5

def test_kurang():
    assert kurang(5, 2) == 3
