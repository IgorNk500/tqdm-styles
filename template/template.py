from tqdm.$tqdm_module import tqdm as _tqdm

from .styles import tqdm_neon as _neon
from .styles import tqdm_modern as _modern
from .styles import tqdm_retro as _retro
from .styles import tqdm_compact as _compact
from .styles import tqdm_minimalistic as _minimalistic

from .styles import STYLES


# There are styles functions re-definition with notebook TQDM
def tqdm_neon(iterable, desc: str = "Task", colour: str | None = None,
              gui: bool = False, **kwargs):
    """Neon style"""
    return _neon(iterable, desc, colour, gui, _tqdm, **kwargs)

def tqdm_modern(iterable, desc: str = "Task", colour: str | None = None,
              gui: bool = False, **kwargs):
    """Modern style"""
    return _modern(iterable, desc, colour, gui, _tqdm, **kwargs)

def tqdm_retro(iterable, desc: str = "Task", colour: str | None = None,
              gui: bool = False, **kwargs):
    """Retro style"""
    return _retro(iterable, desc, colour, gui, _tqdm, **kwargs)

def tqdm_compact(iterable, desc: str = "Task", colour: str | None = None,
              gui: bool = False, **kwargs):
    """Compact (without bar) style"""
    return _compact(iterable, desc, colour, gui, _tqdm, **kwargs)

def tqdm_minimalistic(iterable, desc: str = "Task", colour: str | None = None,
              gui: bool = False, **kwargs):
    """Minimalistic (dot) style"""
    return _minimalistic(iterable, desc, colour, gui, _tqdm, **kwargs)


def tqdm(*args, style: str = "default", **kwargs):
    """See `$pyi` for more info"""
    if style == "default":
        return _tqdm(*args, **kwargs)

    return STYLES[style](*args, **kwargs, tqdm=_tqdm)

def trange(*args, style: str = "default", **kwargs):
    """See `$pyi` for more info"""
    if style == "default":
        return _tqdm(*args, **kwargs)

    return STYLES[style](range(*args), **kwargs, tqdm=_tqdm)
