import pytest

import pysimplevalidate as pysv


@pytest.mark.parametrize('validator', [pysv.validateIPv4, pysv.validateIP])
@pytest.mark.parametrize('address', ['0.0.0.0', '8.8.8.8', '127.0.0.1', '255.255.255.255'])
def test_ipv4_addresses(validator, address):
    assert validator(address) == address


@pytest.mark.parametrize('validator', [pysv.validateIPv4, pysv.validateIP])
@pytest.mark.parametrize('address', [
    '08.08.08.08', '8.8.8.8.8.8', '300.255.255.255', '256.1.2.3',
    '1.2.3.256', '1.2.3', '1.2.3.4.', '1.2.3.4suffix', 'prefix1.2.3.4',
    '01.2.3.4', '1.2.3.4\n',
])
def test_reject_invalid_ipv4_addresses(validator, address):
    with pytest.raises(pysv.ValidationException):
        validator(address, strip=False)


@pytest.mark.parametrize('validator', [pysv.validateIPv4, pysv.validateIP])
def test_ipv4_validation_options(validator):
    assert validator('  127.0.0.1  ') == '127.0.0.1'
    assert validator('', blank=True) == ''
    assert validator('automatic', allowRegexes=['^automatic$']) == 'automatic'
    with pytest.raises(pysv.ValidationException, match='Invalid address'):
        validator('8.8.8.8.8.8', excMsg='Invalid address')
    with pytest.raises(pysv.ValidationException, match='blocked'):
        validator('127.0.0.1', blockRegexes=[('127', 'blocked')])


@pytest.mark.parametrize('address', ['::1', '2001:db8::1', '::ffff:192.0.2.1'])
def test_generic_ip_still_accepts_ipv6(address):
    assert pysv.validateIP(address) == address


@pytest.mark.parametrize('address', ['::1', '2001:db8::1', '::ffff:192.0.2.1', 'fe80::7:8%eth0'])
def test_ipv6_addresses(address):
    assert pysv.validateIPv6(address) == address


@pytest.mark.parametrize('validator', [pysv.validateIPv6, pysv.validateIP])
@pytest.mark.parametrize('address', ['junk::1', '::1junk', '2001:db8::1junk', '::1\n'])
def test_reject_partial_ipv6_addresses(validator, address):
    with pytest.raises(pysv.ValidationException):
        validator(address, strip=False)
