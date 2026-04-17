from collections import OrderedDict
from pyparsing import col, lineno
import re
import copy
from pyhocon.exceptions import ConfigException, ConfigWrongTypeException, ConfigMissingException

class UndefinedKey(object):
    pass

class NonExistentKey(object):
    pass

class NoneValue(object):
    pass

class ConfigTree(OrderedDict):
    KEY_SEP = '.'

    def __init__(self, *args, **kwds):
        self.root = kwds.pop('root') if 'root' in kwds else False
        if self.root:
            self.history = {}
        super(ConfigTree, self).__init__(*args, **kwds)
        for (key, value) in self.items():
            if isinstance(value, ConfigValues):
                value.parent = self
                value.index = key

    @staticmethod
    def merge_configs(a, b, copy_trees=False):
        """Merge config b into a

        :param a: target config
        :type a: ConfigTree
        :param b: source config
        :type b: ConfigTree
        :return: merged config a
        """
        pass

    def resolve(self, other):
        """Merge config b into a
        :param self: target config
        :type self: ConfigTree
        :param other: providing config
        :type other: ConfigTree
        :return: resolved config
        """
        pass

    def _put(self, key_path, value, append=False):
        pass

    def _push_history(self, key, value):
        pass

    def _get(self, key_path, key_index=0, default=UndefinedKey):
        pass

    @staticmethod
    def parse_key(string):
        """
        Split a key into path elements:
        - a.b.c => a, b, c
        - a."b.c" => a, QuotedKey("b.c") if . is any of the special characters: $}[]:=+#`^?!@*&.
        - "a" => a
        - a.b."c" => a, b, c (special case)
        :param str:
        :return:
        """
        pass

    def put(self, key, value, append=False):
        """Put a value in the tree (dot separated)

        :param key: key to use (dot separated). E.g., a.b.c
        :type key: str
        :param value: value to put
        """
        pass

    def get(self, key, default=UndefinedKey):
        """Get a value from the tree

        :param key: key to use (dot separated). E.g., a.b.c
        :type key: str
        :param default: default value if key not found
        :type default: object
        :return: value in the tree located at key
        """
        pass

    def get_string(self, key, default=UndefinedKey):
        """Return string representation of value found at key

        :param key: key to use (dot separated). E.g., a.b.c
        :type key: str
        :param default: default value if key not found
        :type default: str
        :return: string value
        :type return: str
        """
        pass

    def pop(self, key, default=UndefinedKey):
        """Remove specified key and return the corresponding value.
        If key is not found, default is returned if given, otherwise ConfigMissingException is raised

        This method assumes the user wants to remove the last value in the chain so it parses via parse_key
        and pops the last value out of the dict.

        :param key: key to use (dot separated). E.g., a.b.c
        :type key: str
        :param default: default value if key not found
        :type default: object
        :param default: default value if key not found
        :return: value in the tree located at key
        """
        pass

    def get_int(self, key, default=UndefinedKey):
        """Return int representation of value found at key

        :param key: key to use (dot separated). E.g., a.b.c
        :type key: str
        :param default: default value if key not found
        :type default: int
        :return: int value
        :type return: int
        """
        pass

    def get_float(self, key, default=UndefinedKey):
        """Return float representation of value found at key

        :param key: key to use (dot separated). E.g., a.b.c
        :type key: str
        :param default: default value if key not found
        :type default: float
        :return: float value
        :type return: float
        """
        pass

    def get_bool(self, key, default=UndefinedKey):
        """Return boolean representation of value found at key

        :param key: key to use (dot separated). E.g., a.b.c
        :type key: str
        :param default: default value if key not found
        :type default: bool
        :return: boolean value
        :type return: bool
        """
        pass

    def get_list(self, key, default=UndefinedKey):
        """Return list representation of value found at key

        :param key: key to use (dot separated). E.g., a.b.c
        :type key: str
        :param default: default value if key not found
        :type default: list
        :return: list value
        :type return: list
        """
        pass

    def get_config(self, key, default=UndefinedKey):
        """Return tree config representation of value found at key

        :param key: key to use (dot separated). E.g., a.b.c
        :type key: str
        :param default: default value if key not found
        :type default: config
        :return: config value
        :type return: ConfigTree
        """
        pass

    def __getitem__(self, item):
        val = self.get(item)
        if val is UndefinedKey:
            raise KeyError(item)
        return val
    try:
        from collections import _OrderedDictItemsView
    except ImportError:
        pass
    else:

        def items(self):
            pass

    def __getattr__(self, item):
        val = self.get(item, NonExistentKey)
        if val is NonExistentKey:
            return super(ConfigTree, self).__getattr__(item)
        return val

    def __contains__(self, item):
        return self._get(self.parse_key(item), default=NoneValue) is not NoneValue

    def with_fallback(self, config, resolve=True):
        """
        return a new config with fallback on config
        :param config: config or filename of the config to fallback on
        :param resolve: resolve substitutions
        :return: new config with fallback on config
        """
        pass

    def as_plain_ordered_dict(self):
        """return a deep copy of this config as a plain OrderedDict

        The config tree should be fully resolved.

        This is useful to get an object with no special semantics such as path expansion for the keys.
        In particular this means that keys that contain dots are not surrounded with '"' in the plain OrderedDict.

        :return: this config as an OrderedDict
        :type return: OrderedDict
        """
        pass

class ConfigList(list):

    def __init__(self, iterable=[]):
        new_list = list(iterable)
        super(ConfigList, self).__init__(new_list)
        for (index, value) in enumerate(new_list):
            if isinstance(value, ConfigValues):
                value.parent = self
                value.key = index

class ConfigInclude(object):

    def __init__(self, tokens):
        self.tokens = tokens

class ConfigValues(object):

    def __init__(self, tokens, instring, loc):
        self.tokens = tokens
        self.parent = None
        self.key = None
        self._instring = instring
        self._loc = loc
        self.overridden_value = None
        self.recompute()

    def recompute(self):
        pass

    def has_substitution(self):
        pass

    def get_substitutions(self):
        pass

    def transform(self):
        pass

    def put(self, index, value):
        pass

    def __repr__(self):
        return '[ConfigValues: ' + ','.join((str(o) for o in self.tokens)) + ']'

class ConfigSubstitution(object):

    def __init__(self, variable, optional, ws, instring, loc):
        self.variable = variable
        self.optional = optional
        self.ws = ws
        self.index = None
        self.parent = None
        self.instring = instring
        self.loc = loc

    def raw_str(self):
        pass

    def __repr__(self):
        return '[ConfigSubstitution: ' + self.variable + ']'

class ConfigUnquotedString(str):

    def __new__(cls, value):
        return super(ConfigUnquotedString, cls).__new__(cls, value)

class ConfigQuotedString(object):

    def __init__(self, value, ws, instring, loc):
        self.value = value
        self.ws = ws
        self.instring = instring
        self.loc = loc

    def __repr__(self):
        return '[ConfigQuotedString: ' + self.value + ']'
