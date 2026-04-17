import codecs
import contextlib
import copy
import logging
import os
import re
import socket
import sys
import pyparsing
from pyparsing import Forward, Group, Keyword, Literal, Optional, ParserElement, ParseSyntaxException, QuotedString, Regex, SkipTo, StringEnd, Suppress, TokenConverter, Word, ZeroOrMore, alphanums, alphas8bit, col, lineno, replace_with
from pyhocon.period_parser import get_period_expr
if sys.version_info >= (3, 8):

    def fixed_get_attr(self, item):
        pass
    pyparsing.ParseResults.__getattr__ = fixed_get_attr
from pyhocon.config_tree import ConfigInclude, ConfigList, ConfigQuotedString, ConfigSubstitution, ConfigTree, ConfigUnquotedString, ConfigValues, NoneValue
from pyhocon.exceptions import ConfigException, ConfigMissingException, ConfigSubstitutionException
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from glob import glob
import importlib.util

def find_package_dirs(name):
    pass
logger = logging.getLogger(__name__)

class DEFAULT_SUBSTITUTION(object):
    pass

class MANDATORY_SUBSTITUTION(object):
    pass

class NO_SUBSTITUTION(object):
    pass

class STR_SUBSTITUTION(object):
    pass
U_KEY_SEP = '.'
U_KEY_FMT = '"{0}"'

class ConfigFactory(object):

    @classmethod
    def parse_file(cls, filename, encoding='utf-8', required=True, resolve=True, unresolved_value=DEFAULT_SUBSTITUTION):
        """Parse file

        :param filename: filename
        :type filename: str
        :param encoding: file encoding
        :type encoding: str
        :param required: If true, raises an exception if can't load file
        :type required: boolean
        :param resolve: if true, resolve substitutions
        :type resolve: boolean
        :param unresolved_value: assigned value to unresolved substitution.
        If overridden with a default value, it will replace all unresolved values by the default value.
        If it is set to pyhocon.STR_SUBSTITUTION then it will replace the value by its substitution expression (e.g., ${x})
        :type unresolved_value: class
        :return: Config object or []
        :type return: Config or list
        """
        pass

    @classmethod
    def parse_URL(cls, url, timeout=None, resolve=True, required=False, unresolved_value=DEFAULT_SUBSTITUTION):
        """Parse URL

        :param url: url to parse
        :type url: str
        :param resolve: if true, resolve substitutions
        :type resolve: boolean
        :param unresolved_value: assigned value to unresolved substitution.
        If overridden with a default value, it will replace all unresolved values by the default value.
        If it is set to pyhocon.STR_SUBSTITUTION then it will replace the value by its substitution expression (e.g., ${x})
        :type unresolved_value: class
        :return: Config object or []
        :type return: Config or list
        """
        pass

    @classmethod
    def parse_string(cls, content, basedir=None, resolve=True, unresolved_value=DEFAULT_SUBSTITUTION):
        """Parse string

        :param content: content to parse
        :type content: str
        :param resolve: if true, resolve substitutions
        :type resolve: boolean
        :param unresolved_value: assigned value to unresolved substitution.
        If overridden with a default value, it will replace all unresolved values by the default value.
        If it is set to pyhocon.STR_SUBSTITUTION then it will replace the value by its substitution expression (e.g., ${x})
        :type unresolved_value: class
        :return: Config object
        :type return: Config
        """
        pass

    @classmethod
    def from_dict(cls, dictionary, root=False):
        """Convert dictionary (and ordered dictionary) into a ConfigTree
        :param dictionary: dictionary to convert
        :type dictionary: dict
        :return: Config object
        :type return: Config
        """
        pass

class ConfigParser(object):
    """
    Parse HOCON files: https://github.com/typesafehub/config/blob/master/HOCON.md
    """
    REPLACEMENTS = {'\\\\': '\\', '\\\n': '\n', '\\n': '\n', '\\r': '\r', '\\t': '\t', '\\=': '=', '\\#': '#', '\\!': '!', '\\"': '"'}

    @classmethod
    def parse(cls, content, basedir=None, resolve=True, unresolved_value=DEFAULT_SUBSTITUTION):
        """parse a HOCON content

        :param content: HOCON content to parse
        :type content: str
        :param resolve: if true, resolve substitutions
        :type resolve: boolean
        :param unresolved_value: assigned value to unresolved substitution.
        If overridden with a default value, it will replace all unresolved values by the default value.
        If it is set to pyhocon.STR_SUBSTITUTION then it will replace the value by its substitution expression (e.g., ${x})
        :type unresolved_value: boolean
        :return: a ConfigTree or a list
        """
        pass

    @classmethod
    def _resolve_variable(cls, config, substitution):
        """
        :param config:
        :param substitution:
        :return: (is_resolved, resolved_variable)
        """
        pass

    @classmethod
    def _fixup_self_references(cls, config, accept_unresolved=False):
        pass

    @classmethod
    def _find_substitutions(cls, item):
        """Convert HOCON input into a JSON output

        :return: JSON string representation
        :type return: str
        """
        pass

    @classmethod
    def _do_substitute(cls, substitution, resolved_value, is_optional_resolved=True):
        pass

    @classmethod
    def _final_fixup(cls, item):
        pass

    @classmethod
    def unresolve_substitutions_to_value(cls, config, unresolved_value=STR_SUBSTITUTION):
        pass

    @classmethod
    def resolve_substitutions(cls, config, accept_unresolved=False):
        pass

    @classmethod
    def resolve_package_path(cls, package_path):
        """
        Resolve the path to a file inside a Python package. Expected format: "PACKAGE:PATH"

        Example: "my_package:foo/bar.conf" will resolve file 'bar.conf' in folder 'foo'
        inside package 'my_package', which could result in a path like
        '/path/to/.venv/lib/python3.7/site-packages/my_package/foo/bar.conf'

        :param package_path: the package path, formatted as "PACKAGE:PATH"
        :return: the absolute path to the specified file inside the specified package
        """
        pass

class ListParser(TokenConverter):
    """Parse a list [elt1, etl2, ...]
    """

    def __init__(self, expr=None):
        super(ListParser, self).__init__(expr)
        self.saveAsList = True

    def postParse(self, instring, loc, token_list):
        """Create a list from the tokens

        :param instring:
        :param loc:
        :param token_list:
        :return:
        """
        pass

class ConcatenatedValueParser(TokenConverter):

    def __init__(self, expr=None):
        super(ConcatenatedValueParser, self).__init__(expr)
        self.parent = None
        self.key = None

    def postParse(self, instring, loc, token_list):
        pass

class ConfigTreeParser(TokenConverter):
    """
    Parse a config tree from tokens
    """

    def __init__(self, expr=None, root=False):
        super(ConfigTreeParser, self).__init__(expr)
        self.root = root
        self.saveAsList = True

    def postParse(self, instring, loc, token_list):
        """Create ConfigTree from tokens

        :param instring:
        :param loc:
        :param token_list:
        :return:
        """
        pass
