import json
import re
import sys
from pyhocon import ConfigFactory
from pyhocon.config_tree import ConfigQuotedString
from pyhocon.config_tree import ConfigSubstitution
from pyhocon.config_tree import ConfigTree
from pyhocon.config_tree import ConfigValues
from pyhocon.config_tree import NoneValue
from pyhocon.period_serializer import timedelta_to_str, is_timedelta_like, timedelta_to_hocon
try:
    from dateutil.relativedelta import relativedelta
except Exception:
    relativedelta = None

class HOCONConverter(object):

    @classmethod
    def to_json(cls, config, compact=False, indent=2, level=0):
        """Convert HOCON input into a JSON output

        :return: JSON string representation
        :type return: str
        """
        pass

    @classmethod
    def to_hocon(cls, config, compact=False, indent=2, level=0):
        """Convert HOCON input into a HOCON output

        :return: JSON string representation
        :type return: str
        """
        pass

    @classmethod
    def to_yaml(cls, config, compact=False, indent=2, level=0):
        """Convert HOCON input into a YAML output

        :return: YAML string representation
        :type return: str
        """
        pass

    @classmethod
    def to_properties(cls, config, compact=False, indent=2, key_stack=None):
        """Convert HOCON input into a .properties output

        :return: .properties string representation
        :type return: str
        :return:
        """
        pass

    @classmethod
    def convert(cls, config, output_format='json', indent=2, compact=False):
        pass

    @classmethod
    def convert_from_file(cls, input_file=None, output_file=None, output_format='json', indent=2, compact=False):
        """Convert to json, properties or yaml

        :param input_file: input file, if not specified stdin
        :param output_file: output file, if not specified stdout
        :param output_format: json, properties or yaml
        :return: json, properties or yaml string representation
        """
        pass

    @classmethod
    def _escape_match(cls, match):
        pass

    @classmethod
    def _escape_string(cls, string):
        pass
