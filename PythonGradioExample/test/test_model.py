import sys
import os
import pytest

sys.path.append(os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "app")
))


import model_func as mf

def test_predict():
    """
    Проверяет, что модель возвращает ожидаемый результат
    на фиксированном наборе входных данных.
    """

    # Фиксированные входные данные
    result = mf.predict(3, 2, 2000, 7, 1800, 1900)

    # Ожидаемый результат
    expected = 12.9

    # Проверяем результат с небольшой погрешностью
    assert result == pytest.approx(expected, abs=0.01)