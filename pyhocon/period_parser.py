import itertools
from datetime import timedelta
from pyparsing import Word, ZeroOrMore, alphanums, Or, nums, WordEnd, Combine, Literal
period_type_map = {'nanoseconds': ['ns', 'nano', 'nanos', 'nanosecond', 'nanoseconds'], 'microseconds': ['us', 'micro', 'micros', 'microsecond', 'microseconds'], 'milliseconds': ['ms', 'milli', 'millis', 'millisecond', 'milliseconds'], 'seconds': ['s', 'second', 'seconds'], 'minutes': ['m', 'minute', 'minutes'], 'hours': ['h', 'hour', 'hours'], 'weeks': ['w', 'week', 'weeks'], 'days': ['d', 'day', 'days']}
optional_period_type_map = {'months': ['mo', 'month', 'months'], 'years': ['y', 'year', 'years']}
try:
    from dateutil.relativedelta import relativedelta as period_impl
    if period_impl is not None:
        period_type_map.update(optional_period_type_map)
except ImportError:
    period_impl = timedelta

def convert_period(tokens):
    pass

def period(period_value, period_unit):
    pass

def get_period_expr():
    pass

def parse_period(content):
    pass
