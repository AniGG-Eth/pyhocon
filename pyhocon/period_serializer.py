from datetime import timedelta
try:
    from dateutil.relativedelta import relativedelta
except Exception:
    relativedelta = None

def is_timedelta_like(config):
    pass

def timedelta_to_hocon(config):
    """:type config: timedelta|relativedelta"""
    pass

def relative_delta_to_timedelta(relative_delta):
    """:type relative_delta: relativedelta"""
    pass

def timedelta_to_str(config):
    pass
