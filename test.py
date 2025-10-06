import os
from tinydb import TinyDB

DB_PATH = 'db.json'

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

db = TinyDB(DB_PATH)

db.table('_default').insert({'name': 'Тест', 'param': 'value'})

templates = db.table('_default').all()
print('Обновленная таблица _default:', templates)