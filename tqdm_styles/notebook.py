"""Styles for IPython Notebook TQDM class"""
from tqdm.notebook import tqdm as _tqdm

from .styles import tqdm_neon, tqdm_modern, tqdm_retro, tqdm_compact, tqdm_minimalistic
from .styles import STYLES

def tqdm(*args, style: str = "default", **kwargs):
    """See `notebook.pyi` for more info
    :arg style: TQDM style (default, neon, modern, retro, compact, minimalistic).
                Set `default` for use normal tqdm (`tqdm.tqdm`)
    :returns TQDM iterable object"""
    return STYLES[style](*args, **kwargs, tqdm=_tqdm)

def trange(*args, style: str = "default", **kwargs):
    """See 'notebook.pyi` for more info
    :arg style: TQDM style (default, neon, modern, retro, compact, minimalistic).
                Set `default` for use normal tqdm (`tqdm.tqdm`)
    :returns TQDM iterable object"""
    return STYLES[style](range(*args), **kwargs, tqdm=_tqdm)
