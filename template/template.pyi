"""Some progress bar presets (styles) for tqdm.$tqdm_module ($tqdm_name)"""
from _typeshed import SupportsWrite
from typing import TypeVar, Iterable, Mapping, Literal, overload

from tqdm.$tqdm_module import tqdm as _tqdm

STYLE_T = Literal["default", "neon", "modern", "retro", "compact", "minimalistic"]

__all__ = ["tqdm_neon",
           "tqdm_modern",
           "tqdm_retro",
           "tqdm_compact",
           "tqdm_minimalistic",
           "tqdm",
           "trange"
          ]

_T = TypeVar("_T")

# There are styles functions re-definition with notebook TQDM
def tqdm_neon(iterable: Iterable[_T],
              desc: str = "Task",
              total: float | None = None,
              leave: bool | None = True,
              file: SupportsWrite[str] | None = None,
              ncols: int | None = None,
              mininterval: float = 0.1,
              maxinterval: float = 10.0,
              miniters: float | None = None,
              ascii: bool | str | None = None,
              disable: bool | None = False,
              unit: str = "it",
              unit_scale: bool | float = False,
              dynamic_ncols: bool = False,
              smoothing: float = 0.3,
              bar_format: str | None = None,
              initial: float = 0,
              position: int | None = None,
              postfix: Mapping[str, object] | str | None = None,
              unit_divisor: float = 1000,
              write_bytes: bool = False,
              lock_args: tuple[bool | None, float | None] | tuple[bool | None] | None = None,
              nrows: int | None = None,
              colour: str | None = None,
              delay: float | None = 0,
              gui: bool = False,
              **kwargs):
    """Neon style for $tqdm_name"""
    ...

def tqdm_modern(iterable: Iterable[_T],
               desc: str = "Task",
               total: float | None = None,
               leave: bool | None = True,
               file: SupportsWrite[str] | None = None,
               ncols: int | None = None,
               mininterval: float = 0.1,
               maxinterval: float = 10.0,
               miniters: float | None = None,
               ascii: bool | str | None = None,
               disable: bool | None = False,
               unit: str = "it",
               unit_scale: bool | float = False,
               dynamic_ncols: bool = False,
               smoothing: float = 0.3,
               bar_format: str | None = None,
               initial: float = 0,
               position: int | None = None,
               postfix: Mapping[str, object] | str | None = None,
               unit_divisor: float = 1000,
               write_bytes: bool = False,
               lock_args: tuple[bool | None, float | None] | tuple[bool | None] | None = None,
               nrows: int | None = None,
               colour: str | None = None,
               delay: float | None = 0,
               gui: bool = False,
               **kwargs):
    """Modern style for $tqdm_name"""
    ...

def tqdm_retro(iterable: Iterable[_T],
               desc: str = "Task",
               total: float | None = None,
               leave: bool | None = True,
               file: SupportsWrite[str] | None = None,
               ncols: int | None = None,
               mininterval: float = 0.1,
               maxinterval: float = 10.0,
               miniters: float | None = None,
               ascii: bool | str | None = None,
               disable: bool | None = False,
               unit: str = "it",
               unit_scale: bool | float = False,
               dynamic_ncols: bool = False,
               smoothing: float = 0.3,
               bar_format: str | None = None,
               initial: float = 0,
               position: int | None = None,
               postfix: Mapping[str, object] | str | None = None,
               unit_divisor: float = 1000,
               write_bytes: bool = False,
               lock_args: tuple[bool | None, float | None] | tuple[bool | None] | None = None,
               nrows: int | None = None,
               colour: str | None = None,
               delay: float | None = 0,
               gui: bool = False,
               **kwargs):
    """Retro style for $tqdm_name"""
    ...

def tqdm_compact(iterable: Iterable[_T],
                desc: str = "Task",
                total: float | None = None,
                leave: bool | None = True,
                file: SupportsWrite[str] | None = None,
                ncols: int | None = None,
                mininterval: float = 0.1,
                maxinterval: float = 10.0,
                miniters: float | None = None,
                ascii: bool | str | None = None,
                disable: bool | None = False,
                unit: str = "it",
                unit_scale: bool | float = False,
                dynamic_ncols: bool = False,
                smoothing: float = 0.3,
                bar_format: str | None = None,
                initial: float = 0,
                position: int | None = None,
                postfix: Mapping[str, object] | str | None = None,
                unit_divisor: float = 1000,
                write_bytes: bool = False,
                lock_args: tuple[bool | None, float | None] | tuple[bool | None] | None = None,
                nrows: int | None = None,
                colour: str | None = None,
                delay: float | None = 0,
                gui: bool = False,
                **kwargs):
    """Compact (without bar) style for $tqdm_name"""
    ...

def tqdm_minimalistic(iterable: Iterable[_T],
                      desc: str = "Task",
                      total: float | None = None,
                      leave: bool | None = True,
                      file: SupportsWrite[str] | None = None,
                      ncols: int | None = None,
                      mininterval: float = 0.1,
                      maxinterval: float = 10.0,
                      miniters: float | None = None,
                      ascii: bool | str | None = None,
                      disable: bool | None = False,
                      unit: str = "it",
                      unit_scale: bool | float = False,
                      dynamic_ncols: bool = False,
                      smoothing: float = 0.3,
                      bar_format: str | None = None,
                      initial: float = 0,
                      position: int | None = None,
                      postfix: Mapping[str, object] | str | None = None,
                      unit_divisor: float = 1000,
                      write_bytes: bool = False,
                      lock_args: tuple[bool | None, float | None] | tuple[bool | None] | None = None,
                      nrows: int | None = None,
                      colour: str | None = None,
                      delay: float | None = 0,
                      gui: bool = False,
                      **kwargs):
    """Minimalistic (dot) style for $tqdm_name"""
    ...

def tqdm(iterable: Iterable[_T],
        desc: str | None = None,
        total: float | None = None,
        leave: bool | None = True,
        file: SupportsWrite[str] | None = None,
        ncols: int | None = None,
        mininterval: float = 0.1,
        maxinterval: float = 10.0,
        miniters: float | None = None,
        ascii: bool | str | None = None,
        disable: bool | None = False,
        unit: str = "it",
        unit_scale: bool | float = False,
        dynamic_ncols: bool = False,
        smoothing: float = 0.3,
        bar_format: str | None = None,
        initial: float = 0,
        position: int | None = None,
        postfix: Mapping[str, object] | str | None = None,
        unit_divisor: float = 1000,
        write_bytes: bool = False,
        lock_args: tuple[bool | None, float | None] | tuple[bool | None] | None = None,
        nrows: int | None = None,
        colour: str | None = None,
        delay: float | None = 0,
        gui: bool = False,
        style: STYLE_T = "default",
        **kwargs) -> _tqdm:
    """TQDM bar stylization. It is a function and returns TQDM object.

    Styles
    ----------
    **Neon**         -    `neon`         -    Neon style\n
    **Modern**       -    `modern`       -    Modern style\n
    **Retro**        -    `retro`        -    Retro style\n
    **Compact**      -    `compact`      -    Compact (without bar) style\n
    **Minimalistic** -    `minimalistic` -    Minimalistic (dot) style\n

    Parameters
    ----------
    iterable  : iterable, optional
        Iterable to decorate with a progress bar.
        Leave blank to manually manage the updates.
    desc  : str, optional
        Prefix for the progress bar.
    total  : int or float, optional
        The number of expected iterations. If unspecified,
        len(iterable) is used if possible. If float("inf") or as a last
        resort, only basic progress statistics are displayed
        (no ETA, no progress bar).
        If `gui` is True and this parameter needs subsequent updating,
        specify an initial arbitrary large positive number,
        e.g. 9e9.
    leave  : bool, optional
        If [default: True], keeps all traces of the progress bar
        upon termination of iteration.
        If `None`, will leave only if `position` is `0`.
    file  : `io.TextIOWrapper` or `io.StringIO`, optional
        Specifies where to output the progress messages
        (default: sys.stderr). Uses `file.write(str)` and `file.flush()`
        methods.  For encoding, see `write_bytes`.
    ncols  : int, optional
        The width of the entire output message. If specified,
        dynamically resizes the progress bar to stay within this bound.
        If unspecified, attempts to use environment width. The
        fallback is a meter width of 10 and no limit for the counter and
        statistics. If 0, will not print any meter (only stats).
    mininterval  : float, optional
        Minimum progress display update interval [default: 0.1] seconds.
    maxinterval  : float, optional
        Maximum progress display update interval [default: 10] seconds.
        Automatically adjusts `miniters` to correspond to `mininterval`
        after long display update lag. Only works if `dynamic_miniters`
        or monitor thread is enabled.
    miniters  : int or float, optional
        Minimum progress display update interval, in iterations.
        If 0 and `dynamic_miniters`, will automatically adjust to equal
        `mininterval` (more CPU efficient, good for tight loops).
        If > 0, will skip display of specified number of iterations.
        Tweak this and `mininterval` to get very efficient loops.
        If your progress is erratic with both fast and slow iterations
        (network, skipping items, etc.) you should set miniters=1.
    ascii  : bool or str, optional
        If unspecified or False, use Unicode (smooth blocks) to fill
        the meter. The fallback is to use ASCII characters " 123456789#".
    disable  : bool, optional
        Whether to disable the entire progress bar wrapper
        [default: False]. If set to None, disable on non-TTY.
    unit  : str, optional
        String that will be used to define the unit of each iteration
        [default: it].
    unit_scale  : bool or int or float, optional
        If 1 or True, the number of iterations will be reduced/scaled
        automatically and a metric prefix following the
        International System of Units standard will be added
        (kilo, mega, etc.) [default: False]. If any other non-zero
        number, will scale `total` and `n`.
    dynamic_ncols  : bool, optional
        If set, constantly alters `ncols` and `nrows` to the
        environment (allowing for window resizes) [default: False].
    smoothing  : float, optional
        Exponential moving average smoothing factor for speed estimates
        (ignored in GUI mode). Ranges from 0 (average speed) to 1
        (current/instantaneous speed) [default: 0.3].
    bar_format  : str, optional
        Specify a custom bar string formatting. May impact performance.
        [default: '{l_bar}{bar}{r_bar}'], where
        l_bar='{desc}: {percentage:3.0f}%|' and
        r_bar='| {n_fmt}/{total_fmt} [{elapsed}<{remaining}, '
            '{rate_fmt}{postfix}]'
        Possible vars: l_bar, bar, r_bar, n, n_fmt, total, total_fmt,
            percentage, elapsed, elapsed_s, ncols, nrows, desc, unit,
            rate, rate_fmt, rate_noinv, rate_noinv_fmt,
            rate_inv, rate_inv_fmt, postfix, unit_divisor,
            remaining, remaining_s, eta.
        Note that a trailing ": " is automatically removed after {desc}
        if the latter is empty.
    initial  : int or float, optional
        The initial counter value. Useful when restarting a progress
        bar [default: 0]. If using float, consider specifying `{n:.3f}`
        or similar in `bar_format`, or specifying `unit_scale`.
    position  : int, optional
        Specify the line offset to print this bar (starting from 0)
        Automatic if unspecified.
        Useful to manage multiple bars at once (eg, from threads).
    postfix  : dict or *, optional
        Specify additional stats to display at the end of the bar.
        Calls `set_postfix(**postfix)` if possible (dict).
    unit_divisor  : float, optional
        [default: 1000], ignored unless `unit_scale` is True.
    write_bytes  : bool, optional
        Whether to write bytes. If (default: False) will write unicode.
    lock_args  : tuple, optional
        Passed to `refresh` for intermediate output
        (initialisation, iterating, and updating).
    nrows  : int, optional
        The screen height. If specified, hides nested bars outside this
        bound. If unspecified, attempts to use environment height.
        The fallback is 20.
    colour  : str, optional
        Bar colour (e.g. 'green', '#00ff00').
    delay  : float, optional
        Don't display until [default: 0] seconds have elapsed.
    gui  : bool, optional
        WARNING: internal parameter - do not use.
        Use tqdm.gui.tqdm(...) instead. If set, will attempt to use
        matplotlib animations for a graphical output [default: False].
    style  : str, optional
        TQDM style (default, neon, modern, retro, compact, minimalistic). Set `default` for use normal tqdm (`tqdm.$tqdm_module.tqdm`)

    Returns
    -------
    TQDM iterable object (`tqdm.$tqdm_module.tqdm`)
    """
    ...

@overload
def trange(
    start: int,
    stop: int,
    step: int | None = ...,
    *,
    desc: str | None = ...,
    total: float | None = ...,
    leave: bool | None = ...,
    file: SupportsWrite[str] | None = ...,
    ncols: int | None = ...,
    mininterval: float = ...,
    maxinterval: float = ...,
    miniters: float | None = ...,
    ascii: bool | str | None = ...,
    disable: bool | None = ...,
    unit: str = ...,
    unit_scale: bool | float = ...,
    dynamic_ncols: bool = ...,
    smoothing: float = ...,
    bar_format: str | None = ...,
    initial: float = ...,
    position: int | None = ...,
    postfix: Mapping[str, object] | str | None = ...,
    unit_divisor: float = ...,
    write_bytes: bool | None = ...,
    lock_args: tuple[bool | None, float | None] | tuple[bool | None] | None = ...,
    nrows: int | None = ...,
    colour: str | None = ...,
    delay: float | None = ...,
    style: STYLE_T = "default",
) -> _tqdm[int]:
    """Shortcut for tqdm(range(*args), **kwargs).
    :returns : TQDM iterable object (`tqdm.$tqdm_module.tqdm`)"""
    ...

@overload
def trange(
    stop: int,
    *,
    desc: str | None = ...,
    total: float | None = ...,
    leave: bool | None = ...,
    file: SupportsWrite[str] | None = ...,
    ncols: int | None = ...,
    mininterval: float = ...,
    maxinterval: float = ...,
    miniters: float | None = ...,
    ascii: bool | str | None = ...,
    disable: bool | None = ...,
    unit: str = ...,
    unit_scale: bool | float = ...,
    dynamic_ncols: bool = ...,
    smoothing: float = ...,
    bar_format: str | None = ...,
    initial: float = ...,
    position: int | None = ...,
    postfix: Mapping[str, object] | str | None = ...,
    unit_divisor: float = ...,
    write_bytes: bool | None = ...,
    lock_args: tuple[bool | None, float | None] | tuple[bool | None] | None = ...,
    nrows: int | None = ...,
    colour: str | None = ...,
    delay: float | None = ...,
    style: STYLE_T = "default",
) -> _tqdm[int]:
    """Shortcut for tqdm(range(*args), **kwargs).
    :returns : TQDM iterable object (`tqdm.$tqdm_module.tqdm`)
    """
    ...
