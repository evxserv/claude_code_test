# PDF Overlay Tool

Инструмент для наложения одного PDF изображения на другое. Поддерживает наложение водяных знаков, логотипов, штампов и других изображений на PDF документы.

## Возможности

- ✓ Наложение PDF на все страницы документа
- ✓ Наложение на конкретные страницы
- ✓ Настройка позиции (центр, углы, верх/низ)
- ✓ Масштабирование накладываемого изображения
- ✓ Простой интерфейс командной строки
- ✓ **REST API сервис для интеграции**

## Установка

```bash
pip install -r requirements.txt
```

## Использование

### Базовое использование

Наложить watermark на все страницы:

```bash
python pdf_overlay.py document.pdf watermark.pdf -o output.pdf
```

### Позиционирование

Доступные позиции:
- `center` - по центру (по умолчанию)
- `top-left` - верхний левый угол
- `top-right` - верхний правый угол
- `top-center` - по центру сверху
- `bottom-left` - нижний левый угол
- `bottom-right` - нижний правый угол
- `bottom-center` - по центру снизу

Пример:

```bash
python pdf_overlay.py document.pdf logo.pdf -o output.pdf -p bottom-right
```

### Масштабирование

Уменьшить размер накладываемого изображения до 50%:

```bash
python pdf_overlay.py document.pdf stamp.pdf -o output.pdf -s 0.5
```

Увеличить до 150%:

```bash
python pdf_overlay.py document.pdf watermark.pdf -o output.pdf -s 1.5
```

### Наложение на конкретные страницы

Наложить только на страницы 1, 3 и 5:

```bash
python pdf_overlay.py document.pdf stamp.pdf -o output.pdf --pages 1 3 5
```

## Примеры использования

### 1. Водяной знак по центру на всех страницах

```bash
python pdf_overlay.py contract.pdf watermark.pdf -o contract_watermarked.pdf -s 0.7
```

### 2. Логотип в правом нижнем углу

```bash
python pdf_overlay.py presentation.pdf logo.pdf -o branded.pdf -p bottom-right -s 0.3
```

### 3. Штамп "Утверждено" на первой странице

```bash
python pdf_overlay.py document.pdf approved_stamp.pdf -o approved.pdf --pages 1
```

## Использование как библиотека

```python
from pdf_overlay import PDFOverlay

# Создать объект для работы с PDF
overlay = PDFOverlay("document.pdf", "watermark.pdf")

# Наложить на все страницы
overlay.overlay_on_all_pages(
    "output.pdf",
    position="center",
    scale=0.5
)

# Или наложить на конкретные страницы
overlay.overlay_on_specific_pages(
    "output.pdf",
    pages=[1, 2, 3],
    position="bottom-right",
    scale=0.3
)
```

## Использование как веб-сервис (REST API)

### Запуск сервиса

```bash
# Установить зависимости
pip install -r requirements.txt

# Запустить сервер
python app.py
```

Сервер запустится на `http://localhost:5000`

### API Endpoints

#### GET /health
Проверка работоспособности сервиса

```bash
curl http://localhost:5000/health
```

#### POST /overlay
Наложение PDF файлов

**Параметры (multipart/form-data):**
- `base_pdf` (file, обязательно) - Основной PDF файл
- `overlay_pdf` (file, обязательно) - Накладываемый PDF файл
- `position` (string, опционально) - Позиция наложения: `center`, `top-left`, `top-right`, `bottom-left`, `bottom-right`, `top-center`, `bottom-center`. По умолчанию: `center`
- `scale` (float, опционально) - Масштаб от 0 до 10. По умолчанию: `1.0`
- `pages` (string, опционально) - Номера страниц через запятую, например: `"1,3,5"`. Если не указано - наложение на все страницы

**Примеры использования:**

```bash
# Базовое использование - наложение на все страницы по центру
curl -X POST http://localhost:5000/overlay \
  -F "base_pdf=@document.pdf" \
  -F "overlay_pdf=@watermark.pdf" \
  -o result.pdf

# С указанием позиции и масштаба
curl -X POST http://localhost:5000/overlay \
  -F "base_pdf=@document.pdf" \
  -F "overlay_pdf=@logo.pdf" \
  -F "position=bottom-right" \
  -F "scale=0.3" \
  -o branded.pdf

# Наложение только на определенные страницы
curl -X POST http://localhost:5000/overlay \
  -F "base_pdf=@document.pdf" \
  -F "overlay_pdf=@stamp.pdf" \
  -F "pages=1,5,10" \
  -F "position=top-right" \
  -F "scale=0.4" \
  -o stamped.pdf
```

**Пример с Python (requests):**

```python
import requests

# Подготовка файлов и параметров
files = {
    'base_pdf': open('document.pdf', 'rb'),
    'overlay_pdf': open('watermark.pdf', 'rb')
}

data = {
    'position': 'center',
    'scale': 0.5,
    'pages': '1,3,5'  # опционально
}

# Отправка запроса
response = requests.post('http://localhost:5000/overlay', files=files, data=data)

# Сохранение результата
if response.status_code == 200:
    with open('result.pdf', 'wb') as f:
        f.write(response.content)
    print("PDF успешно создан!")
else:
    print(f"Ошибка: {response.json()}")
```

**Пример с JavaScript (fetch):**

```javascript
const formData = new FormData();
formData.append('base_pdf', basePdfFile);
formData.append('overlay_pdf', overlayPdfFile);
formData.append('position', 'center');
formData.append('scale', '0.5');
// formData.append('pages', '1,3,5'); // опционально

fetch('http://localhost:5000/overlay', {
  method: 'POST',
  body: formData
})
  .then(response => response.blob())
  .then(blob => {
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'result.pdf';
    a.click();
  });
```

### Переменные окружения

- `PORT` - Порт для запуска сервиса (по умолчанию: 5000)
- `DEBUG` - Режим отладки (по умолчанию: False)

```bash
# Запуск на порту 8080 в режиме отладки
PORT=8080 DEBUG=true python app.py
```

### Деплой на Heroku

Проект готов к деплою на Heroku. Все необходимые файлы уже настроены:
- `Procfile` - конфигурация для запуска веб-сервера
- `runtime.txt` - версия Python
- `requirements.txt` - зависимости проекта

**Шаги для деплоя:**

1. Установите Heroku CLI и войдите в аккаунт:
```bash
heroku login
```

2. Создайте новое приложение на Heroku:
```bash
heroku create your-pdf-overlay-service
```

3. Задеплойте приложение:
```bash
git push heroku main
```

Или если вы работаете с веткой:
```bash
git push heroku your-branch:main
```

4. Проверьте статус и откройте приложение:
```bash
heroku logs --tail
heroku open
```

**Использование задеплоенного API:**

```bash
# Замените your-app-name на имя вашего приложения
curl -X POST https://your-app-name.herokuapp.com/overlay \
  -F "base_pdf=@document.pdf" \
  -F "overlay_pdf=@watermark.pdf" \
  -F "position=center" \
  -F "scale=0.5" \
  -o result.pdf
```

**Примечание:** Heroku автоматически установит переменную окружения `PORT`, поэтому дополнительная настройка не требуется.

## Требования

- Python 3.7+
- pypdf >= 4.0.0
- Pillow >= 10.0.0
- Flask >= 3.0.0 (для веб-сервиса)
- Flask-CORS >= 4.0.0 (для веб-сервиса)
- gunicorn >= 21.2.0 (для продакшен деплоя)

## Лицензия

MIT
