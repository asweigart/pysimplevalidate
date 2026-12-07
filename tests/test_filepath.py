import pytest

import pysimplevalidate as pysv


def test_missing_path_must_exist(tmpdir):
    missing = str(tmpdir.join('missing.txt'))
    with pytest.raises(pysv.ValidationException):
        pysv.validateFilepath(missing, mustExist=True)


def test_missing_path_custom_message(tmpdir):
    missing = str(tmpdir.join('missing.txt'))
    with pytest.raises(pysv.ValidationException, match='Choose an existing path'):
        pysv.validateFilepath(missing, mustExist=True, excMsg='Choose an existing path')


def test_missing_paths_allowed_by_default(tmpdir):
    missing = str(tmpdir.join('missing.txt'))
    assert pysv.validateFilepath(missing) == missing
    assert pysv.validateFilepath(missing, mustExist=False) == missing


def test_existing_file_and_directory(tmpdir):
    existing_file = tmpdir.join('example.txt')
    existing_file.write('example')
    for path in (str(existing_file), str(tmpdir)):
        assert pysv.validateFilepath(path, mustExist=True) == path
        assert pysv.validateFilepath('  ' + path + '  ', mustExist=True) == path


def test_missing_path_after_stripping(tmpdir):
    missing = str(tmpdir.join('missing.txt'))
    with pytest.raises(pysv.ValidationException):
        pysv.validateFilepath('  ' + missing + '  ', mustExist=True)


def test_prevalidation_overrides_must_exist(tmpdir):
    assert pysv.validateFilepath('', blank=True, mustExist=True) == ''
    missing = str(tmpdir.join('allowed.txt'))
    assert pysv.validateFilepath(missing, allowRegexes=['allowed'], mustExist=True) == missing
    with pytest.raises(pysv.ValidationException, match='blocked'):
        pysv.validateFilepath(str(tmpdir), blockRegexes=[('.*', 'blocked')], mustExist=True)
