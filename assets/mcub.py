from core.lib.loader.module_base import ModuleBase, command
from core.lib.types import Event


class WordCountModule(ModuleBase):
    name = "WordCount"
    version = "1.0.0"
    author = "WordCount"
    description = {"ru": "Подсчёт слов", "en": "Word count"}
    dependencies = []
    strings = {
        "ru": {"usage": "Укажи текст после команды", "total": "Слов: {count}"},
        "en": {"usage": "Provide text after the command", "total": "Words: {count}"},
    }

    @command("wordcount", doc_ru="<текст> — посчитать слова", doc_en="<text> Count words")
    async def cmd_wordcount(self, event: Event):
        parts = (event.text or "").split(maxsplit=1)
        if len(parts) < 2:
            await event.edit(self.strings["usage"])
            return
        await event.edit(self.strings("total", count=len(parts[1].split())))
