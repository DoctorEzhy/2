import sys
import argparse
import re
import os
from tinydb import TinyDB
from tinydb.storages import JSONStorage

DB_PATH = 'db.json'

class UTF8JSONStorage(JSONStorage):
    def __init__(self, stream, **kwargs):
        super().__init__(stream, encoding='utf-8', **kwargs)

if not os.path.exists(DB_PATH):
    with open(DB_PATH, 'w', encoding='utf-8') as f:
        f.write('{"_default": []}')  # Пустой список шаблонов

db = TinyDB(DB_PATH, storage=UTF8JSONStorage)

templates = db.table('_default').all()

def detect_type(value):
    if re.match(r'^\+7 \d{3} \d{3} \d{2} \d{2}$', value):
        return 'phone'
    if re.match(r'^(\d{2}\.\d{2}\.\d{4}|\d{4}-\d{2}-\d{2})$', value):
        return 'date'
    if re.match(r"[^@]+@[^@]+\.[^@]+", value):
        return 'email'
    return 'text'

def find_template_by_params(fields):
    for template in templates:
        template_fields = {k: v for k, v in template.items() if k != 'name'}
        if all(k in fields for k in template_fields):
            match = True
            for key, expected_type in template_fields.items():
                val = fields[key]
                val_type = detect_type(val)
                if val_type != expected_type:
                    match = False
                    break
            if match:
                return template.get('name')
    return None

def main():
    parser = argparse.ArgumentParser(description='Поиск шаблона по параметрам')
    parser.add_argument('command', choices=['get_tpl'])
    parser.add_argument('--имя', type=str)
    parser.add_argument('--email', type=str)
    parser.add_argument('--телефон', type=str)
    parser.add_argument('--template_id', type=str, help='ID шаблона в базе (или имя шаблона)')

    args = parser.parse_args()

    params = {k: v for k, v in vars(args).items() if v is not None and k not in ['command', 'template_id']}

    print('Переданные параметры:', params)

    if args.command == 'get_tpl':

        if args.template_id:
            selected_template = None
            for tpl in templates:
                if tpl.get('name') == args.template_id:
                    selected_template = tpl
                    break
            if selected_template:
                print(f"Выбран шаблон: {selected_template['name']}")
                print(f"Параметры шаблона: {selected_template}")
            else:
                print('Шаблон с таким именем не найден.')
                return
        else:
            result = find_template_by_params(params)
            if result:
                print(f"Найден шаблон: {result}")
            else:
                detected_types = {k: detect_type(v) for k, v in params.items()}
                print('Типы переданных параметров:', detected_types)
                print('Переданные параметры:', params)

if __name__ == '__main__':
    main()