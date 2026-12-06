from collections.abc import Callable

import egui
from talon.egui import Window


class Editor:
    def __init__(self) -> None:
        self.text = egui.Mutable('')
        self.window = Window()
        self.window.focusable = True
        self.on_approve: Callable[[str], None] | None = None
        self.window.set_content(self.draw)

    def show(
        self,
        title: str,
        on_approve: Callable[[str], None],
        text: str = '',
    ) -> None:
        self.text.set(text)
        self.on_approve = on_approve
        self.window.title = title
        self.window.show()
        self.window.focus()

    async def draw(self, ui: egui.Ui) -> None:
        ui.add(egui.TextEdit.multiline(self.text).desired_rows(8).desired_width(560.0))

        async with ui.horizontal() as row:
            if row.button('Send').clicked():
                callback = self.on_approve

                if callback is not None:
                    text = self.text.get()
                    self.window.hide()
                    callback(text)

            if row.button('Cancel').clicked():
                self.window.hide()
