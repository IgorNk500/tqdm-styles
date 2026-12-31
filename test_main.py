# tests.py
# PyTest tests
from tqdm import tqdm as _tqdm

from tqdm_styles import tqdm, trange
from tqdm_styles import DEFAULT, NEON, MODERN, RETRO, COMPACT, MINIMALISTIC


# Default style
def test_tqdm_is_tqdm():
    assert isinstance(tqdm(range(1)), _tqdm)
    assert isinstance(tqdm(["a", "b", "c"]), _tqdm)

# Custom styles
def test_tqdm_neon_is_tqdm():
    assert isinstance(tqdm(range(1), style=NEON), _tqdm)
    assert isinstance(tqdm(["a", "b", "c"], style=NEON), _tqdm)

def test_tqdm_modern_is_tqdm():
    assert isinstance(tqdm(range(1), style=MODERN), _tqdm)
    assert isinstance(tqdm(["a", "b", "c"], style=MODERN), _tqdm)

def test_tqdm_retro_is_tqdm():
    assert isinstance(tqdm(range(1), style=RETRO), _tqdm)
    assert isinstance(tqdm(["a", "b", "c"], style=RETRO), _tqdm)

def test_tqdm_compact_is_tqdm():
    assert isinstance(tqdm(range(1), style=COMPACT), _tqdm)
    assert isinstance(tqdm(["a", "b", "c"], style=COMPACT), _tqdm)

def test_tqdm_minimalistic_is_tqdm():
    assert isinstance(tqdm(range(1), style=MINIMALISTIC), _tqdm)
    assert isinstance(tqdm(["a", "b", "c"], style=MINIMALISTIC), _tqdm)


# Default style
def test_trange_is_tqdm():
    assert isinstance(trange(1), _tqdm)

# Custom styles
def test_trange_neon_is_tqdm():
    assert isinstance(trange(1, style=NEON), _tqdm)

def test_trange_modern_is_tqdm():
    assert isinstance(trange(1, style=MODERN), _tqdm)

def test_trange_retro_is_tqdm():
    assert isinstance(trange(1, style=RETRO), _tqdm)

def test_trange_compact_is_tqdm():
    assert isinstance(trange(1, style=COMPACT), _tqdm)

def test_trange_minimalistic_is_tqdm():
    assert isinstance(trange(1, style=MINIMALISTIC), _tqdm)


def test_styles_constants_has_true_values():
    assert DEFAULT      == "default"
    assert NEON         == "neon"
    assert MODERN       == "modern"
    assert RETRO        == "retro"
    assert COMPACT      == "compact"
    assert MINIMALISTIC == "minimalistic"
