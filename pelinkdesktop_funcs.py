"""مولّد تلقائياً — مكتبة pelinkdesktop لـ APL.

مكتبة pelinkdesktop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pelinkdesktop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PELINKDESKTOP_FUNCS = {
    "بيلينكديسكتوب_بلير_تيمير_اكتيون_تيمير_اكتيون": "pelinkdesktop.player.TimerAction.TimerAction",
    "بيلينكديسكتوب_بلير_تيمير_اكتيون_تيمير_اكتيون_فير": "pelinkdesktop.player.TimerAction.TimerAction.fire",
    "بيلينكديسكتوب_بلير_تيمير_اكتيون_تيمير_اكتيون_كانسيل": "pelinkdesktop.player.TimerAction.TimerAction.cancel",
    "بيلينكديسكتوب_بلير_تيمير_اكتيون_تيمير_اكتيون_وركير": "pelinkdesktop.player.TimerAction.TimerAction.worker",
    "بيلينكديسكتوب_بلير_لغة_فيكس_لغة_ضبط_ينجليش": "pelinkdesktop.player.locale_fix.locale_set_english",
    "بيلينكديسكتوب_بلير_وتيلس_نو_تيميستامب": "pelinkdesktop.player.utils.now_timestamp",
    "بيلينكديسكتوب_بلير_وتيلس_نو_وتك_تيميستامب": "pelinkdesktop.player.utils.now_utc_timestamp",
    "بيلينكديسكتوب_بلير_يفينت_تس_يفينت_تس": "pelinkdesktop.player.Event_ts.Event_ts",
    "بيلينكديسكتوب_بلير_يفينت_تس_يفينت_تس_امسح": "pelinkdesktop.player.Event_ts.Event_ts.clear",
    "بيلينكديسكتوب_بلير_يفينت_تس_يفينت_تس_ضبط": "pelinkdesktop.player.Event_ts.Event_ts.set",
    "بيلينكديسكتوب_بيلينك_اباوت_ديالوج_بيلينك_اباوت_ديالوج": "pelinkdesktop.PelinkAboutDialog.PelinkAboutDialog",
    "بيلينكديسكتوب_بيلينك_اباوت_ديالوج_بيلينك_اباوت_ديالوج_أغلق": "pelinkdesktop.PelinkAboutDialog.PelinkAboutDialog.close",
    "بيلينكديسكتوب_بيلينك_اباوت_ديالوج_بيلينك_اباوت_ديالوج_لاونتش": "pelinkdesktop.PelinkAboutDialog.PelinkAboutDialog.launch",
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_بيلينك_كلينت": "pelinkdesktop.pelink.PelinkClient.PelinkClient",
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_بيلينك_كلينت_انتظار_كوماند": "pelinkdesktop.pelink.PelinkClient.PelinkClient.wait_command",
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_بيلينك_كلينت_جلب_سيرفير_ورل": "pelinkdesktop.pelink.PelinkClient.PelinkClient.get_server_url",
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_بيلينك_كلينت_سيند_كوماند": "pelinkdesktop.pelink.PelinkClient.PelinkClient.send_command",
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_بيلينك_كلينت_كونيكت": "pelinkdesktop.pelink.PelinkClient.PelinkClient.connect",
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_بيلينك_كلينت_وس_سالود": "pelinkdesktop.pelink.PelinkClient.PelinkClient.ws_salude",
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_كونيكتيون_خطأ": "pelinkdesktop.pelink.PelinkClient.ConnectionError",
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_كونيكتيون_سيتوب_خطأ": "pelinkdesktop.pelink.PelinkClient.ConnectionSetupError",
    "بيلينكديسكتوب_رك_ريساورسيس_ق_كلينوب_ريساورسيس": "pelinkdesktop.rc_resources.qCleanupResources",
    "بيلينكديسكتوب_رك_ريساورسيس_ق_ينيت_ريساورسيس": "pelinkdesktop.rc_resources.qInitResources",
    "بيلينكديسكتوب_ميساج_بوس_ميساج_بوس": "pelinkdesktop.MessageBus.MessageBus",
    "بيلينكديسكتوب_ميساج_بوس_ميساج_بوس_بروجريس": "pelinkdesktop.MessageBus.MessageBus.progress",
    "بيلينكديسكتوب_ميساج_بوس_ميساج_بوس_بيركاونت": "pelinkdesktop.MessageBus.MessageBus.peercount",
    "بيلينكديسكتوب_ميساج_بوس_ميساج_بوس_خطأ": "pelinkdesktop.MessageBus.MessageBus.error",
}

PELINKDESKTOP_CONSTS = {
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_افتراضي_بيلينك_سيرفير": "pelinkdesktop.pelink.PelinkClient.DEFAULT_PELINK_SERVER",
    "بيلينكديسكتوب_بيلينك_بيلينك_كلينت_سيكريت_KEY": "pelinkdesktop.pelink.PelinkClient.SECRET_KEY",
}

IMPORT_MODULES = ['pelinkdesktop', 'pelinkdesktop.MessageBus', 'pelinkdesktop.PelinkAboutDialog', 'pelinkdesktop.pelink.PelinkClient', 'pelinkdesktop.player.Event_ts', 'pelinkdesktop.player.TimerAction', 'pelinkdesktop.player.locale_fix', 'pelinkdesktop.player.utils', 'pelinkdesktop.rc_resources']
IMPORT_CHECK = r"(?<![\w.])(?:pelinkdesktop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PELINKDESKTOP_HELP = [
    "# pelinkdesktop - مكتبة pelinkdesktop للغة APL",
]

_PELINKDESKTOP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pelinkdesktop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PELINKDESKTOP_CONSTS:
        return PELINKDESKTOP_CONSTS[word]
    if word in PELINKDESKTOP_FUNCS:
        return PELINKDESKTOP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PELINKDESKTOP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PELINKDESKTOP_TOKEN.sub(_pelinkdesktop_replace, text)
