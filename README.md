Last updated: 2026-12-05

# مكتبة pysignalr للغة APL

مكتبة pysignalr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pysignalr`.

## التثبيت

```
عمار مكتبة تحميل pysignalr
```

أو من داخل مشروعك:

```apl
استورد pysignalr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pysignalr`، فلازم تكون متسطبة:

```
pip install pysignalr
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 72، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول` | `pysignalr.protocol.json.JSONProtocol` | دالة |
| `بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول_بارس_ميساج` | `pysignalr.protocol.json.JSONProtocol.parse_message` | دالة |
| `بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول_ديكود` | `pysignalr.protocol.json.JSONProtocol.decode` | دالة |
| `بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول_ديكود_هاندشاك` | `pysignalr.protocol.json.JSONProtocol.decode_handshake` | دالة |
| `بيسيجنالر_بروتوكول_جسون_JSON_بروتوكول_ينكود` | `pysignalr.protocol.json.JSONProtocol.encode` | دالة |
| `بيسيجنالر_بروتوكول_جسون_أساس_JSON_بروتوكول` | `pysignalr.protocol.json.BaseJSONProtocol` | دالة |
| `بيسيجنالر_بروتوكول_جسون_أساس_JSON_بروتوكول_ديكود` | `pysignalr.protocol.json.BaseJSONProtocol.decode` | دالة |
| `بيسيجنالر_بروتوكول_جسون_أساس_JSON_بروتوكول_ديكود_هاندشاك` | `pysignalr.protocol.json.BaseJSONProtocol.decode_handshake` | دالة |
| `بيسيجنالر_بروتوكول_جسون_أساس_JSON_بروتوكول_ينكود` | `pysignalr.protocol.json.BaseJSONProtocol.encode` | دالة |
| `بيسيجنالر_بروتوكول_جسون_ميساج_ينكودير` | `pysignalr.protocol.json.MessageEncoder` | دالة |
| `بيسيجنالر_بروتوكول_جسون_ميساج_ينكودير_افتراضي` | `pysignalr.protocol.json.MessageEncoder.default` | دالة |
| `بيسيجنالر_بروتوكول_مجرد_بروتوكول` | `pysignalr.protocol.abstract.Protocol` | دالة |
| `بيسيجنالر_بروتوكول_مجرد_بروتوكول_ديكود` | `pysignalr.protocol.abstract.Protocol.decode` | دالة |
| `بيسيجنالر_بروتوكول_مجرد_بروتوكول_ديكود_هاندشاك` | `pysignalr.protocol.abstract.Protocol.decode_handshake` | دالة |
| `بيسيجنالر_بروتوكول_مجرد_بروتوكول_هاندشاك_ميساج` | `pysignalr.protocol.abstract.Protocol.handshake_message` | دالة |
| `بيسيجنالر_بروتوكول_مجرد_بروتوكول_ينكود` | `pysignalr.protocol.abstract.Protocol.encode` | دالة |
| `بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول` | `pysignalr.protocol.messagepack.MessagepackProtocol` | دالة |
| `بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول_بارس_ميساج` | `pysignalr.protocol.messagepack.MessagepackProtocol.parse_message` | دالة |
| `بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول_ديكود` | `pysignalr.protocol.messagepack.MessagepackProtocol.decode` | دالة |
| `بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول_ديكود_هاندشاك` | `pysignalr.protocol.messagepack.MessagepackProtocol.decode_handshake` | دالة |
| `بيسيجنالر_بروتوكول_ميساجيباك_ميساجيباك_بروتوكول_ينكود` | `pysignalr.protocol.messagepack.MessagepackProtocol.encode` | دالة |
| `بيسيجنالر_ترانسبورت_مجرد_ترانسبورت` | `pysignalr.transport.abstract.Transport` | دالة |
| `بيسيجنالر_ترانسبورت_مجرد_ترانسبورت_سيند` | `pysignalr.transport.abstract.Transport.send` | دالة |
| `بيسيجنالر_ترانسبورت_مجرد_ترانسبورت_شغّل` | `pysignalr.transport.abstract.Transport.run` | دالة |
| `بيسيجنالر_ترانسبورت_مجرد_كونيكتيون_حالة` | `pysignalr.transport.abstract.ConnectionState` | دالة |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_أساس_ويبسوكيت_ترانسبورت` | `pysignalr.transport.websocket.BaseWebsocketTransport` | دالة |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت` | `pysignalr.transport.websocket.WebsocketTransport` | دالة |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_سيند` | `pysignalr.transport.websocket.WebsocketTransport.send` | دالة |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_شغّل` | `pysignalr.transport.websocket.WebsocketTransport.run` | دالة |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_عند_أغلق` | `pysignalr.transport.websocket.WebsocketTransport.on_close` | دالة |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_عند_افتح` | `pysignalr.transport.websocket.WebsocketTransport.on_open` | دالة |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_ويبسوكيت_ترانسبورت_عند_خطأ` | `pysignalr.transport.websocket.WebsocketTransport.on_error` | دالة |
| `بيسيجنالر_كلينت_سيجنال_R_كلينت` | `pysignalr.client.SignalRClient` | دالة |
| `بيسيجنالر_كلينت_سيجنال_R_كلينت_تدفق` | `pysignalr.client.SignalRClient.stream` | دالة |
| `بيسيجنالر_كلينت_سيجنال_R_كلينت_سيند` | `pysignalr.client.SignalRClient.send` | دالة |
| `بيسيجنالر_كلينت_سيجنال_R_كلينت_شغّل` | `pysignalr.client.SignalRClient.run` | دالة |
| `بيسيجنالر_كلينت_سيجنال_R_كلينت_عند` | `pysignalr.client.SignalRClient.on` | دالة |
| `بيسيجنالر_كلينت_سيجنال_R_كلينت_عند_أغلق` | `pysignalr.client.SignalRClient.on_close` | دالة |
| `بيسيجنالر_كلينت_سيجنال_R_كلينت_عند_افتح` | `pysignalr.client.SignalRClient.on_open` | دالة |
| `بيسيجنالر_كلينت_سيجنال_R_كلينت_عند_خطأ` | `pysignalr.client.SignalRClient.on_error` | دالة |
| `بيسيجنالر_كلينت_سيجنال_R_كلينت_كلينت_تدفق` | `pysignalr.client.SignalRClient.client_stream` | دالة |
| `بيسيجنالر_كلينت_كلينت_تدفق` | `pysignalr.client.ClientStream` | دالة |
| `بيسيجنالر_كلينت_كلينت_تدفق_سيند` | `pysignalr.client.ClientStream.send` | دالة |
| `بيسيجنالر_كلينت_كلينت_تدفق_كومبليت` | `pysignalr.client.ClientStream.complete` | دالة |
| `بيسيجنالر_كلينت_كلينت_تدفق_ينفوك` | `pysignalr.client.ClientStream.invoke` | دالة |
| `بيسيجنالر_ميساجيس_JSON_ميساج` | `pysignalr.messages.JSONMessage` | دالة |
| `بيسيجنالر_ميساجيس_JSON_ميساج_فرّغ` | `pysignalr.messages.JSONMessage.dump` | دالة |
| `بيسيجنالر_ميساجيس_أغلق_ميساج` | `pysignalr.messages.CloseMessage` | دالة |
| `بيسيجنالر_ميساجيس_بينج_ميساج` | `pysignalr.messages.PingMessage` | دالة |
| `بيسيجنالر_ميساجيس_تدفق_عنصر_ميساج` | `pysignalr.messages.StreamItemMessage` | دالة |
| `بيسيجنالر_ميساجيس_تدفق_ينفوكاتيون_ميساج` | `pysignalr.messages.StreamInvocationMessage` | دالة |
| `بيسيجنالر_ميساجيس_كانسيل_ينفوكاتيون_ميساج` | `pysignalr.messages.CancelInvocationMessage` | دالة |
| `بيسيجنالر_ميساجيس_كومبليتيون_كلينت_تدفق_ميساج` | `pysignalr.messages.CompletionClientStreamMessage` | دالة |
| `بيسيجنالر_ميساجيس_كومبليتيون_ميساج` | `pysignalr.messages.CompletionMessage` | دالة |
| `بيسيجنالر_ميساجيس_كومبليتيون_ميساج_فرّغ` | `pysignalr.messages.CompletionMessage.dump` | دالة |
| `بيسيجنالر_ميساجيس_ميساج` | `pysignalr.messages.Message` | دالة |
| `بيسيجنالر_ميساجيس_ميساج_فرّغ` | `pysignalr.messages.Message.dump` | دالة |
| `بيسيجنالر_ميساجيس_ميساج_نوع` | `pysignalr.messages.MessageType` | دالة |
| `بيسيجنالر_ميساجيس_هاندشاك_ريسبونس_ميساج` | `pysignalr.messages.HandshakeResponseMessage` | دالة |
| `بيسيجنالر_ميساجيس_هاندشاك_ريكويست_ميساج` | `pysignalr.messages.HandshakeRequestMessage` | دالة |
| `بيسيجنالر_ميساجيس_هاندشاك_ميساج` | `pysignalr.messages.HandshakeMessage` | دالة |
| `بيسيجنالر_ميساجيس_هاندشاك_ميساج_فرّغ` | `pysignalr.messages.HandshakeMessage.dump` | دالة |
| `بيسيجنالر_ميساجيس_ينفوكاتيون_كلينت_تدفق_ميساج` | `pysignalr.messages.InvocationClientStreamMessage` | دالة |
| `بيسيجنالر_ميساجيس_ينفوكاتيون_ميساج` | `pysignalr.messages.InvocationMessage` | دالة |
| `بيسيجنالر_وتيلس_جلب_كونيكتيون_ورل` | `pysignalr.utils.get_connection_url` | دالة |
| `بيسيجنالر_وتيلس_جلب_نيجوتيات_ورل` | `pysignalr.utils.get_negotiate_url` | دالة |
| `بيسيجنالر_وتيلس_ريبلاك_ستشيم` | `pysignalr.utils.replace_scheme` | دالة |
| `بيسيجنالر_يكسيبتيونس_اوثوريزاتيون_خطأ` | `pysignalr.exceptions.AuthorizationError` | دالة |
| `بيسيجنالر_يكسيبتيونس_سيرفير_خطأ` | `pysignalr.exceptions.ServerError` | دالة |
| `بيسيجنالر_يكسيبتيونس_كونيكتيون_خطأ` | `pysignalr.exceptions.ConnectionError` | دالة |
| `بيسيجنالر_يكسيبتيونس_نيجوتياتيون_فيلور` | `pysignalr.exceptions.NegotiationFailure` | دالة |
| `بيسيجنالر_يكسيبتيونس_هوب_خطأ` | `pysignalr.exceptions.HubError` | دالة |
| `بيسيجنالر_باكوف_MAX` | `pysignalr.BACKOFF_MAX` | ثابت |
| `بيسيجنالر_باكوف_MIN` | `pysignalr.BACKOFF_MIN` | ثابت |
| `بيسيجنالر_باكوف_عامل` | `pysignalr.BACKOFF_FACTOR` | ثابت |
| `بيسيجنالر_باكوف_ينيتيال` | `pysignalr.BACKOFF_INITIAL` | ثابت |
| `بيسيجنالر_بروتوكول_جسون_TYPE_تشيكينج` | `pysignalr.protocol.json.TYPE_CHECKING` | ثابت |
| `بيسيجنالر_بروتوكول_مجرد_TYPE_تشيكينج` | `pysignalr.protocol.abstract.TYPE_CHECKING` | ثابت |
| `بيسيجنالر_بروتوكول_ميساجيباك_TYPE_تشيكينج` | `pysignalr.protocol.messagepack.TYPE_CHECKING` | ثابت |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_TYPE_تشيكينج` | `pysignalr.transport.websocket.TYPE_CHECKING` | ثابت |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_MAX_SIZE` | `pysignalr.transport.websocket.DEFAULT_MAX_SIZE` | ثابت |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_PING_ينتيرفال` | `pysignalr.transport.websocket.DEFAULT_PING_INTERVAL` | ثابت |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_RETRY_COUNT` | `pysignalr.transport.websocket.DEFAULT_RETRY_COUNT` | ثابت |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_RETRY_SLEEP` | `pysignalr.transport.websocket.DEFAULT_RETRY_SLEEP` | ثابت |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_RETRY_مولتيبلير` | `pysignalr.transport.websocket.DEFAULT_RETRY_MULTIPLIER` | ثابت |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_سيجنالر_PING_ينتيرفال` | `pysignalr.transport.websocket.DEFAULT_SIGNALR_PING_INTERVAL` | ثابت |
| `بيسيجنالر_ترانسبورت_ويبسوكيت_افتراضي_كونيكتيون_مهلة` | `pysignalr.transport.websocket.DEFAULT_CONNECTION_TIMEOUT` | ثابت |
| `بيسيجنالر_كلينت_TYPE_تشيكينج` | `pysignalr.client.TYPE_CHECKING` | ثابت |
| `بيسيجنالر_كلينت_افتراضي_MAX_SIZE` | `pysignalr.client.DEFAULT_MAX_SIZE` | ثابت |
| `بيسيجنالر_كلينت_افتراضي_PING_ينتيرفال` | `pysignalr.client.DEFAULT_PING_INTERVAL` | ثابت |
| `بيسيجنالر_كلينت_افتراضي_RETRY_COUNT` | `pysignalr.client.DEFAULT_RETRY_COUNT` | ثابت |
| `بيسيجنالر_كلينت_افتراضي_RETRY_SLEEP` | `pysignalr.client.DEFAULT_RETRY_SLEEP` | ثابت |
| `بيسيجنالر_كلينت_افتراضي_RETRY_مولتيبلير` | `pysignalr.client.DEFAULT_RETRY_MULTIPLIER` | ثابت |
| `بيسيجنالر_كلينت_افتراضي_سيجنالر_PING_ينتيرفال` | `pysignalr.client.DEFAULT_SIGNALR_PING_INTERVAL` | ثابت |
| `بيسيجنالر_كلينت_افتراضي_كونيكتيون_مهلة` | `pysignalr.client.DEFAULT_CONNECTION_TIMEOUT` | ثابت |
