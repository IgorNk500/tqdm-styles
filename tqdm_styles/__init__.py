"""**Some progress bar presets (styles) for TQDM**
Read more in `__init__.pyi`"""

from .styles import tqdm_neon, tqdm_modern, tqdm_retro, tqdm_compact, tqdm_minimalistic
from .styles import STYLES

# Version definition
# Used as dynamic version in pyproject.toml (see pyproject.toml in repository)
__version__ = "1.0.2"


def tqdm(*args, style: str = "default", **kwargs):
    """See `__init__.pyi` for more info
    :arg style: TQDM style (default, neon, modern, retro, compact, minimalistic).
                Set `default` for use normal tqdm (`tqdm.tqdm`)
    :returns TQDM iterable object"""
    return STYLES[style](*args, **kwargs)

def trange(*args, style: str = "default", **kwargs):
    """See `__init__.pyi` for more info
        :arg style: TQDM style (default, neon, modern, retro, compact, minimalistic).
                    Set `default` for use normal tqdm (`tqdm.tqdm`)
        :returns TQDM iterable object"""
    return STYLES[style](range(*args), **kwargs)
