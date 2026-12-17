# Maintaining Plasticity in Deep Continual Learning

Shibhansh Dohare, J. Fernando Hernandez-Garcia, Parash Rahman, A. Rupam Mahmood, Richard S. Sutton · arXiv 2023 · [arXiv 2306.13812](https://arxiv.org/abs/2306.13812) · [Полный текст](https://arxiv.org/pdf/2306.13812)

**Continual RL · Continual Backprop** · Пластичность

## Проблема

Низкая ошибка на текущей задаче не гарантирует, что после многих обновлений сеть сможет освоить следующую.

## Главная идея

Поддерживать приток новых признаков, заменяя малую долю наименее полезных зрелых нейронов.

## Как устроен подход

Алгоритм ведёт скользящие оценки полезности и возраста. Новые признаки получают время на развитие. Среди зрелых выбирают слабые, переинициализируют входы и обнуляют выходные связи. Процедура работает во время обучения без полного сброса сети.

```mermaid
flowchart TD
A["Возраст и полезность"] --> B["Отбор зрелых признаков"] --> C["Постепенное обновление"]
```

## Формулы и обозначения

Запись для разбора метода в упрощённых обозначениях.

$$
m_t=\rho N_{\mathrm{eligible}}
$$

**Учебный пример.** Это ожидаемый объём замены. При 500 зрелых единицах и ρ=0,001 на шаг приходится 0,5 единицы, то есть примерно одна замена за два шага при накоплении дробной части.

## Результаты и вывод

**Последовательная классификация и Slippery Ant.** В длинных сериях задач авторы показывают сохранение пластичности. На с. 38 начинается отдельная проверка в RL со сменой трения у Ant.

**Ограничение.** Основной массив экспериментов относится к обучению с учителем. Сохранение обучаемости и сохранение старой политики требуют разных проверок.

## Пояснения к понятиям

<details><summary>Забывание и потеря пластичности</summary>

Сохранность оценивают возвратом к прежней задаче без дообучения. Для пластичности сравнивают скорость освоения новой задачи с агентом той же архитектуры со свежими весами. Идеально замороженная политика может ничего не забывать и при этом перестать осваивать новое.

</details>

## Материалы первоисточника

<details><summary>Страница 6 из 44 · открыть изображение</summary>

[Перейти к странице 6 в PDF](https://arxiv.org/pdf/2306.13812#page=6)

![Страница 6 работы Continual Backprop](source/219-006.jpg)

</details>

**Сопоставить методы** · [217 · ReDo](../reader/217.html) · [218 · CReLU в continual RL](../reader/218.html) · [221 · CPR](../reader/221.html) · [90 · Spectral Collapse Drives Loss of Plasticity in Deep Continual Learning](../reader/90.html) · [200 · Maintaining Plasticity in Continual Learning via Regenerative Regularization](../reader/200.html) · [204 · Parseval Regularization for Continual Reinforcement Learning](../reader/204.html) · [205 · Preserving Plasticity in Continual Learning via Dynamical Isometry](../reader/205.html) · [206 · Mitigating Plasticity Loss in Continual Reinforcement Learning by Reducing Churn](../reader/206.html)

[Карта направлений](../RL-2026.html) · [Все работы](../index.html#r219)
