from django.utils.translation import gettext_lazy
from weblate.checks.base import TargetCheck
import re

PLACEHOLDER_PATTERN = re.compile(r'</?\d+/?>')

class WuchaleElementPlaceholders(TargetCheck):
    check_id = "wuchale_element_placeholders"
    name = gettext_lazy("Element placeholders mismatch")
    description = gettext_lazy("The translated message does not contain the same element placeholders (<0>, <0/>, </0>, <1>, etc.) as the source message")

    def check_single(self, source, target, unit):
        return not all(
            placeholder in target 
            for placeholder in PLACEHOLDER_PATTERN.findall(source)
        )
