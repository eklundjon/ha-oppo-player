"""HA test helpers from whichever test package this job installed.

"HA latest" installs pytest-homeassistant (2026.12 onwards). The minimum job
installs pytest-homeassistant-custom-component, which stopped at HA 2026.10.
find_spec rather than try/except ImportError, so a real import error inside
pytest-homeassistant fails loudly instead of falling back to the old package.
"""

from importlib.util import find_spec

if find_spec("pytest_homeassistant") is not None:
    from pytest_homeassistant.common import MockConfigEntry
else:
    from pytest_homeassistant_custom_component.common import MockConfigEntry

__all__ = ["MockConfigEntry"]
