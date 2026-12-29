from ids import isin_ok, dti_ok, lei_ok


def test_reales():
    assert isin_ok("US0378331005")            # Apple
    assert dti_ok("2QWSBDMNC")                # USDT en Ethereum
    assert lei_ok("506700GE1G29325QX363")     # GLEIF


def test_ficticios():
    assert isin_ok("QZTESTBONO17")
    assert dti_ok("TSTBND01B") and dti_ok("TSTCSH01G") and dti_ok("TSTLDG01F")
    assert lei_ok("TEST00BONOFICTICIO09")


def test_un_caracter_cambiado_se_detecta():
    assert not isin_ok("QZTESTBONO18")
    assert not dti_ok("TSTBND01C")
    assert not lei_ok("TEST00BONOFICTICIO08")


def test_bitcoin_es_la_excepcion():
    assert dti_ok("4H95J0R2X")