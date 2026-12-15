import pathlib

import pytest

import wannier90io as w90io


@pytest.mark.parametrize('example', [f'example{i:02d}' for i in [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 17, 18, 19, 20]])
def test_parse_win(wannier90, example):
    with open(pathlib.Path(wannier90)/f'examples/{example}/wannier.win', 'r') as fh:
        contents = fh.read()

    try:
        parsed_win = w90io.parse_win_raw(contents)
    except Exception:
        assert False

    try:
        w90io._schema.WIN.parse_obj(parsed_win)
    except Exception:
        assert False


@pytest.mark.parametrize(
    'line, expected',
    [
        ('exclude_bands : 1-12, 35-44\n', list(range(1, 13)) + list(range(35, 45))),
        ('exclude_bands : 1, 3-5, 8\n', [1, 3, 4, 5, 8]),
        ('exclude_bands : 1-3,\t 5-7\n', [1, 2, 3, 5, 6, 7]),
        ('exclude_bands: 1-12,35-44\n', list(range(1, 13)) + list(range(35, 45))),
    ],
)
def test_parse_win_exclude_bands(line, expected):
    parsed = w90io.parse_win_raw(line)
    assert parsed['parameters']['exclude_bands'] == expected
