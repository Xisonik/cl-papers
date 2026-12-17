# Loss of Plasticity in Continual Deep Reinforcement Learning

Zaheer Abbas, Rosie Zhao, Joseph Modayil, Adam White, Marlos C. Machado · arXiv 2023 · [arXiv 2303.07507](https://arxiv.org/abs/2303.07507) · [Полный текст](https://arxiv.org/pdf/2303.07507)

**Continual RL · CReLU в continual RL** · Пластичность

## Проблема

При повторном появлении игры агент со временем всё хуже осваивает её заново.

## Главная идея

Отследить прохождение градиента и сохранить сигналы для обоих знаков входа.

## Как устроен подход

Обычный ReLU на отрицательной стороне обнуляет и выход, и локальную производную. CReLU помещает положительную и отрицательную части в разные каналы. Для ненулевого входа хотя бы один путь остаётся активным.

```mermaid
flowchart TD
A["Вход слоя"] --> B["Два знаковых канала"] --> C["Обратное распространение градиента"]
```

## Формулы и обозначения

Запись для разбора метода в упрощённых обозначениях.

$$
f(x)=(\max(0,x),\max(0,-x))
$$

**Учебный пример.** Для x=−3 получается (0,3). Производная второго канала равна −1. Если следующие веса равны нулю, одного открытого пути всё же недостаточно для полезного обновления.

## Результаты и вывод

**Rainbow на Atari.** На последовательностях игр и режимов Atari авторы связывают снижение обучаемости с разрежением активаций. В длительных запусках до двух миллиардов взаимодействий исследуется эффект CReLU.

**Ограничение.** При сохранении числа входных каналов размер выхода удваивается. Сравнение архитектур требует учёта числа параметров.

## Пояснения к понятиям

<details><summary>Забывание и потеря пластичности</summary>

Сохранность оценивают возвратом к прежней задаче без дообучения. Для пластичности сравнивают скорость освоения новой задачи с агентом той же архитектуры со свежими весами. Идеально замороженная политика может ничего не забывать и при этом перестать осваивать новое.

</details>

## Материалы первоисточника

<details><summary>Страница 2 из 17 · открыть изображение</summary>

[Перейти к странице 2 в PDF](https://arxiv.org/pdf/2303.07507#page=2)

![Страница 2 работы CReLU в continual RL](source/218-002.jpg)

</details>

**Сопоставить методы** · [217 · ReDo](../reader/217.html) · [219 · Continual Backprop](../reader/219.html) · [221 · CPR](../reader/221.html) · [90 · Spectral Collapse Drives Loss of Plasticity in Deep Continual Learning](../reader/90.html) · [200 · Maintaining Plasticity in Continual Learning via Regenerative Regularization](../reader/200.html) · [204 · Parseval Regularization for Continual Reinforcement Learning](../reader/204.html) · [205 · Preserving Plasticity in Continual Learning via Dynamical Isometry](../reader/205.html) · [206 · Mitigating Plasticity Loss in Continual Reinforcement Learning by Reducing Churn](../reader/206.html)

[Карта направлений](../RL-2026.html) · [Все работы](../index.html#r218)
