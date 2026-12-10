
import pytest

from hooks.no_secret import SECRETS_REGEX


@pytest.mark.parametrize(
    "line, warning_expected",
    [
        ('pass="abc123"', True),  # not-a-secret
        ('pass=\'abc123\'', True),  # not-a-secret
        ('password = "abc123";', True),  # not-a-secret
        ('pwd="abc123"', True),  # not-a-secret
        ('#define WIFI_PASS   "abc123"', True),  # not-a-secret
        ('pass="abc123"  # not-a-secret', False),  # not-a-secret
        ('pass="abc123"  # comment before not-a-secret', False),  # not-a-secret
        ('pass="abc123"  # not-a-secret comment after', False),  # not-a-secret
        ('pass=\'abc123\'  # not-a-secret', False),  # not-a-secret
        ('password = "abc123";  // not-a-secret', False),  # not-a-secret
        ('password = "abc123";  // comment before not-a-secret', False),  # not-a-secret
        ('pwd="abc123"  # not-a-secret', False),  # not-a-secret
        ('#define WIFI_PASS   "abc123"  # not-a-secret', False),  # not-a-secret
    ],
)
def test_regex(line: str, warning_expected: bool):
    assert (SECRETS_REGEX.search(line) is not None) is warning_expected
