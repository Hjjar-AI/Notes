---
title: Telegram Bots - IDs, Topics, and Permissions
---

# Telegram Bots - IDs, Topics, and Permissions

[Networking index](../README.md) · [Snapshot publication and reconciliation](../../verification-and-recovery/durable-writes-and-offline-recovery.md#reviewed-snapshot-publication)

دليل عام مستخلص من إعداد ShiftReport. أسماء حقول التطبيق وملفات الانضمام المشفرة تخص كل مشروع؛ لا تنقل رمز بوت أو إعدادات مجموعة حقيقية إلى دليل أو مستودع.

## القيم المختلفة

| القيمة | معناها |
| --- | --- |
| Bot Token | سر العمل باسم البوت؛ ليس اسم المستخدم `@name` |
| Bot ID | هوية البوت؛ ليست هوية مدير المجموعة البشري |
| User ID | هوية مستخدم رقمية؛ ليست الهاتف أو الاسم أو رابط الحساب |
| Chat ID | هوية المحادثة؛ معرّف Supergroup في Bot API يكون سالبًا |
| Topic ID | رقم موضوع داخل المجموعة؛ يختلف عن رقم الرسالة |
| Encryption key | مفتاح بيانات مستقل إذا كان التطبيق يشفر الملفات؛ لا يُستنتج من الرمز |

أنشئ البوت عبر [BotFather الموثّق](https://t.me/BotFather) و`/newbot`. احفظ الرمز كاملاً مع `:` بسرية. أضفه للمجموعة بالصلاحيات المطلوبة فقط؛ الإرسال والتثبيت وإدارة المواضيع صلاحيات مختلفة. Topics اختيارية حسب المنتج. لا تفترض أن أي بوت خارجي مناسب لجمع معرّفات مجموعة خاصة.

البوت المدير يتلقى رسائل المجموعة وفق قواعد Telegram دون الحاجة تلقائيًا إلى تعطيل Privacy Mode. راجع [خصوصية البوت](https://core.telegram.org/bots/features#privacy-mode) بدلاً من تغييرها عشوائيًا.

## قراءة المعرّفات من بوتك

أثناء إعداد مصرح به، أرسل رسائل تجريبية غير حساسة من الحساب البشري إلى البوت خاصًا، ثم إلى المجموعة وكل موضوع مطلوب. نسّق مع أي برنامج يستخدم تحديثات البوت؛ لا تشغّل قارئًا منافسًا عشوائيًا ولا تحذف تحديثات مشروع عامل.

المثال التالي يطلب الرمز مخفيًا ويطبع المعرّفات فقط. يتصل بـTelegram عند تشغيله؛ لم يُشغّل أثناء تحرير هذا الدليل.

```python
import getpass
import json
import urllib.request

bot_token = getpass.getpass('Bot token (hidden): ').strip()

def api(method):
    request = urllib.request.Request(
        'https://api.telegram.org/bot' + bot_token + '/' + method,
        data=b'', method='POST')
    with urllib.request.urlopen(request, timeout=20) as response:
        payload = json.load(response)
    if not payload.get('ok'):
        raise RuntimeError('Telegram request failed')
    return payload['result']

try:
    print('Bot ID, not your personal ID:', api('getMe')['id'])
    updates = api('getUpdates')
    if not updates:
        print('No updates: send fresh setup messages and check polling/webhook setup.')
    for update in updates:
        message = update.get('message')
        if not message:
            continue
        print('Chat type:', message.get('chat', {}).get('type'))
        print('Chat ID:', message.get('chat', {}).get('id'))
        sender = message.get('from', {})
        print('Sender user ID:', sender.get('id'))
        print('Sender is bot:', sender.get('is_bot', False))
        print('Topic ID:', message.get('message_thread_id', '(absent)'))
except Exception:
    # Raw URL/exception output can expose the token.
    print('Could not read IDs. Check token, network, and webhook/polling settings.')
```

استخدم مرسل رسالة شخصية لتحديد المدير؛ الإرسال كمدير مجهول أو باسم قناة قد يعرض هوية أخرى. `getUpdates` لا يعمل مع Webhook مفعّل، وقد تكون التحديثات غير متاحة بسبب قارئ آخر. لا تعطل Webhook أو تمسح الطابور دون فهم الخدمة العاملة. [Bot API](https://core.telegram.org/bots/api#getupdates).

## روابط الرسائل

في رابط Supergroup خاص توضيحي:

```text
https://t.me/c/1234567890/57
```

`1234567890` جزء هوية المجموعة و`57` رقم الرسالة. صيغة Bot API للمجموعة في هذا المثال هي `-1001234567890`. لا تضف `-100` إلى Chat ID جاهز من API مرة ثانية، ولا تطبق هذا التحويل على مستخدم أو رابط دعوة أو مجموعة عامة ذات اسم مستخدم.

قد يظهر موضوع هكذا:

```text
https://t.me/c/1234567890/42/57
https://t.me/c/1234567890/57?thread=42
```

`42` الموضوع و`57` الرسالة؛ آخر رقم ليس موضوعًا تلقائيًا. إذا لم يتضح الموضوع، استخدم `message_thread_id`. الأرقام أمثلة مصطنعة. [صيغ المعرّفات](https://core.telegram.org/api/bots/ids)، [روابط الرسائل](https://core.telegram.org/api/links#message-links).

## الإعداد والانضمام وتغيير الرمز

فرّق بين إنشاء مشروع والانضمام إلى مشروع موجود. إذا كان التطبيق يدعم ملف اتصال محميًا، فامتلاكه لا يمنح الإدارة تلقائيًا؛ تحقق حيًا من الهوية والصلاحيات أسفل واجهة المستخدم. لا تضع رموز البوت أو مفتاح البيانات في APK أو `local.properties` أو سجل Git أو ملفات البيانات العادية.

تعريف General/موضوع فارغ تابع للتطبيق؛ في المصدر تُترك حقول الموضوع فارغة بدل كتابة `0`. معرّف الموضوع مرتبط بمجموعته؛ لا تنقل رقمًا من مجموعة أخرى. إذا كان البروتوكول يعتمد رسالة مثبتة، فلا تستبدلها برسالة عادية لتجربة الإعداد.

تغيير الرمز في إعداد محلي لا يلغيه لدى Telegram. عند التسرب، ألغِ/جدّد عبر BotFather، ثم تحقق من اتصال **البوت نفسه** واحفظه ووزع ملف الانضمام المحدّث وفق المنتج. حافظ على مفتاح البيانات والسجلات والإيصالات؛ لا تقبل تبديل مجموعة/مواضيع/مفتاح مختلف بلا مسار انتقال مصرح به. أرسل كلمة مرور ملف الاتصال منفصلة واحفظ نسخة استعادة محمية.

مصدر الاستخلاص وحدوده: [خريطة المصادر](../../library/guide-sources-and-checks.md#historical-project-extraction). لم تتغير أي محادثة أو رمز أو تثبيت أو إعداد حي.
