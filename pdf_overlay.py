#!/usr/bin/env python3
"""
PDF Overlay Tool - Наложение одного PDF изображения на другое
"""

from pypdf import PdfReader, PdfWriter, Transformation
from pathlib import Path
import argparse


class PDFOverlay:
    """Класс для работы с наложением PDF файлов"""

    def __init__(self, base_pdf: str, overlay_pdf: str):
        """
        Инициализация с базовым и накладываемым PDF

        Args:
            base_pdf: Путь к основному PDF файлу
            overlay_pdf: Путь к накладываемому PDF файлу
        """
        self.base_pdf = Path(base_pdf)
        self.overlay_pdf = Path(overlay_pdf)

        if not self.base_pdf.exists():
            raise FileNotFoundError(f"Базовый PDF не найден: {base_pdf}")
        if not self.overlay_pdf.exists():
            raise FileNotFoundError(f"Накладываемый PDF не найден: {overlay_pdf}")

    def overlay_on_all_pages(self, output_path: str,
                            position: str = "center",
                            scale: float = 1.0,
                            opacity: float = 1.0):
        """
        Наложить overlay PDF на все страницы базового PDF

        Args:
            output_path: Путь для сохранения результата
            position: Позиция наложения ('center', 'top-left', 'top-right', 'bottom-left', 'bottom-right')
            scale: Масштаб накладываемого изображения (1.0 = 100%)
            opacity: Прозрачность (от 0.0 до 1.0)
        """
        reader_base = PdfReader(self.base_pdf)
        reader_overlay = PdfReader(self.overlay_pdf)
        writer = PdfWriter()

        # Берем первую страницу overlay PDF
        overlay_page = reader_overlay.pages[0]

        # Применяем к каждой странице базового PDF
        for page_num, page in enumerate(reader_base.pages):
            # Получаем размеры
            base_width = float(page.mediabox.width)
            base_height = float(page.mediabox.height)
            overlay_width = float(overlay_page.mediabox.width) * scale
            overlay_height = float(overlay_page.mediabox.height) * scale

            # Вычисляем позицию
            x, y = self._calculate_position(
                position, base_width, base_height,
                overlay_width, overlay_height
            )

            # Создаем трансформацию для наложения
            transformation = Transformation().scale(scale).translate(x, y)

            # Накладываем overlay
            page.merge_transformed_page(overlay_page, transformation)

            writer.add_page(page)

        # Сохраняем результат
        with open(output_path, 'wb') as output_file:
            writer.write(output_file)

        print(f"✓ PDF создан: {output_path}")
        print(f"  Обработано страниц: {len(reader_base.pages)}")

    def overlay_on_specific_pages(self, output_path: str,
                                  pages: list,
                                  position: str = "center",
                                  scale: float = 1.0):
        """
        Наложить overlay PDF на конкретные страницы

        Args:
            output_path: Путь для сохранения результата
            pages: Список номеров страниц (начиная с 1)
            position: Позиция наложения
            scale: Масштаб
        """
        reader_base = PdfReader(self.base_pdf)
        reader_overlay = PdfReader(self.overlay_pdf)
        writer = PdfWriter()

        overlay_page = reader_overlay.pages[0]

        for page_num, page in enumerate(reader_base.pages, start=1):
            if page_num in pages:
                base_width = float(page.mediabox.width)
                base_height = float(page.mediabox.height)
                overlay_width = float(overlay_page.mediabox.width) * scale
                overlay_height = float(overlay_page.mediabox.height) * scale

                x, y = self._calculate_position(
                    position, base_width, base_height,
                    overlay_width, overlay_height
                )

                transformation = Transformation().scale(scale).translate(x, y)
                page.merge_transformed_page(overlay_page, transformation)

            writer.add_page(page)

        with open(output_path, 'wb') as output_file:
            writer.write(output_file)

        print(f"✓ PDF создан: {output_path}")
        print(f"  Наложение применено на страницы: {pages}")

    @staticmethod
    def _calculate_position(position: str, base_width: float, base_height: float,
                           overlay_width: float, overlay_height: float) -> tuple:
        """Вычислить координаты x, y для заданной позиции"""
        positions = {
            'center': (
                (base_width - overlay_width) / 2,
                (base_height - overlay_height) / 2
            ),
            'top-left': (0, base_height - overlay_height),
            'top-right': (base_width - overlay_width, base_height - overlay_height),
            'bottom-left': (0, 0),
            'bottom-right': (base_width - overlay_width, 0),
            'top-center': (
                (base_width - overlay_width) / 2,
                base_height - overlay_height
            ),
            'bottom-center': (
                (base_width - overlay_width) / 2,
                0
            ),
        }

        return positions.get(position, positions['center'])


def main():
    parser = argparse.ArgumentParser(
        description='Наложение одного PDF изображения на другое',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры использования:
  # Наложить watermark на все страницы по центру
  python pdf_overlay.py document.pdf watermark.pdf -o output.pdf

  # Наложить с масштабом 50% в правом нижнем углу
  python pdf_overlay.py document.pdf logo.pdf -o output.pdf -p bottom-right -s 0.5

  # Наложить только на страницы 1, 3, 5
  python pdf_overlay.py document.pdf stamp.pdf -o output.pdf --pages 1 3 5
        """
    )

    parser.add_argument('base_pdf', help='Основной PDF файл')
    parser.add_argument('overlay_pdf', help='Накладываемый PDF файл')
    parser.add_argument('-o', '--output', required=True, help='Выходной PDF файл')
    parser.add_argument('-p', '--position',
                       choices=['center', 'top-left', 'top-right', 'bottom-left',
                               'bottom-right', 'top-center', 'bottom-center'],
                       default='center',
                       help='Позиция наложения (по умолчанию: center)')
    parser.add_argument('-s', '--scale', type=float, default=1.0,
                       help='Масштаб (1.0 = 100%%, по умолчанию: 1.0)')
    parser.add_argument('--pages', type=int, nargs='+',
                       help='Номера страниц для наложения (по умолчанию: все)')

    args = parser.parse_args()

    try:
        overlay = PDFOverlay(args.base_pdf, args.overlay_pdf)

        if args.pages:
            overlay.overlay_on_specific_pages(
                args.output,
                args.pages,
                args.position,
                args.scale
            )
        else:
            overlay.overlay_on_all_pages(
                args.output,
                args.position,
                args.scale
            )

    except Exception as e:
        print(f"✗ Ошибка: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
