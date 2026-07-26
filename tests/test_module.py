from pathlib import Path

from cyberdeck.modules import CYBERDECK_MODULE_API, ModuleContext

from cyberdeck_module_system_status import create_module


def test_reference_module_manifest_and_diagnostics() -> None:
    notices: list[tuple[str, str, str]] = []
    context = ModuleContext(
        "system-status",
        Path("data/system-status"),
        Path("config/system-status"),
        lambda message, title, severity: notices.append((message, title, severity)),
        lambda _text: None,
        {},
    )
    module = create_module(context)
    view = module.build()
    assert module.manifest.id == "system-status"
    assert module.manifest.api_version == CYBERDECK_MODULE_API
    assert module.manifest.version == "0.1.1"
    assert module.manifest.requires_cyberdeck == ">=0.2,<0.4"
    assert "DATA.......... data/system-status" in str(view.content)
    module.commands()[0].handler([])
    assert notices[0][0] == "Diagnostics refreshed"
