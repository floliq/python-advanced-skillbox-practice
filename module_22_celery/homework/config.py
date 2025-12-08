"""
В этом файле будут секретные данные

Для создания почтового сервиса воспользуйтесь следующими инструкциями

- Yandex: https://yandex.ru/support/mail/mail-clients/others.html
- Google: https://support.google.com/mail/answer/7126229?visit_id=638290915972666565-928115075
"""

import os

from dotenv import load_dotenv

load_dotenv()

# https://yandex.ru/support/mail/mail-clients/others.html

# IMAGES SETTINGS
UPLOAD_FOLDER = "./uploads/images"
ALLOWED_EXTENSIONS = ["jpg", "png", "jpeg", "gif"]

# SMTP
SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = os.getenv("SMTP_PORT")
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
