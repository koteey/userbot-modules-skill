import os
from pyrogram import Client
from command import fox_command, fox_sudo, get_text, who_message

filename = os.path.basename(__file__)
Module_Name = "WordCount"
LANGUAGES = {
    "ru": {"usage": "Укажи текст после команды", "total": "Слов: {count}"},
    "en": {"usage": "Provide text after the command", "total": "Words: {count}"},
    "ua": {"usage": "Вкажи текст після команди", "total": "Слів: {count}"},
}


@Client.on_message(fox_command("wordcount", Module_Name, filename, "<текст>") & fox_sudo())
async def wordcount(client, message):
    parts = (message.text or "").split(maxsplit=1)
    target = await who_message(client, message)
    key = "total" if len(parts) > 1 else "usage"
    text = get_text(Module_Name, key, LANGUAGES=LANGUAGES)
    await target.edit(text.format(count=len(parts[1].split()) if len(parts) > 1 else 0))
