import os
import unittest

from src.aircraft_monitor.aeroplane import Aeroplane
from src.aircraft_monitor.savers import JSONSaver


class TestJSONSaver(unittest.TestCase):
    FILENAME = "test_aeroplanes.json"

    def setUp(self):
        # Используем отдельный файл в data/
        self.saver = JSONSaver(self.FILENAME)
        self.saver._data = []  # очищаем содержимое
        if os.path.exists(self.saver.filepath):
            os.remove(self.saver.filepath)

    def tearDown(self):
        if os.path.exists(self.saver.filepath):
            os.remove(self.saver.filepath)

    def test_add_and_retrieve(self):
        p = Aeroplane("abc", "TST", "Russia", 200, 10000)
        self.saver.add_aeroplane(p)
        self.assertEqual(len(self.saver._data), 1)
        res = self.saver.get_aeroplanes(origin_country="Russia")
        self.assertEqual(len(res), 1)

    def test_delete(self):
        p = Aeroplane("abc", "TST", "Russia", 200, 10000)
        self.saver.add_aeroplane(p)
        self.saver.delete_aeroplane(p)
        self.assertEqual(len(self.saver._data), 0)

    def test_duplicate_addition(self):
        p = Aeroplane("abc", "TST", "Russia", 200, 10000)
        self.saver.add_aeroplane(p)
        self.saver.add_aeroplane(p)
        self.assertEqual(len(self.saver._data), 1)

    def test_persistence(self):
        p = Aeroplane("xyz", "SAVE", "France", 150, 5000)
        self.saver.add_aeroplane(p)
        # Создаём новый объект, он должен загрузить данные
        new_saver = JSONSaver(self.FILENAME)
        self.assertEqual(len(new_saver._data), 1)
        self.assertEqual(new_saver._data[0].icao24, "xyz")
