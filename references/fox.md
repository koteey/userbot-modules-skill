# FoxUserbot

Цель — [Fox-Userbot/FoxUserbot](https://github.com/Fox-Userbot/FoxUserbot/tree/ff660ad017203ebeceaa43e6790e16ba5d8c8b4c). Смотри command.py, modules/loaded/example_edit.py и modules/core/plugin_loader.py. У других форков проверь пути импортов и регистрацию.

Это обработчики Pyrogram на уровне модуля. filename = os.path.basename(__file__), Module_Name — имя в помощи. Декоратор Client.on_message принимает комбинацию fox_command("name", Module_Name, filename, "<аргументы>") & fox_sudo(). Имя без префикса, префикс подставляет клиент. fox_command также регистрирует помощь. fox_sudo зависит от записанных разрешений, не считай его гарантией доступа только владельцу. Для действий с приватными данными проверь владельца отдельно.

В async def handler(client, message) сохрани аргументы до await who_message(client, message). Для чужой команды помощник может вернуть другое сообщение. Редактируй возвращённый объект через await target.edit(text). get_text(Module_Name, key, LANGUAGES=LANGUAGES) выбирает язык, нужен словарь en для запасного варианта. Добавь ru и при необходимости ua. Форматируй параметры ровно один раз.

Положи проверенный файл с простым именем вроде wordcount.py в modules/loaded/ установленного клиента и перезапусти клиент с загрузкой внешних модулей. Загрузчик пропускает имена с начальным подчёркиванием. Проверь команду с настроенным префиксом от разрешённого пользователя. Для русского языка .wordcount один два → Слов: 2.
