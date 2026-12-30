"""Some progress bar presets (styles) for TQDM"""

from .styles import tqdm_neon, tqdm_modern, tqdm_retro, tqdm_compact, tqdm_minimalistic
from .styles import STYLES

from .defs import DEFAULT, NEON, MODERN, RETRO, COMPACT, MINIMALISTIC

# Version definition
# Used as dynamic version in pyproject.toml (see pyproject.toml in repository)
__version__ = "1.0.2"


def tqdm(*args, style: str = "default", **kwargs):
    """See `__init__.pyi` for more info"""
    return STYLES[style](*args, **kwargs)

def trange(*args, style: str = "default", **kwargs):
    """See `__init__.pyi` for more info"""
    return STYLES[style](range(*args), **kwargs)
