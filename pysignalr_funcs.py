"""مولّد تلقائياً — مكتبة pysignalr لـ APL.

مكتبة pysignalr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysignalr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSIGNALR_FUNCS = {
    "بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول": "pysignalr.protocol.json.JSONProtocol",
    "بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول_بارس_ميساج": "pysignalr.protocol.json.JSONProtocol.parse_message",
    "بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول_ديكود": "pysignalr.protocol.json.JSONProtocol.decode",
    "بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول_ديكود_هاندشاك": "pysignalr.protocol.json.JSONProtocol.decode_handshake",
    "بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول_ينكود": "pysignalr.protocol.json.JSONProtocol.encode",
    "بيسيجنالر_بروتوكول_جسون_أساس_JSON_بروتوكول": "pysignalr.protocol.json.BaseJSONProtocol",
    "بيسيجنالر_بروتوكول_جسون_أساس_JSON_بروتوكول_ديكود": "pysignalr.protocol.json.BaseJSONProtocol.decode",
    "بيسيجنالر_بروتوكول_جسون_أساس_JSON_بروتوكول_ديكود_هاندشاك": "pysignalr.protocol.json.BaseJSONProtocol.decode_handshake",
    "بيسيجنالر_بروتوكول_جسون_أساس_JSON_بروتوكول_ينكود": "pysignalr.protocol.json.BaseJSONProtocol.encode",
    "بيسيجنالر_بروتوكول_جسون_ميساج_ينكودير": "pysignalr.protocol.json.MessageEncoder",
    "بيسيجنالر_بروتوكول_جسون_ميساج_ينكودير_افتراضي": "pysignalr.protocol.json.MessageEncoder.default",
    "بيسيجنالر_بروتوكول_مجرد_بروتوكول": "pysignalr.protocol.abstract.Protocol",
    "بيسيجنالر_بروتوكول_مجرد_بروتوكول_ديكود": "pysignalr.protocol.abstract.Protocol.decode",
    "بيسيجنالر_بروتوكول_مجرد_بروتوكول_ديكود_هاندشاك": "pysignalr.protocol.abstract.Protocol.decode_handshake",
    "بيسيجنالر_بروتوكول_مجرد_بروتوكول_هاندشاك_ميساج": "pysignalr.protocol.abstract.Protocol.handshake_message",
    "بيسيجنالر_بروتوكول_مجرد_بروتوكول_ينكود": "pysignalr.protocol.abstract.Protocol.encode",
    "بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول": "pysignalr.protocol.messagepack.MessagepackProtocol",
    "بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول_بارس_ميساج": "pysignalr.protocol.messagepack.MessagepackProtocol.parse_message",
    "بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول_ديكود": "pysignalr.protocol.messagepack.MessagepackProtocol.decode",
    "بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول_ديكود_هاندشاك": "pysignalr.protocol.messagepack.MessagepackProtocol.decode_handshake",
    "بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول_ينكود": "pysignalr.protocol.messagepack.MessagepackProtocol.encode",
    "بيسيجنالر_ترانسبورت_مجرد_ترانسبورت": "pysignalr.transport.abstract.Transport",
    "بيسيجنالر_ترانسبورت_مجرد_ترانسبورت_سيند": "pysignalr.transport.abstract.Transport.send",
    "بيسيجنالر_ترانسبورت_مجرد_ترانسبورت_شغّل": "pysignalr.transport.abstract.Transport.run",
    "بيسيجنالر_ترانسبورت_مجرد_كونيكتيون_حالة": "pysignalr.transport.abstract.ConnectionState",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_أساس_ويبسوكيت_ترانسبورت": "pysignalr.transport.websocket.BaseWebsocketTransport",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت": "pysignalr.transport.websocket.WebsocketTransport",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_سيند": "pysignalr.transport.websocket.WebsocketTransport.send",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_شغّل": "pysignalr.transport.websocket.WebsocketTransport.run",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_عند_أغلق": "pysignalr.transport.websocket.WebsocketTransport.on_close",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_عند_افتح": "pysignalr.transport.websocket.WebsocketTransport.on_open",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_عند_خطأ": "pysignalr.transport.websocket.WebsocketTransport.on_error",
    "بيسيجنالر_كلينت_سيجنال_R_كلينت": "pysignalr.client.SignalRClient",
    "بيسيجنالر_كلينت_سيجنال_R_كلينت_تدفق": "pysignalr.client.SignalRClient.stream",
    "بيسيجنالر_كلينت_سيجنال_R_كلينت_سيند": "pysignalr.client.SignalRClient.send",
    "بيسيجنالر_كلينت_سيجنال_R_كلينت_شغّل": "pysignalr.client.SignalRClient.run",
    "بيسيجنالر_كلينت_سيجنال_R_كلينت_عند": "pysignalr.client.SignalRClient.on",
    "بيسيجنالر_كلينت_سيجنال_R_كلينت_عند_أغلق": "pysignalr.client.SignalRClient.on_close",
    "بيسيجنالر_كلينت_سيجنال_R_كلينت_عند_افتح": "pysignalr.client.SignalRClient.on_open",
    "بيسيجنالر_كلينت_سيجنال_R_كلينت_عند_خطأ": "pysignalr.client.SignalRClient.on_error",
    "بيسيجنالر_كلينت_سيجنال_R_كلينت_كلينت_تدفق": "pysignalr.client.SignalRClient.client_stream",
    "بيسيجنالر_كلينت_كلينت_تدفق": "pysignalr.client.ClientStream",
    "بيسيجنالر_كلينت_كلينت_تدفق_سيند": "pysignalr.client.ClientStream.send",
    "بيسيجنالر_كلينت_كلينت_تدفق_كومبليت": "pysignalr.client.ClientStream.complete",
    "بيسيجنالر_كلينت_كلينت_تدفق_ينفوك": "pysignalr.client.ClientStream.invoke",
    "بيسيجنالر_ميساجيس_JSON_ميساج": "pysignalr.messages.JSONMessage",
    "بيسيجنالر_ميساجيس_JSON_ميساج_فرّغ": "pysignalr.messages.JSONMessage.dump",
    "بيسيجنالر_ميساجيس_أغلق_ميساج": "pysignalr.messages.CloseMessage",
    "بيسيجنالر_ميساجيس_بينج_ميساج": "pysignalr.messages.PingMessage",
    "بيسيجنالر_ميساجيس_تدفق_عنصر_ميساج": "pysignalr.messages.StreamItemMessage",
    "بيسيجنالر_ميساجيس_تدفق_ينفوكاتيون_ميساج": "pysignalr.messages.StreamInvocationMessage",
    "بيسيجنالر_ميساجيس_كانسيل_ينفوكاتيون_ميساج": "pysignalr.messages.CancelInvocationMessage",
    "بيسيجنالر_ميساجيس_كومبليتيون_كلينت_تدفق_ميساج": "pysignalr.messages.CompletionClientStreamMessage",
    "بيسيجنالر_ميساجيس_كومبليتيون_ميساج": "pysignalr.messages.CompletionMessage",
    "بيسيجنالر_ميساجيس_كومبليتيون_ميساج_فرّغ": "pysignalr.messages.CompletionMessage.dump",
    "بيسيجنالر_ميساجيس_ميساج": "pysignalr.messages.Message",
    "بيسيجنالر_ميساجيس_ميساج_فرّغ": "pysignalr.messages.Message.dump",
    "بيسيجنالر_ميساجيس_ميساج_نوع": "pysignalr.messages.MessageType",
    "بيسيجنالر_ميساجيس_هاندشاك_ريسبونس_ميساج": "pysignalr.messages.HandshakeResponseMessage",
    "بيسيجنالر_ميساجيس_هاندشاك_ريكويست_ميساج": "pysignalr.messages.HandshakeRequestMessage",
    "بيسيجنالر_ميساجيس_هاندشاك_ميساج": "pysignalr.messages.HandshakeMessage",
    "بيسيجنالر_ميساجيس_هاندشاك_ميساج_فرّغ": "pysignalr.messages.HandshakeMessage.dump",
    "بيسيجنالر_ميساجيس_ينفوكاتيون_كلينت_تدفق_ميساج": "pysignalr.messages.InvocationClientStreamMessage",
    "بيسيجنالر_ميساجيس_ينفوكاتيون_ميساج": "pysignalr.messages.InvocationMessage",
    "بيسيجنالر_وتيلس_جلب_كونيكتيون_ورل": "pysignalr.utils.get_connection_url",
    "بيسيجنالر_وتيلس_جلب_نيجوتيات_ورل": "pysignalr.utils.get_negotiate_url",
    "بيسيجنالر_وتيلس_ريبلاك_ستشيم": "pysignalr.utils.replace_scheme",
    "بيسيجنالر_يكسيبتيونس_اوثوريزاتيون_خطأ": "pysignalr.exceptions.AuthorizationError",
    "بيسيجنالر_يكسيبتيونس_سيرفير_خطأ": "pysignalr.exceptions.ServerError",
    "بيسيجنالر_يكسيبتيونس_كونيكتيون_خطأ": "pysignalr.exceptions.ConnectionError",
    "بيسيجنالر_يكسيبتيونس_نيجوتياتيون_فيلور": "pysignalr.exceptions.NegotiationFailure",
    "بيسيجنالر_يكسيبتيونس_هوب_خطأ": "pysignalr.exceptions.HubError",
}

PYSIGNALR_CONSTS = {
    "بيسيجنالر_باكوف_MAX": "pysignalr.BACKOFF_MAX",
    "بيسيجنالر_باكوف_MIN": "pysignalr.BACKOFF_MIN",
    "بيسيجنالر_باكوف_عامل": "pysignalr.BACKOFF_FACTOR",
    "بيسيجنالر_باكوف_ينيتيال": "pysignalr.BACKOFF_INITIAL",
    "بيسيجنالر_بروتوكول_جسون_TYPE_تشيكينج": "pysignalr.protocol.json.TYPE_CHECKING",
    "بيسيجنالر_بروتوكول_مجرد_TYPE_تشيكينج": "pysignalr.protocol.abstract.TYPE_CHECKING",
    "بيسيجنالر_بروتوكول_ميساجيباك_TYPE_تشيكينج": "pysignalr.protocol.messagepack.TYPE_CHECKING",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_TYPE_تشيكينج": "pysignalr.transport.websocket.TYPE_CHECKING",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_MAX_SIZE": "pysignalr.transport.websocket.DEFAULT_MAX_SIZE",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_PING_ينتيرفال": "pysignalr.transport.websocket.DEFAULT_PING_INTERVAL",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_RETRY_COUNT": "pysignalr.transport.websocket.DEFAULT_RETRY_COUNT",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_RETRY_SLEEP": "pysignalr.transport.websocket.DEFAULT_RETRY_SLEEP",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_RETRY_مولتيبلير": "pysignalr.transport.websocket.DEFAULT_RETRY_MULTIPLIER",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_سيجنالر_PING_ينتيرفال": "pysignalr.transport.websocket.DEFAULT_SIGNALR_PING_INTERVAL",
    "بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_كونيكتيون_مهلة": "pysignalr.transport.websocket.DEFAULT_CONNECTION_TIMEOUT",
    "بيسيجنالر_كلينت_TYPE_تشيكينج": "pysignalr.client.TYPE_CHECKING",
    "بيسيجنالر_كلينت_افتراضي_MAX_SIZE": "pysignalr.client.DEFAULT_MAX_SIZE",
    "بيسيجنالر_كلينت_افتراضي_PING_ينتيرفال": "pysignalr.client.DEFAULT_PING_INTERVAL",
    "بيسيجنالر_كلينت_افتراضي_RETRY_COUNT": "pysignalr.client.DEFAULT_RETRY_COUNT",
    "بيسيجنالر_كلينت_افتراضي_RETRY_SLEEP": "pysignalr.client.DEFAULT_RETRY_SLEEP",
    "بيسيجنالر_كلينت_افتراضي_RETRY_مولتيبلير": "pysignalr.client.DEFAULT_RETRY_MULTIPLIER",
    "بيسيجنالر_كلينت_افتراضي_سيجنالر_PING_ينتيرفال": "pysignalr.client.DEFAULT_SIGNALR_PING_INTERVAL",
    "بيسيجنالر_كلينت_افتراضي_كونيكتيون_مهلة": "pysignalr.client.DEFAULT_CONNECTION_TIMEOUT",
}

IMPORT_MODULES = ['pysignalr', 'pysignalr.client', 'pysignalr.exceptions', 'pysignalr.messages', 'pysignalr.protocol.abstract', 'pysignalr.protocol.json', 'pysignalr.protocol.messagepack', 'pysignalr.transport.abstract', 'pysignalr.transport.websocket', 'pysignalr.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pysignalr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSIGNALR_HELP = [
    "# pysignalr - مكتبة pysignalr للغة APL",
]

_PYSIGNALR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysignalr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSIGNALR_CONSTS:
        return PYSIGNALR_CONSTS[word]
    if word in PYSIGNALR_FUNCS:
        return PYSIGNALR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSIGNALR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSIGNALR_TOKEN.sub(_pysignalr_replace, text)
