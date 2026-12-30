# MCUB-fork

Цель — [hairpin01/MCUB-fork](https://github.com/hairpin01/MCUB-fork/tree/54d83994a2b04b5955ff8b6eaef38cf42dbf2141). Смотри doc/examples/echo_module.py, core/lib/loader/module_base.py и core/modules/loader.py. У форка есть слой совместимости Hikka, но новый модуль по умолчанию использует собственный API MCUB.

Импортируй ModuleBase и command из core.lib.loader.module_base, Event из core.lib.types. Класс содержит name, version, author, description по языкам, dependencies и strings. Не приписывай авторство чужому аккаунту. В @command задай имя без префикса, doc_ru и doc_en. Обработчик async def cmd_name(self, event: Event) читает event.text, редактирует сообщение через await event.edit(text). Вызов self.strings("key", count=n) подставляет параметры, self.strings["key"] возвращает строку. Ключи и параметры должны совпадать во всех переводах.

Настройки объявляй через ModuleConfig и ConfigValue из core.lib.loader.module_config. В echo_module.py показаны валидаторы Boolean, Integer, String и доступ self.config["prefix"]. Для расширений используй примеры doc/examples/ в том же коммите. Сверяй API с установленным форком.

В «Избранном» ответь на документ .py командой .iload (алиасы .im, .loadmod, .lm). Учитывай заданный префикс. Пример проверки — .wordcount один два → Слов: 2 при русском языке.
