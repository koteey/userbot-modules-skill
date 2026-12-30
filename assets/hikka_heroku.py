"""Общий минимум для Heroku и Hikka."""
from .. import loader, utils


@loader.tds
class WordCountMod(loader.Module):
    """Считает слова в тексте после команды."""
    strings = {"name": "WordCount"}

    @loader.command()
    async def wordcount(self, message):
        """<текст> — посчитать слова"""
        parts = (message.raw_text or "").split(maxsplit=1)
        result = f"Слов: {len(parts[1].split())}" if len(parts) > 1 else "Укажи текст после команды"
        await utils.answer(message, result)
