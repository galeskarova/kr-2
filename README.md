# ✈️ Aircraft Monitor — Мониторинг самолётов в реальном времени

Курсовой проект по интеграции с внешними API. Приложение позволяет получать данные о воздушных судах, находящихся над территорией выбранной страны, используя сервисы [Nominatim](https://nominatim.org/) (геокодирование) и [OpenSky Network](https://opensky-network.org/) (данные о самолётах).

## 📦 Требования

- Python **3.8+** (рекомендуется 3.11+)
- Установленный менеджер пакетов `pip`
- Виртуальное окружение (рекомендуется `venv`)

## 🚀 Установка

### 1. Клонирование репозитория
git clone https://github.com/galeskarova/kr-2

2. Создание и активация виртуального окружения

Linux/macOS:

python3 -m venv venv
source venv/bin/activate

Windows:

python -m venv venv
venv\Scripts\activate
3. Установка проекта и зависимостей


pip install -e ".[dev]"



## 🧪Тестирование

Запуск тестов с покрытием

pytest

Отчёт о покрытии будет выведен прямо в терминал. Также можно сгенерировать HTML‑отчёт:

pytest --cov=src/aircraft_monitor --cov-report=html

Откройте htmlcov/index.html в браузере.


🔧 Используемые API
Nominatim — сервис геокодирования OpenStreetMap.
Используется для получения географических границ страны (boundingbox).
Документация: https://nominatim.org/release-docs/develop/api/Search/

OpenSky Network — открытые данные о воздушном движении.
Позволяет получать информацию о самолётах в реальном времени по координатам области.
Документация: https://openskynetwork.github.io/opensky-api/rest.html

👤 Автор
ФИО: galeskarova (Скороходова Анастасия)

Email: konstantinskorohodov84@gmail.com
