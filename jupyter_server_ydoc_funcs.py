"""مولّد تلقائياً — مكتبة jupyter_server_ydoc لـ APL.

مكتبة jupyter_server_ydoc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_server_ydoc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_SERVER_YDOC_FUNCS = {
    "جوبيتير_سيرفير_يدوك_اب_Y_دوك_يكستينسيون": "jupyter_server_ydoc.app.YDocExtension",
    "جوبيتير_سيرفير_يدوك_اب_Y_دوك_يكستينسيون_إيقاف_يكستينسيون": "jupyter_server_ydoc.app.YDocExtension.stop_extension",
    "جوبيتير_سيرفير_يدوك_اب_Y_دوك_يكستينسيون_جلب_دوكومينت": "jupyter_server_ydoc.app.YDocExtension.get_document",
    "جوبيتير_سيرفير_يدوك_اب_Y_دوك_يكستينسيون_ينيتياليز": "jupyter_server_ydoc.app.YDocExtension.initialize",
    "جوبيتير_سيرفير_يدوك_اب_Y_دوك_يكستينسيون_ينيتياليز_سيتينجس": "jupyter_server_ydoc.app.YDocExtension.initialize_settings",
    "جوبيتير_سيرفير_يدوك_اب_Y_دوك_يكستينسيون_ينيتياليز_هاندليرس": "jupyter_server_ydoc.app.YDocExtension.initialize_handlers",
    "جوبيتير_سيرفير_يدوك_بيتيست_بلوجين_رتك_إنشاء_SQ_ليت_ستور_فاكتوري": "jupyter_server_ydoc.pytest_plugin.rtc_create_SQLite_store_factory",
    "جوبيتير_سيرفير_يدوك_تيست_وتيلس_فاك_كونتينتس_ماناجير": "jupyter_server_ydoc.test_utils.FakeContentsManager",
    "جوبيتير_سيرفير_يدوك_تيست_وتيلس_فاك_كونتينتس_ماناجير_جلب": "jupyter_server_ydoc.test_utils.FakeContentsManager.get",
    "جوبيتير_سيرفير_يدوك_تيست_وتيلس_فاك_كونتينتس_ماناجير_ساف": "jupyter_server_ydoc.test_utils.FakeContentsManager.save",
    "جوبيتير_سيرفير_يدوك_تيست_وتيلس_فاك_كونتينتس_ماناجير_ساف_كونتينت": "jupyter_server_ydoc.test_utils.FakeContentsManager.save_content",
    "جوبيتير_سيرفير_يدوك_تيست_وتيلس_فاك_ملف_ID_ماناجير": "jupyter_server_ydoc.test_utils.FakeFileIDManager",
    "جوبيتير_سيرفير_يدوك_تيست_وتيلس_فاك_ملف_ID_ماناجير_جلب_مسار": "jupyter_server_ydoc.test_utils.FakeFileIDManager.get_path",
    "جوبيتير_سيرفير_يدوك_تيست_وتيلس_فاك_ملف_ID_ماناجير_موف": "jupyter_server_ydoc.test_utils.FakeFileIDManager.move",
    "جوبيتير_سيرفير_يدوك_تيست_وتيلس_فاك_يفينت_لوجير": "jupyter_server_ydoc.test_utils.FakeEventLogger",
    "جوبيتير_سيرفير_يدوك_تيست_وتيلس_فاك_يفينت_لوجير_يميت": "jupyter_server_ydoc.test_utils.FakeEventLogger.emit",
    "جوبيتير_سيرفير_يدوك_رومس_ترانسينت_روم": "jupyter_server_ydoc.rooms.TransientRoom",
    "جوبيتير_سيرفير_يدوك_رومس_ترانسينت_روم_إيقاف": "jupyter_server_ydoc.rooms.TransientRoom.stop",
    "جوبيتير_سيرفير_يدوك_رومس_دوكومينت_روم": "jupyter_server_ydoc.rooms.DocumentRoom",
    "جوبيتير_سيرفير_يدوك_رومس_دوكومينت_روم_إنشاء_تاسك": "jupyter_server_ydoc.rooms.DocumentRoom.create_task",
    "جوبيتير_سيرفير_يدوك_رومس_دوكومينت_روم_إيقاف": "jupyter_server_ydoc.rooms.DocumentRoom.stop",
    "جوبيتير_سيرفير_يدوك_رومس_دوكومينت_روم_ينيتياليز": "jupyter_server_ydoc.rooms.DocumentRoom.initialize",
    "جوبيتير_سيرفير_يدوك_ستوريس_SQ_ليت_Y_ستور": "jupyter_server_ydoc.stores.SQLiteYStore",
    "جوبيتير_سيرفير_يدوك_ستوريس_SQ_ليت_Y_ستور_ميتاكلاس": "jupyter_server_ydoc.stores.SQLiteYStoreMetaclass",
    "جوبيتير_سيرفير_يدوك_ستوريس_تيمب_ملف_Y_ستور": "jupyter_server_ydoc.stores.TempFileYStore",
    "جوبيتير_سيرفير_يدوك_ستوريس_تيمب_ملف_Y_ستور_ميتاكلاس": "jupyter_server_ydoc.stores.TempFileYStoreMetaclass",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير": "jupyter_server_ydoc.loaders.FileLoader",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير_حمّل_كونتينت": "jupyter_server_ydoc.loaders.FileLoader.load_content",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير_كلين": "jupyter_server_ydoc.loaders.FileLoader.clean",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير_مابينج": "jupyter_server_ydoc.loaders.FileLoaderMapping",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير_مابينج_احذف": "jupyter_server_ydoc.loaders.FileLoaderMapping.remove",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير_مابينج_امسح": "jupyter_server_ydoc.loaders.FileLoaderMapping.clear",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير_ميب_ساف_كونتينت": "jupyter_server_ydoc.loaders.FileLoader.maybe_save_content",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير_ميب_نوتيفي": "jupyter_server_ydoc.loaders.FileLoader.maybe_notify",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير_وبسيرف": "jupyter_server_ydoc.loaders.FileLoader.observe",
    "جوبيتير_سيرفير_يدوك_لوديرس_ملف_لودير_ونوبسيرف": "jupyter_server_ydoc.loaders.FileLoader.unobserve",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير": "jupyter_server_ydoc.handlers.YDocWebSocketHandler",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_إنشاء_تاسك": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.create_task",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_افتح": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.open",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_بريبار": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.prepare",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_تشيك_وريجين": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.check_origin",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_جلب": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.get",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_ريكف": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.recv",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_سيند": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.send",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_عند_أغلق": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.on_close",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_عند_ميساج": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.on_message",
    "جوبيتير_سيرفير_يدوك_هاندليرس_Y_دوك_ويب_سوكيت_هاندلير_ينيتياليز": "jupyter_server_ydoc.handlers.YDocWebSocketHandler.initialize",
    "جوبيتير_سيرفير_يدوك_هاندليرس_تيميلين_هاندلير": "jupyter_server_ydoc.handlers.TimelineHandler",
    "جوبيتير_سيرفير_يدوك_هاندليرس_تيميلين_هاندلير_جلب": "jupyter_server_ydoc.handlers.TimelineHandler.get",
    "جوبيتير_سيرفير_يدوك_هاندليرس_تيميلين_هاندلير_ينيتياليز": "jupyter_server_ydoc.handlers.TimelineHandler.initialize",
    "جوبيتير_سيرفير_يدوك_هاندليرس_دوك_سيسيون_هاندلير": "jupyter_server_ydoc.handlers.DocSessionHandler",
    "جوبيتير_سيرفير_يدوك_هاندليرس_دوك_سيسيون_هاندلير_بوت": "jupyter_server_ydoc.handlers.DocSessionHandler.put",
    "جوبيتير_سيرفير_يدوك_هاندليرس_دوك_فورك_هاندلير": "jupyter_server_ydoc.handlers.DocForkHandler",
    "جوبيتير_سيرفير_يدوك_هاندليرس_دوك_فورك_هاندلير_احذف": "jupyter_server_ydoc.handlers.DocForkHandler.delete",
    "جوبيتير_سيرفير_يدوك_هاندليرس_دوك_فورك_هاندلير_بوت": "jupyter_server_ydoc.handlers.DocForkHandler.put",
    "جوبيتير_سيرفير_يدوك_هاندليرس_دوك_فورك_هاندلير_جلب": "jupyter_server_ydoc.handlers.DocForkHandler.get",
    "جوبيتير_سيرفير_يدوك_هاندليرس_دوك_فورك_هاندلير_ينيتياليز": "jupyter_server_ydoc.handlers.DocForkHandler.initialize",
    "جوبيتير_سيرفير_يدوك_هاندليرس_وندو_ريدو_هاندلير": "jupyter_server_ydoc.handlers.UndoRedoHandler",
    "جوبيتير_سيرفير_يدوك_هاندليرس_وندو_ريدو_هاندلير_بوت": "jupyter_server_ydoc.handlers.UndoRedoHandler.put",
    "جوبيتير_سيرفير_يدوك_هاندليرس_وندو_ريدو_هاندلير_ينيتياليز": "jupyter_server_ydoc.handlers.UndoRedoHandler.initialize",
    "جوبيتير_سيرفير_يدوك_وتيلس_اقرأ_خطأ": "jupyter_server_ydoc.utils.ReadError",
    "جوبيتير_سيرفير_يدوك_وتيلس_اكتب_خطأ": "jupyter_server_ydoc.utils.WriteError",
    "جوبيتير_سيرفير_يدوك_وتيلس_اوت_من_باند_تشانجيس": "jupyter_server_ydoc.utils.OutOfBandChanges",
    "جوبيتير_سيرفير_يدوك_وتيلس_تشيك_سيسيون_كومباتيبيليتي": "jupyter_server_ydoc.utils.check_session_compatibility",
    "جوبيتير_سيرفير_يدوك_وتيلس_ديكود_ملف_مسار": "jupyter_server_ydoc.utils.decode_file_path",
    "جوبيتير_سيرفير_يدوك_وتيلس_روم_يد_فروم_ينكوديد_مسار": "jupyter_server_ydoc.utils.room_id_from_encoded_path",
    "جوبيتير_سيرفير_يدوك_وتيلس_ساف_كورينت_سيسيون": "jupyter_server_ydoc.utils.save_current_session",
    "جوبيتير_سيرفير_يدوك_وتيلس_سجل_ليفيل": "jupyter_server_ydoc.utils.LogLevel",
    "جوبيتير_سيرفير_يدوك_وتيلس_ميساج_نوع": "jupyter_server_ydoc.utils.MessageType",
    "جوبيتير_سيرفير_يدوك_وتيلس_ينكود_ملف_مسار": "jupyter_server_ydoc.utils.encode_file_path",
    "جوبيتير_سيرفير_يدوك_ويبسوكيتسيرفير_استثناء_لوجير": "jupyter_server_ydoc.websocketserver.exception_logger",
    "جوبيتير_سيرفير_يدوك_ويبسوكيتسيرفير_جوبيتير_ويبسوكيت_سيرفير": "jupyter_server_ydoc.websocketserver.JupyterWebsocketServer",
    "جوبيتير_سيرفير_يدوك_ويبسوكيتسيرفير_جوبيتير_ويبسوكيت_سيرفير_أضف_روم": "jupyter_server_ydoc.websocketserver.JupyterWebsocketServer.add_room",
    "جوبيتير_سيرفير_يدوك_ويبسوكيتسيرفير_جوبيتير_ويبسوكيت_سيرفير_جلب_روم": "jupyter_server_ydoc.websocketserver.JupyterWebsocketServer.get_room",
    "جوبيتير_سيرفير_يدوك_ويبسوكيتسيرفير_جوبيتير_ويبسوكيت_سيرفير_روم_يكسيستس": "jupyter_server_ydoc.websocketserver.JupyterWebsocketServer.room_exists",
    "جوبيتير_سيرفير_يدوك_ويبسوكيتسيرفير_جوبيتير_ويبسوكيت_سيرفير_سيرف": "jupyter_server_ydoc.websocketserver.JupyterWebsocketServer.serve",
    "جوبيتير_سيرفير_يدوك_ويبسوكيتسيرفير_جوبيتير_ويبسوكيت_سيرفير_كلين": "jupyter_server_ydoc.websocketserver.JupyterWebsocketServer.clean",
    "جوبيتير_سيرفير_يدوك_ويبسوكيتسيرفير_روم_نوت_فاوند": "jupyter_server_ydoc.websocketserver.RoomNotFound",
}

JUPYTER_SERVER_YDOC_CONSTS = {
    "جوبيتير_سيرفير_يدوك_رومس_جوبيتير_كولابوراتيون_يفينتس_URI": "jupyter_server_ydoc.rooms.JUPYTER_COLLABORATION_EVENTS_URI",
    "جوبيتير_سيرفير_يدوك_هاندليرس_YDOC_سيرفير_فيرسيون": "jupyter_server_ydoc.handlers.YDOC_SERVER_VERSION",
    "جوبيتير_سيرفير_يدوك_هاندليرس_جوبيتير_كولابوراتيون_FORK_يفينتس_URI": "jupyter_server_ydoc.handlers.JUPYTER_COLLABORATION_FORK_EVENTS_URI",
    "جوبيتير_سيرفير_يدوك_هاندليرس_جوبيتير_كولابوراتيون_اوارينيس_يفينتس_URI": "jupyter_server_ydoc.handlers.JUPYTER_COLLABORATION_AWARENESS_EVENTS_URI",
    "جوبيتير_سيرفير_يدوك_هاندليرس_جوبيتير_كولابوراتيون_يفينتس_URI": "jupyter_server_ydoc.handlers.JUPYTER_COLLABORATION_EVENTS_URI",
    "جوبيتير_سيرفير_يدوك_هاندليرس_سيرفير_سيسيون": "jupyter_server_ydoc.handlers.SERVER_SESSION",
    "جوبيتير_سيرفير_يدوك_وتيلس_YDOC_سيرفير_فيرسيون": "jupyter_server_ydoc.utils.YDOC_SERVER_VERSION",
    "جوبيتير_سيرفير_يدوك_وتيلس_جوبيتير_كولابوراتيون_FORK_يفينتس_URI": "jupyter_server_ydoc.utils.JUPYTER_COLLABORATION_FORK_EVENTS_URI",
    "جوبيتير_سيرفير_يدوك_وتيلس_جوبيتير_كولابوراتيون_اوارينيس_يفينتس_URI": "jupyter_server_ydoc.utils.JUPYTER_COLLABORATION_AWARENESS_EVENTS_URI",
    "جوبيتير_سيرفير_يدوك_وتيلس_جوبيتير_كولابوراتيون_يفينتس_URI": "jupyter_server_ydoc.utils.JUPYTER_COLLABORATION_EVENTS_URI",
    "جوبيتير_سيرفير_يدوك_وتيلس_سيرفير_سيسيون": "jupyter_server_ydoc.utils.SERVER_SESSION",
    "جوبيتير_سيرفير_يدوك_وتيلس_ميساج_نوع_CHAT": "jupyter_server_ydoc.utils.MessageType.CHAT",
    "جوبيتير_سيرفير_يدوك_وتيلس_ميساج_نوع_RAW": "jupyter_server_ydoc.utils.MessageType.RAW",
    "جوبيتير_سيرفير_يدوك_وتيلس_ميساج_نوع_SYNC": "jupyter_server_ydoc.utils.MessageType.SYNC",
    "جوبيتير_سيرفير_يدوك_وتيلس_ميساج_نوع_اوارينيس": "jupyter_server_ydoc.utils.MessageType.AWARENESS",
}

IMPORT_MODULES = ['jupyter_server_ydoc', 'jupyter_server_ydoc.app', 'jupyter_server_ydoc.handlers', 'jupyter_server_ydoc.loaders', 'jupyter_server_ydoc.pytest_plugin', 'jupyter_server_ydoc.rooms', 'jupyter_server_ydoc.stores', 'jupyter_server_ydoc.test_utils', 'jupyter_server_ydoc.utils', 'jupyter_server_ydoc.websocketserver']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_server_ydoc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_SERVER_YDOC_HELP = [
    "# jupyter_server_ydoc - مكتبة jupyter_server_ydoc للغة APL",
]

_JUPYTER_SERVER_YDOC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_server_ydoc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_SERVER_YDOC_CONSTS:
        return JUPYTER_SERVER_YDOC_CONSTS[word]
    if word in JUPYTER_SERVER_YDOC_FUNCS:
        return JUPYTER_SERVER_YDOC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_SERVER_YDOC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_SERVER_YDOC_TOKEN.sub(_jupyter_server_ydoc_replace, text)
