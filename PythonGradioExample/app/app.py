
import gradio as gr
import model_func as mf

def check_values(a, b, c, d, e, f):
    """
    Проверка значений для модели
    :param val_1: Кол-во спален в доме
    :param val_2: Кол-во ванных комнат в доме
    :param val_3: жилая площадь дома в квадратных футах
    :param val_4: общая оценка качества постройки и участка по системе округа Кинг (шкала от 1 до 13, где более высокое число означает более высокое качество материалов и архитектуры)
    :param val_5: жилая площадь дома над уровнем земли (без учета площади подвала) в квадратных футах
    :param val_6: средняя жилая площадь 15 ближайших соседних домов в квадратных футах
    :return: Возвращает функции predict (Предсказания стоимости логарифма цены), create_plot ( Рисует диаграмму рассеивания целевого и главного признака жилая площадь дома в квадратных футах), create_bonus_plots (Рисует диаграммы рассеивания нескольких признаков bedrooms, sqft_living15, grade, sqft_above)
    """


     # raise gr.Error вызовывает всплывающеее окно с ошибкой
    if a is None or b is None or c is None or d is None or e is None or f is None:
        raise gr.Error("Заполните все поля")

    if a < 0:
        raise gr.Error("Количество спален должно быть положительным числом")

    if b < 0:
        raise gr.Error("Количество ванных комнат должно быть положительным числом")

    if c < 0:
        raise gr.Error("Жилая площадь должна быть положительным числом")

    if d < 1 or d > 13 or d % 1 != 0:
        raise gr.Error("Оценка качества должна быть целым числом от 1 до 13")

    if e < 0:
        raise gr.Error("Площадь над уровнем земли должна быть положительным числом")

    if f < 0:
        raise gr.Error("Средняя жилая площадь соседних домов должна быть положительным числом")

    return (
        mf.predict(a, b, c, d, e, f),
        mf.create_plot(a, b, c, d, e, f),
        mf.create_bonus_plots(a, b, c, d, e, f)
    )



with gr.Blocks(gr.themes.Monochrome()) as form:
    gr.Markdown("# Предсказание стоимости дома")
    gr.Markdown(r"""
    $$
    y = 11.2 - 2.98x_1 - 1.79x_2 + 3.09x_3 + 1.83x_4 - 1.42x_5 + 9.96x_6
    $$
    **R² модели = 0.5752**
    """)
    inputs = [
        gr.Number(label="Количество спален",minimum=0),
        gr.Number(label="Количество ванных комнат",minimum=0),
        gr.Number(label="Жилая площадь дома",minimum=0),
        gr.Number(label="Оценка качества дома", minimum=0, maximum=13),
        gr.Number(label="Жилая площадь над уровнем земли", minimum=0),
        gr.Number(label="Средняя площадь участков соседей", minimum=0)
    ]
    outputs = [
        gr.Number(label="Предсказанный логарифм стоимости"),
        gr.Plot(label="Диаграмма рассеяния"),
        gr.Plot(label="Диаграммы рассеивания значимых признаков")
    ]
    button = gr.Button("Предсказать")
    button.click(
        fn=check_values,
        inputs=inputs,
        outputs=outputs
    )


form.launch()
