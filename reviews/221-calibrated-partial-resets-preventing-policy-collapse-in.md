# Calibrated Partial Resets: Preventing Policy Collapse in Continual Reinforcement Learning

Luc McCutcheon, Evangelos Chatzaroulas, Saber Fallah · arXiv 2026 · [arXiv 2607.24996](https://arxiv.org/abs/2607.24996) · [Полный текст](https://arxiv.org/pdf/2607.24996)

**Continual RL · CPR** · Пластичность

## Проблема

Полная замена нейрона может резко разрушить уже работающую политику.

## Главная идея

Частично возвращать веса к начальным значениям с силой, зависящей от полезности нейрона.

## Как устроен подход

Для слоя нормируют полезность и сглаживают её во времени. Чем меньше вклад нейрона, тем сильнее его параметры смещаются в сторону инициализации. Полезные признаки получают более слабое возмущение.

```mermaid
flowchart TD
A["Полезность по слою"] --> B["Индивидуальная доля сброса"] --> C["Частичный возврат к началу"]
```

## Формулы и обозначения

Запись для разбора метода в упрощённых обозначениях.

$$
w'_i=(1-\alpha_i)w_i+\alpha_i w_i^{(0)}
$$

**Учебный пример.** При текущем весе 2, исходном 0,5 и доле возврата 0,2 получится 1,7. Полный сброс вернул бы 0,5, изменив сигнал в пять раз сильнее.

## Результаты и вывод

**SlipperyAnt, Continual MetaWorld, MinAtar.** По данным препринта, среди сравниваемых методов CPR один избежал коллапса политики за 400 млн шагов SlipperyAnt. Авторы также исследовали чувствительность к интенсивности сброса.

**Ограничение.** Более активное обновление может снизить пиковое качество. Результат ограничен протестированными агентами и режимами смены задач.

## Пояснения к понятиям

<details><summary>Забывание и потеря пластичности</summary>

Сохранность оценивают возвратом к прежней задаче без дообучения. Для пластичности сравнивают скорость освоения новой задачи с агентом той же архитектуры со свежими весами. Идеально замороженная политика может ничего не забывать и при этом перестать осваивать новое.

</details>

## Материалы первоисточника

<details><summary>Страница 2 из 26 · открыть изображение</summary>

[Перейти к странице 2 в PDF](https://arxiv.org/pdf/2607.24996#page=2)

![Страница 2 работы CPR](source/221-002.jpg)

</details>

**Сопоставить методы** · [217 · ReDo](../reader/217.html) · [218 · CReLU в continual RL](../reader/218.html) · [219 · Continual Backprop](../reader/219.html) · [90 · Spectral Collapse Drives Loss of Plasticity in Deep Continual Learning](../reader/90.html) · [200 · Maintaining Plasticity in Continual Learning via Regenerative Regularization](../reader/200.html) · [204 · Parseval Regularization for Continual Reinforcement Learning](../reader/204.html) · [205 · Preserving Plasticity in Continual Learning via Dynamical Isometry](../reader/205.html) · [206 · Mitigating Plasticity Loss in Continual Reinforcement Learning by Reducing Churn](../reader/206.html)

[Карта направлений](../RL-2026.html) · [Все работы](../index.html#r221)
