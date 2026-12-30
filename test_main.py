# tests.py
# PyTest tests
from tqdm import tqdm as _tqdm

from tqdm_styles import tqdm, trange
from tqdm_styles import DEFAULT, NEON, MODERN, RETRO, COMPACT, MINIMALISTIC

def test_tqdm_is_tqdm():
    assert isinstance(tqdm(range(1)), _tqdm)

def test_trange_is_tqdm():
    assert isinstance(trange(1), _tqdm)


def test_styles_constants_has_true_values():
    assert DEFAULT      == "default"
    assert NEON         == "neon"
    assert MODERN       == "modern"
    assert RETRO        == "retro"
    assert COMPACT      == "compact"
    assert MINIMALISTIC == "minimalistic"
