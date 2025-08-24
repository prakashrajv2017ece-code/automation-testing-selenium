import pytest

def pytest_runtest_makereport(item, call):
    """This hook logs failures but doesn't stop execution."""
    if call.when == "call":
        if call.excinfo is not None:
            # Log the failure instead of breaking everything
            item.user_properties.append(("failure_reason", str(call.excinfo.value)))

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """Generate a single HTML report."""
    if not config.option.htmlpath:
        config.option.htmlpath = "report.html"
