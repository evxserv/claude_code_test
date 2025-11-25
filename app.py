#!/usr/bin/env python3
"""
PDF Overlay Web Service - REST API для наложения PDF изображений
"""

from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from pdf_overlay import PDFOverlay
import tempfile
import os
from pathlib import Path
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)

# Конфигурация
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB
ALLOWED_EXTENSIONS = {'pdf'}


def allowed_file(filename):
    """Проверка расширения файла"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/health', methods=['GET'])
def health_check():
    """Проверка работоспособности сервиса"""
    return jsonify({
        'status': 'ok',
        'service': 'PDF Overlay Service',
        'version': '1.0.0'
    })


@app.route('/overlay', methods=['POST'])
def overlay_pdf():
    """
    Наложение одного PDF на другой

    Form-data параметры:
    - base_pdf (file, required): Основной PDF файл
    - overlay_pdf (file, required): Накладываемый PDF файл
    - position (string, optional): Позиция наложения
        (center, top-left, top-right, bottom-left, bottom-right, top-center, bottom-center)
        По умолчанию: center
    - scale (float, optional): Масштаб (1.0 = 100%). По умолчанию: 1.0
    - pages (string, optional): Номера страниц через запятую (например: "1,3,5")
        Если не указано - наложение на все страницы

    Возвращает: PDF файл с наложением
    """

    # Проверка наличия файлов
    if 'base_pdf' not in request.files:
        return jsonify({'error': 'Отсутствует файл base_pdf'}), 400

    if 'overlay_pdf' not in request.files:
        return jsonify({'error': 'Отсутствует файл overlay_pdf'}), 400

    base_file = request.files['base_pdf']
    overlay_file = request.files['overlay_pdf']

    # Проверка имён файлов
    if base_file.filename == '':
        return jsonify({'error': 'Не указано имя файла base_pdf'}), 400

    if overlay_file.filename == '':
        return jsonify({'error': 'Не указано имя файла overlay_pdf'}), 400

    # Проверка расширений
    if not allowed_file(base_file.filename):
        return jsonify({'error': 'base_pdf должен быть PDF файлом'}), 400

    if not allowed_file(overlay_file.filename):
        return jsonify({'error': 'overlay_pdf должен быть PDF файлом'}), 400

    # Получение параметров
    position = request.form.get('position', 'center')

    # Валидация позиции
    valid_positions = ['center', 'top-left', 'top-right', 'bottom-left',
                      'bottom-right', 'top-center', 'bottom-center']
    if position not in valid_positions:
        return jsonify({
            'error': f'Недопустимая позиция. Доступные: {", ".join(valid_positions)}'
        }), 400

    # Получение масштаба
    try:
        scale = float(request.form.get('scale', 1.0))
        if scale <= 0 or scale > 10:
            return jsonify({'error': 'Масштаб должен быть от 0 до 10'}), 400
    except ValueError:
        return jsonify({'error': 'Некорректное значение scale'}), 400

    # Получение списка страниц (опционально)
    pages_str = request.form.get('pages', '')
    pages = None
    if pages_str:
        try:
            pages = [int(p.strip()) for p in pages_str.split(',')]
            if any(p < 1 for p in pages):
                return jsonify({'error': 'Номера страниц должны быть положительными'}), 400
        except ValueError:
            return jsonify({'error': 'Некорректный формат списка страниц'}), 400

    # Создание временных файлов
    temp_dir = tempfile.mkdtemp()

    try:
        # Сохранение загруженных файлов
        base_path = os.path.join(temp_dir, secure_filename(base_file.filename))
        overlay_path = os.path.join(temp_dir, secure_filename(overlay_file.filename))
        output_path = os.path.join(temp_dir, 'output.pdf')

        base_file.save(base_path)
        overlay_file.save(overlay_path)

        # Выполнение наложения
        overlay_obj = PDFOverlay(base_path, overlay_path)

        if pages:
            overlay_obj.overlay_on_specific_pages(
                output_path,
                pages=pages,
                position=position,
                scale=scale
            )
        else:
            overlay_obj.overlay_on_all_pages(
                output_path,
                position=position,
                scale=scale
            )

        # Отправка результата
        return send_file(
            output_path,
            mimetype='application/pdf',
            as_attachment=True,
            download_name='overlayed.pdf'
        )

    except FileNotFoundError as e:
        return jsonify({'error': f'Файл не найден: {str(e)}'}), 404

    except Exception as e:
        return jsonify({'error': f'Ошибка обработки: {str(e)}'}), 500

    finally:
        # Очистка временных файлов
        try:
            import shutil
            shutil.rmtree(temp_dir)
        except Exception:
            pass


@app.route('/', methods=['GET'])
def index():
    """Информация об API"""
    return jsonify({
        'service': 'PDF Overlay Service',
        'version': '1.0.0',
        'endpoints': {
            '/health': {
                'method': 'GET',
                'description': 'Проверка работоспособности сервиса'
            },
            '/overlay': {
                'method': 'POST',
                'description': 'Наложение PDF',
                'parameters': {
                    'base_pdf': 'PDF файл (обязательно)',
                    'overlay_pdf': 'PDF файл для наложения (обязательно)',
                    'position': 'Позиция: center, top-left, top-right, bottom-left, bottom-right, top-center, bottom-center (опционально, по умолчанию: center)',
                    'scale': 'Масштаб от 0 до 10 (опционально, по умолчанию: 1.0)',
                    'pages': 'Номера страниц через запятую, например: "1,3,5" (опционально)'
                }
            }
        },
        'example': {
            'curl': 'curl -X POST http://localhost:5000/overlay -F "base_pdf=@document.pdf" -F "overlay_pdf=@watermark.pdf" -F "position=center" -F "scale=0.5" -o result.pdf'
        }
    })


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'

    print("=" * 60)
    print("PDF Overlay Web Service")
    print("=" * 60)
    print(f"Сервис запущен на http://localhost:{port}")
    print(f"API документация: http://localhost:{port}/")
    print(f"Health check: http://localhost:{port}/health")
    print("=" * 60)

    app.run(host='0.0.0.0', port=port, debug=debug)
