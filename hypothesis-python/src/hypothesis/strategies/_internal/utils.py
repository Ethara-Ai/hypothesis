# This file is part of Hypothesis, which may be found at
# https://github.com/HypothesisWorks/hypothesis/
#
# Copyright the Hypothesis Authors.
# Individual contributors are listed in AUTHORS.rst and the git log.
#
# This Source Code Form is subject to the terms of the Mozilla Public License,
# v. 2.0. If a copy of the MPL was not distributed with this file, You can
# obtain one at https://mozilla.org/MPL/2.0/.

import dataclasses
import sys
from collections.abc import Callable
from functools import partial
from typing import Literal, TypeAlias, TypeVar
from weakref import WeakValueDictionary

from hypothesis.errors import InvalidArgument
from hypothesis.internal.cache import LRUReusedCache
from hypothesis.internal.floats import clamp, float_to_int
from hypothesis.internal.reflection import proxies
from hypothesis.vendor.pretty import pretty

T = TypeVar("T")
ValueKey: TypeAlias = tuple[type, object]
# (fn, args, kwargs)
StrategyCacheKey: TypeAlias = tuple[
    object, tuple[ValueKey, ...], frozenset[tuple[str, ValueKey]]
]

_all_strategies: WeakValueDictionary[str, Callable] = WeakValueDictionary()
# note: LRUReusedCache is already thread-local internally
_STRATEGY_CACHE = LRUReusedCache[StrategyCacheKey, object](1024)








def defines_strategy(
    *,
    force_reusable_values: bool = False,
    eager: bool | Literal["try"] = False,
) -> Callable[[T], T]:
    """
    Each standard strategy function provided to users by Hypothesis should be
    decorated with @defines_strategy. This registers the strategy with _all_strategies,
    which is used in our own test suite to check that e.g. we document all strategies
    in sphinx.

    If you're reading this and are the author of a third-party strategy library:
    don't worry, third-party strategies don't need to be decorated with
    @defines_strategy. This function is internal to Hypothesis and not intended
    for outside use.

    Parameters
    ----------
    force_reusable_values : bool
        If ``True``, strategies returned from the strategy function will have
        ``.has_reusable_values == True`` set, even if it uses maps/filters or
        non-reusable strategies internally. This tells our numpy/pandas strategies
        that they can implicitly use such strategies as background values.
    eager : bool | "try"
        If ``True``, strategies returned by the strategy function are returned
        as-is, and not wrapped in LazyStrategy.

        If "try", we first attempt to call the strategy function and return the
        resulting strategy. If this throws an exception, we treat it the same as
        ``eager = False``, by returning the strategy function wrapped in a
        LazyStrategy.
    """
    pass




def to_jsonable(obj: object, *, avoid_realization: bool) -> object:
    """Recursively convert an object to json-encodable form.

    This is not intended to round-trip, but rather provide an analysis-ready
    format for observability.  To avoid side affects, we pretty-print all but
    known types.
    """
    pass
