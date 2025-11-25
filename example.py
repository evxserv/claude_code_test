#!/usr/bin/env python3
"""
Пример использования PDF Overlay Tool через Python API
"""

from pdf_overlay import PDFOverlay


def example_1():
    """Пример 1: Наложение водяного знака на все страницы"""
    print("Пример 1: Водяной знак на все страницы")

    overlay = PDFOverlay("document.pdf", "watermark.pdf")
    overlay.overlay_on_all_pages(
        "output_watermarked.pdf",
        position="center",
        scale=0.7
    )


def example_2():
    """Пример 2: Логотип в углу"""
    print("\nПример 2: Логотип в правом нижнем углу")

    overlay = PDFOverlay("document.pdf", "logo.pdf")
    overlay.overlay_on_all_pages(
        "output_with_logo.pdf",
        position="bottom-right",
        scale=0.25
    )


def example_3():
    """Пример 3: Штамп на конкретных страницах"""
    print("\nПример 3: Штамп на первой и последней страницах")

    overlay = PDFOverlay("document.pdf", "stamp.pdf")
    overlay.overlay_on_specific_pages(
        "output_stamped.pdf",
        pages=[1, 10],  # Первая и 10-я страницы
        position="top-right",
        scale=0.4
    )


def example_4():
    """Пример 4: Несколько позиций"""
    print("\nПример 4: Демонстрация разных позиций")

    positions = [
        ("center", "output_center.pdf"),
        ("top-left", "output_top_left.pdf"),
        ("top-right", "output_top_right.pdf"),
        ("bottom-left", "output_bottom_left.pdf"),
        ("bottom-right", "output_bottom_right.pdf"),
    ]

    for position, output_file in positions:
        print(f"  Создание {output_file} с позицией {position}")
        overlay = PDFOverlay("document.pdf", "overlay.pdf")
        overlay.overlay_on_all_pages(
            output_file,
            position=position,
            scale=0.3
        )


if __name__ == "__main__":
    print("=" * 60)
    print("Примеры использования PDF Overlay Tool")
    print("=" * 60)

    # Раскомментируйте нужный пример:

    # example_1()
    # example_2()
    # example_3()
    # example_4()

    print("\nДля запуска примеров раскомментируйте нужную функцию")
    print("и убедитесь, что у вас есть необходимые PDF файлы.")
