# PDF Overlay Tool

Инструмент для наложения одного PDF изображения на другое. Поддерживает наложение водяных знаков, логотипов, штампов и других изображений на PDF документы.

## Возможности

- ✓ Наложение PDF на все страницы документа
- ✓ Наложение на конкретные страницы
- ✓ Настройка позиции (центр, углы, верх/низ)
- ✓ Масштабирование накладываемого изображения
- ✓ Простой интерфейс командной строки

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

## Требования

- Python 3.7+
- pypdf >= 4.0.0
- Pillow >= 10.0.0

## Лицензия

MIT
