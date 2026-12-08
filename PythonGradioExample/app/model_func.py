import pickle
import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Загружаем модель
model_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "LinRegHousePrice_6_param_sklearn_ver_1.9.1__pickle_ver_5.0.pk1"
)
with open(model_path, "rb") as file:
    Lin_Reg = pickle.load(file)



def predict(val_1, val_2, val_3, val_4, val_5, val_6):
    """Функция предсказания логарифма цены дома
    :param val_1: Кол-во спален в доме
    :param val_2: Кол-во ванных комнат в доме
    :param val_3: жилая площадь дома в квадратных футах
    :param val_4: общая оценка качества постройки и участка по системе округа Кинг (шкала от 1 до 13, где более высокое число означает более высокое качество материалов и архитектуры)
    :param val_5: жилая площадь дома над уровнем земли (без учета площади подвала) в квадратных футах
    :param val_6: средняя жилая площадь 15 ближайших соседних домов в квадратных футах
    :return: Возвращает логарифмическую стоимость жилья
    """

    values = [[val_1, val_2, val_3, val_4, val_5, val_6]]
    result = Lin_Reg.predict(values)
    return float(result[0])



# Загружаем исходные данные
data_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "data_6_param.csv"
)

data = pd.read_csv(data_path)

# Значения
X = data[[
    "bedrooms",
    "bathrooms",
    "sqft_living",
    "grade",
    "sqft_above",
    "sqft_living15"
]]

# Целевая переменная
y = data["price_ln"]

def create_plot(val_1, val_2, val_3, val_4, val_5, val_6):
    """
    Рисует диаграмму рассеивания целевого и главного признака жилая площадь дома в квадратных футах
    :param val_1: Кол-во спален в доме
    :param val_2: Кол-во ванных комнат в доме
    :param val_3: жилая площадь дома в квадратных футах
    :param val_4: общая оценка качества постройки и участка по системе округа Кинг (шкала от 1 до 13, где более высокое число означает более высокое качество материалов и архитектуры)
    :param val_5: жилая площадь дома над уровнем земли (без учета площади подвала) в квадратных футах
    :param val_6: средняя жилая площадь 15 ближайших соседних домов в квадратных футах
    :return: Возвращает график рассеивания
    """

    x_train = X["sqft_living"] # Признак который отвевачает за X
    plt.figure(figsize=(8, 5))
    plt.scatter(x_train, y, color="blue", label="Обучающие данные")
    plt.scatter(val_3, predict(
        val_1, val_2, val_3, val_4, val_5, val_6
    ), color="red", s=100, label="Ваш дом")
    plt.xlabel("жилая площадь дома в квадратных футах")
    plt.ylabel("Логарифм стоимости дома")
    plt.title("Диаграмма рассеяния")
    plt.legend()
    plt.grid()
    return plt.gcf()

def create_bonus_plots(val_1, val_2, val_3, val_4, val_5, val_6):
    """
    Рисует диаграммы рассеивания нескольких признаков
    :param val_1: Кол-во спален в доме
    :param val_2: Кол-во ванных комнат в доме
    :param val_3: жилая площадь дома в квадратных футах
    :param val_4: общая оценка качества постройки и участка по системе округа Кинг (шкала от 1 до 13, где более высокое число означает более высокое качество материалов и архитектуры)
    :param val_5: жилая площадь дома над уровнем земли (без учета площади подвала) в квадратных футах
    :param val_6: средняя жилая площадь 15 ближайших соседних домов в квадратных футах
    :return: Возвращает графики рассеивания
    """

    fig, axes = plt.subplots(2, 1, figsize=(12, 8))

    values_plots = [
        ("sqft_living15", val_6),
        ("grade", val_4),
    ]
    pred = predict(val_1, val_2, val_3, val_4, val_5, val_6)

    for ax, (name, value) in zip(axes.flatten(), values_plots):
        ax.scatter(X[name], y, color="blue", label="Обучающие данные")
        ax.scatter(value, pred, color="red", marker="*", s=150,
                   label="Ваш дом")
        x_line = np.linspace(X[name].min(), X[name].max(), 100)
        user_values = [val_1, val_2, val_3, val_4, val_5, val_6]
        line_data = pd.DataFrame(
            [user_values] * 100,
            columns=X.columns
        )
        line_data[name] = x_line
        y_line = Lin_Reg.predict(line_data)
        ax.plot(x_line, y_line, color="green", label="Линия регрессии")
        ax.set_xlabel(name)
        ax.set_ylabel("Логарифм стоимости")
        ax.legend()
        ax.grid()
    plt.tight_layout()
    return fig


def create_bonus_plots_change(val_1, val_2, val_3, val_4, val_5, val_6):
    """
    Рисует диаграммы рассеивания нескольких признаков 
    """

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    values_plots = [
        ("bedrooms", val_1),
        ("sqft_living15", val_6),
        ("grade", val_4),
        ("sqft_above", val_5)
    ]

    pred = predict(val_1, val_2, val_3, val_4, val_5, val_6)

    for ax, (name, value) in zip(axes.flatten(), values_plots):

        # Обучающие данные
        ax.scatter(X[name], y, color="blue", label="Обучающие данные")

        # Точка пользователя
        ax.scatter(value, pred, color="red", marker="*", s=150,
                   label="Ваш дом")

        # Находим минимальное и максимальное значения признака
        x_min = X[name].min()
        x_max = X[name].max()

        # Строим линию между минимальным и максимальным значениями
        x_line = np.array([x_min, x_max])

        # Вычисляем коэффициенты прямой по обучающим данным
        k, b = np.polyfit(X[name], y, 1)

        # Рассчитываем значения линии
        y_line = k * x_line + b

        # Рисуем линию
        ax.plot(x_line, y_line, color="green", label="Линия регрессии")

        ax.set_xlabel(name)
        ax.set_ylabel("Логарифм стоимости")
        ax.legend()
        ax.grid()

    plt.tight_layout()
    return fig
