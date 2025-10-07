from django.utils.translation import gettext_lazy
from pathlib import Path
from typing import ClassVar
from weblate.addons.events import AddonEvent
from weblate.addons.scripts import BaseScriptAddon
from subprocess import run

here = Path(__file__).parent

run(["ls", "-l", str(here/"header_sort_script.py")])
run(["chmod", "+x", str(here/"header_sort_script.py")])


class WuchaleHeaderSort(BaseScriptAddon):
    events: ClassVar[set[AddonEvent]] = {
        AddonEvent.EVENT_PRE_COMMIT,
    }

    name = "wuchale.header_sort"
    verbose = gettext_lazy("Re-order header entries before committing to be consistent with Wuchale's order")
    description = gettext_lazy("Ensure header entries order consistency with Wuchale's")

    script = str(here / "header_sort_script.py")

    add_file = "src/locales/{{ language_code }}.po"
