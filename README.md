╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        🎬  MEDIA DOWNLOADER BOT  📥                          ║
║                                                              ║
║     Telegram-бот для скачивания видео с YouTube и TikTok     ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

🤖 О проекте
──────────────────────────────────────────────────────────────

Telegram-бот для скачивания видео с YouTube и TikTok.
Позволяет выбрать качество видео или скачать аудио в формате MP3.


✨ Возможности
──────────────────────────────────────────────────────────────

  🎥  Скачивание видео с YouTube и TikTok
  🎚️  Выбор доступного качества видео до 4к
  🎵  Скачивание аудио в формате MP3
  ⚡  Автоматический выбор лучшего качества для YouTube Shorts и TikTok
  📦  Отправка файлов размером до 2 ГБ (c Telegram Premium до 4ГБ) через локальный Bot API
  🧹  Удаление временных файлов после отправки


📋 Что понадобится
──────────────────────────────────────────────────────────────

  🐍  Python 3.14
  🎞️  FFmpeg
  🔑  Токен бота от @BotFather
  🪪  Telegram API ID и API Hash
  🖥️  Локальный Telegram Bot API Server


📦 Установка
──────────────────────────────────────────────────────────────

1️⃣  Склонируйте репозиторий и перейдите в папку проекта:

    git clone ССЫЛКА_НА_РЕПОЗИТОРИЙ
    cd НАЗВАНИЕ_ПРОЕКТА

2️⃣  Создайте виртуальное окружение:

    python -m venv .venv

3️⃣  Активируйте его.

    Linux / macOS:
    source .venv/bin/activate

    Windows:
    .venv\Scripts\activate

4️⃣  Установите зависимости:

    pip install -r requirements.txt

5️⃣  Установите FFmpeg и проверьте, что он доступен:

    ffmpeg -version


⚙️ Настройка бота
──────────────────────────────────────────────────────────────

Создайте файл .env в корне проекта:

    TOKEN=ваш_токен_бота
    LOCAL_BOT_API_URL=http://127.0.0.1:8081

  ⚠️  Токен можно получить у @BotFather.
      Не публикуйте файл .env и не добавляйте его в открытый репозиторий!


🖥️ Локальный Telegram Bot API
──────────────────────────────────────────────────────────────

Стандартный облачный Bot API ограничивает размер отправляемых файлов.
Локальный сервер позволяет отправлять файлы размером до 2000 МБ 📤


🔐 Получите API ID и API Hash
──────────────────────────────────────────────────────────────

  1️⃣  Перейдите на my.telegram.org и войдите в аккаунт Telegram
  2️⃣  Откройте раздел API development tools
  3️⃣  Создайте приложение
  4️⃣  Сохраните api_id и api_hash

  ℹ️  API ID и API Hash — это НЕ токен бота.
      Для запуска сервера нужны оба значения.


🐧 Установите Bot API на Linux (Ubuntu / Debian)
──────────────────────────────────────────────────────────────

1️⃣  Установите необходимые пакеты:

    sudo apt update
    sudo apt install -y git cmake g++ make libssl-dev zlib1g-dev gperf

2️⃣  Скачайте исходный код:

    git clone --recursive https://github.com/tdlib/telegram-bot-api.git
    cd telegram-bot-api

3️⃣  Соберите сервер:

    cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
    cmake --build build -j 2

4️⃣  Установите исполняемый файл:

    sudo install -m 755 build/telegram-bot-api /usr/local/bin/telegram-bot-api


🔄 Первый переход с облачного Bot API на локальный
──────────────────────────────────────────────────────────────

Вызовите logOut:

    curl "https://api.telegram.org/bot<ТОКЕН>/logOut"

Замените <ТОКЕН> на токен своего бота.

Затем запустите локальный сервер, подставив свои API ID и API Hash:

    telegram-bot-api \
      --api-id=ВАШ_API_ID \
      --api-hash=ВАШ_API_HASH \
      --local \
      --http-ip-address=127.0.0.1 \
      --http-port=8081

  ✅  Сервер будет доступен по адресу http://127.0.0.1:8081

  📚  Исходный код и дополнительные инструкции:
      tdlib/telegram-bot-api


🪟 Windows и macOS
──────────────────────────────────────────────────────────────

Инструкции по сборке сервера для Windows и macOS доступны
в официальном репозитории Telegram Bot API.

После сборки запустите сервер с параметрами:
--api-id, --api-hash, --local и --http-port=8081


🚀 Запуск бота
──────────────────────────────────────────────────────────────

Сначала запустите локальный Bot API Server, затем в папке проекта
выполните:

    python bot.py


☁️ Запуск на VPS
──────────────────────────────────────────────────────────────

На Ubuntu или Debian бот и Bot API можно настроить как службы systemd.
Тогда они будут работать после закрытия SSH-сессии и перезагрузки сервера.


━━━ 1️⃣ Подготовьте проект ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Загрузите проект на сервер:

    git clone ССЫЛКА_НА_ВАШ_РЕПОЗИТОРИЙ
    cd НАЗВАНИЕ_ПРОЕКТА

Создайте виртуальное окружение, установите зависимости и FFmpeg,
затем настройте .env по инструкциям выше.

Узнайте полный путь к проекту:

    pwd

  ℹ️  В примерах ниже используется /home/ubuntu/media-bot.
      Замените этот путь и имя пользователя на свои.


━━━ 2️⃣ Создайте службу Bot API ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Откройте файл службы:

    sudo nano /etc/systemd/system/telegram-bot-api.service

Добавьте в него:

    [Unit]
    Description=Local Telegram Bot API
    After=network-online.target
    Wants=network-online.target

    [Service]
    User=ubuntu
    WorkingDirectory=/home/ubuntu
    ExecStart=/usr/local/bin/telegram-bot-api --api-id=ВАШ_API_ID --api-hash=ВАШ_API_HASH --local --http-ip-address=127.0.0.1 --http-port=8081
    Restart=always
    RestartSec=5

    [Install]
    WantedBy=multi-user.target

  ✏️  Замените ubuntu на имя своего пользователя,
      а ВАШ_API_ID и ВАШ_API_HASH — на свои значения.


━━━ 3️⃣ Создайте службу бота ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Откройте файл службы:

    sudo nano /etc/systemd/system/media-bot.service

Добавьте в него:

    [Unit]
    Description=Media Downloader Bot
    After=network-online.target telegram-bot-api.service
    Requires=telegram-bot-api.service

    [Service]
    User=ubuntu
    WorkingDirectory=/home/ubuntu/media-bot
    ExecStart=/home/ubuntu/media-bot/.venv/bin/python main.py
    Restart=always
    RestartSec=5

    [Install]
    WantedBy=multi-user.target

  ✏️  Укажите имя пользователя и пути, которые соответствуют
      вашему серверу и папке проекта.


━━━ 4️⃣ Запустите службы ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Примените настройки и запустите обе службы:

    sudo systemctl daemon-reload
    sudo systemctl enable --now telegram-bot-api
    sudo systemctl enable --now media-bot


📊 Проверить состояние служб
──────────────────────────────────────────────────────────────

    sudo systemctl status telegram-bot-api
    sudo systemctl status media-bot


📜 Посмотреть логи
──────────────────────────────────────────────────────────────

    journalctl -u media-bot -f

    journalctl -u telegram-bot-api -f


🔁 Обновление кода
──────────────────────────────────────────────────────────────

После обновления кода перезапустите бота:

    sudo systemctl restart media-bot


🔒 Безопасность
──────────────────────────────────────────────────────────────

Открывать порт 8081 для внешних подключений не нужно: бот и Bot API
работают на одном сервере и обмениваются данными через 127.0.0.1.


╔══════════════════════════════════════════════════════════════╗
║   💚  Готово! Приятного использования!  💚                    ║
╚══════════════════════════════════════════════════════════════╝
# Media-Downloader-Bot
