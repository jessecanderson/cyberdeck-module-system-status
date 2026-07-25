from __future__ import annotations

import platform
from importlib.metadata import PackageNotFoundError, version

from cyberdeck.modules import DeckCommand, DeckModule, ModuleContext, ModuleManifest
from textual.widgets import Static


class SystemStatusModule(DeckModule):
    manifest = ModuleManifest(
        id="system-status",
        title="SYSTEM STATUS // 診断",
        description="Reference module and local runtime diagnostics",
        version="0.1.0",
        requires_cyberdeck=">=0.2,<0.3",
        author="Jesse Anderson",
        source="external",
        capabilities=("ui", "storage", "notifications"),
    )

    def __init__(self, context: ModuleContext) -> None:
        self.context = context
        self.view: Static | None = None

    def build(self) -> Static:
        self.view = Static(self._diagnostics())
        return self.view

    def commands(self) -> tuple[DeckCommand, ...]:
        return (DeckCommand("/status", "refresh system diagnostics", self._refresh),)

    async def handle_prompt(self, text: str) -> None:
        if text.casefold() in {"refresh", "status"}:
            self._refresh([])
            return
        self.context.notify(
            "Type refresh or run /status to update diagnostics.",
            self.manifest.title,
            "information",
        )

    def _refresh(self, _args: list[str]) -> None:
        if self.view is not None:
            self.view.update(self._diagnostics())
        self.context.notify("Diagnostics refreshed", self.manifest.title, "information")

    def _diagnostics(self) -> str:
        try:
            cyberdeck_version = version("cyberdeck-tui")
        except PackageNotFoundError:
            cyberdeck_version = "development"
        return "\n".join(
            (
                "OPEN DECK SYSTEMS // MODULE DIAGNOSTICS",
                "診断システム // ONLINE",
                "",
                f"CYBERDECK..... {cyberdeck_version}",
                f"MODULE........ {self.manifest.version}",
                f"PYTHON........ {platform.python_version()}",
                f"PLATFORM...... {platform.system()} {platform.release()}",
                f"ARCH.......... {platform.machine()}",
                f"DATA.......... {self.context.data_directory}",
                f"CONFIG........ {self.context.config_directory}",
                "",
                "Run /status or enter refresh to rescan.",
            )
        )


def create_module(context: ModuleContext) -> DeckModule:
    return SystemStatusModule(context)
