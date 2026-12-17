# HyperMask: Adaptive Hypernetwork-based Masks for Continual Learning

Kamil Książek, Przemysław Spurek · 2025

Строка **94** · PDF статьи.

[Публикация](https://arxiv.org/pdf/2310.00113) · [Ссылка из исходной таблицы](https://arxiv.org/abs/2310.00113) · [Сохранённый PDF](../articles/094.pdf)

## Проблема

Как хранить много разреженных решений, если отдельная полная маска на каждую задачу тоже расходует память?

## Главная идея

HyperMask использует гиперсеть, чтобы присвоить каждой задаче полудвоичную маску одной целевой сети.

## Как устроен подход

Гиперсеть получает код задачи и порождает значения маски. Отсечение малых значений управляет разреженностью. Затем общая сеть вычисляет ответ с фильтрованными весами. Для старых кодов регуляризуют выходы гиперсети, чтобы не потерять прежние подсети.

Гиперсеть разворачивает небольшой код задачи в значения маски. Порог задаётся по распределению модулей самих значений. Выжившие коэффициенты сохраняют амплитуду, поэтому могут и ослаблять, и усиливать базовые веса.

```mermaid
flowchart TD
  n0["Идентификатор или оценка задачи"]
  n1["гиперсеть"]
  n2["маска"]
  n3["целевая подсеть"]
  n0 --> n1 --> n2 --> n3
```

[С. 8 · рис. 3, 4 · табл. 2](../articles/094.pdf#page=8)

![С. 8 · рис. 3, 4 · табл. 2](source/094-008.jpg)

## Формулы и обозначения

$f_t(x)=f(x;\theta\odot m_t)$, $m_t=H_\Phi(e_t,p)$. $x$ — вход, $e_t$ — код задачи, $p$ — параметр разреженности, $H_\Phi$ — гиперсеть, $\theta$ — общие веса. Один и тот же вес может иметь разные множители в разных задачах.

[Математический раздел первоисточника, Target network](https://arxiv.org/html/2310.00113#S3.Ex7)

### Связь величин и смысл вычисления

$$
m_j=w_j\mathbf1[\lvert w_j\rvert>c],\quad c=P_p(\lvert w\rvert),\quad W_{{\rm eff},j}=\theta_jm_j
$$

$w$ — выход гиперсети, $P_p$ — процентиль, $\theta$ — базовые веса. При первой задаче целевой процентиль наращивают с ходом обучения. При совпадающих значениях на пороге фактическая доля нулей может быть больше заданной.

## Результаты и вывод

В абляции с обучаемой целевой сетью тестовая точность первой задачи снизилась с 81,0% до 75,7% после последующих задач. При фиксированной целевой сети снижение было меньше. Это иллюстрирует, почему важно отдельно проверять сохранность общих весов и самих масок.

Стабильный код задачи ещё не гарантирует прежний результат. Измениться могут как гиперсеть, так и базовые веса. При анализе абляций нужно различать защиту генератора и защиту общей сети.

[Результат и условия сравнения, с. 8](../articles/094.pdf#page=8)

Для обучаемой ResNet-18 на CIFAR-100 точность первой задачи после второго этапа составляла 79,8%, после шестого 77,1%, после девятого 75,0%. На последнем этапе произошло небольшое восстановление. Потеря распределялась между переключениями, а не произошла за один раз. На рис. 3 приведены средние пяти запусков. При сопоставлении с таблицей 1 существенно, что там идентификатор задачи известен. [С. 7](../articles/094.pdf#page=7) · [С. 8](../articles/094.pdf#page=8)

## Пояснения к понятиям

Это учебные примеры для чтения обзора. Числа в них иллюстрируют расчёт и не являются результатами эксперимента.

<details><summary>Как различить удержание навыка, перенос и пластичность</summary>

Возьмём два задания A и B. После первого этапа успех на A равен 0,9. После второго он равен 0,7 на A и 0,8 на B. Тогда итоговое среднее равно 0,75, а забывание A относительно окончания первого этапа — 0,2. Если в статье за ориентир взят лучший результат за всю историю, число может измениться.

$$
F_A=R_{AA}-R_{AB},\qquad FT_B=\frac{A_B-A_B^0}{1-A_B^0},\qquad A_B=\frac1T\int_0^T p_B(t)\,dt.
$$

В $R_{ij}$ первая координата обозначает проверяемую задачу, вторая — последний завершённый этап. $p_B$ — успех при освоении B, $T$ — бюджет, верхний ноль означает отдельное обучение с нуля. При площадях 0,6 и 0,5 перенос равен 0,2. Та же итоговая точка 0,8 совместима и с отрицательным переносом, если в начале агент долго не учился.

**Как проверять пластичность.** Сравнивают, как быстро последовательный агент и свежая копия осваивают следующую задачу при одинаковом бюджете. Замороженный агент может получить нулевое забывание и ничего не освоить. Ноль по метрике забывания возможен также у агента, который не решил первую задачу с самого начала. Поэтому эти три оценки читают совместно.

</details>

<details><summary>Нейрон, связь, маска и градиент — четыре разные величины</summary>

$$
h_j=\sigma\left(\sum_i W_{ji}x_i+b_j\right),\quad M=m_{\rm out}m_{\rm in}^\top,\quad \tilde W=W\odot M .
$$

Вход $x_i$ связан с выходом $h_j$ числом $W_{ji}$. $b_j$ — смещение, $\sigma$ — нелинейность. При двоичных масках нейронов связь участвует в пути, только если включены оба конца. Внешнее произведение двух столбцов даёт матрицу. Поэлементное произведение $\odot$ сохраняет её размерность.

**Пример.** Если в каждом из двух слоёв выбрано по 304 единицы из 1024, в полностью соединённом переходе активны $304^2=92\,416$ связей из $1\,048\,576$, то есть около 8,81%. Это не доля активных параметров всей сети. Первый и последний слои, смещения и пересечения с другими задачами считаются отдельно.

**Заморозка.** При вычислении $\tilde W x$ сохранённый вес влияет на ответ. Запрет обновления означает $\Delta W_{ji}=0$. Коэффициент перед $W_{ji}$ в прямом проходе регулирует силу вклада. Для оптимизатора с инерцией или отдельным затуханием нулевой текущий градиент ещё не гарантирует нулевого изменения. Проверять нужно фактически сохранённые числа после шага.

</details>

<details><summary>Ранг, сингулярные числа и направления обучения</summary>

$$
W=U\operatorname{diag}(\sigma_j)V^\top,\qquad Wv_j=\sigma_j u_j.
$$

Входное направление $v_j$ переводится в выходное $u_j$ и растягивается в $\sigma_j$ раз. Нулевое сингулярное число означает утраченное направление. При равной размерности все $\sigma_j=1$ сохраняют длины. Для прямоугольной матрицы важно, с какой стороны строят матрицу Грама.

**Пример.** Матрица с сингулярными числами 1 и 0,01 имеет алгебраический ранг два, но ослабляет второе направление в сто раз. Повторение в трёх одинаково ориентированных слоях даёт коэффициент $10^{-6}$. Обратный градиент проходит через транспонированные производные с теми же сингулярными числами.

**Где измеряют ранг.** У весов он характеризует линейное преобразование. У матрицы активаций он зависит ещё и от входных данных. У матрицы Грама градиентов он описывает, сколько независимых изменений ответов доступно локально. Эти три ранга не взаимозаменяемы.

</details>

## Материалы первоисточника

<details><summary>Математические записи по разделам статьи</summary>

В приложении сохранён порядок блоков веб-версии, включая вспомогательные выражения. Ссылки ведут к исходным определениям. Если запись не удалось перенести, оставлена ссылка. Номера блоков могут отличаться от нумерации уравнений PDF.

**Problem statement**

[Блок 1 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex1)

$$
\boldsymbol{\theta}^{*}=\operatorname*{arg\,min}\limits_{\boldsymbol{\theta}}\frac{1}{n_{t}}\sum_{i=1}^{n_{t}}\mathcal{L}\big(f(\boldsymbol{x_{i,t}};\boldsymbol{\theta})\big),
$$

**Hypernetwork**

[Блок 2 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex2)

$$
\mathcal{H}(\boldsymbol{e}_{t};\boldsymbol{\Phi})=\boldsymbol{\theta}_{t}.
$$

[Блок 3 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex3)

$$
f_{\boldsymbol{\theta}_{t}}=f(\cdot;\boldsymbol{\theta}_{t})=f\big(\cdot;H(\boldsymbol{e}_{t};\boldsymbol{\Phi})\big).
$$

**Mask creation**

[Блок 4 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex4)

[Блок 5 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex5)

[Блок 6 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex6)

$$
\mathcal{H}(\mathbf{e}_{t},p;\boldsymbol{\Phi})=\sigma_{p}\big(:,\mathcal{H}(\mathbf{e}_{t};\boldsymbol{\Phi})\big)=\boldsymbol{m}_{t};
$$

**Target network**

[Блок 7 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex7)

$$
f(\cdot;\boldsymbol{\theta}\odot\boldsymbol{m}_{t})=f\big(\cdot;\boldsymbol{\theta}\odot\mathcal{H}(\mathbf{e}_{t},p;\boldsymbol{\Phi})\big),
$$

[Блок 8 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex8)

$$
\mathcal{L}_{regularizer}=\sum_{t=1}^{T-1}\sum_{i=1}^{|X_{t}|}\|f(\mathbf{x}_{i,t};\boldsymbol{\theta}^{*}\odot\boldsymbol{m}^{*}_{t})-f(\mathbf{x}_{i,t};\boldsymbol{\theta}\odot\boldsymbol{m}_{t})\|^{2},
$$

[Блок 9 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex9)

$$
\mathcal{L}_{output}(\boldsymbol{\Phi}^{*},\boldsymbol{\Phi},\Delta\boldsymbol{\Phi},\{\mathbf{e}_{t}\})=\frac{1}{T-1}\sum_{t=1}^{T-1}\|\mathcal{H}(\mathbf{e}_{t},0;\boldsymbol{\Phi}^{*})-\mathcal{H}(\mathbf{e}_{t},0;\boldsymbol{\Phi}+\Delta\boldsymbol{\Phi})\|^{2},
$$

[Блок 10 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex10)

$$
\mathcal{L}_{target}(\boldsymbol{\theta}^{*}_{t},\boldsymbol{\theta}_{t})=\|\boldsymbol{\theta}^{*}_{t}-\boldsymbol{\theta}_{t}\|_{1},
$$

[Блок 11 в первоисточнике](https://arxiv.org/html/2310.00113#S3.Ex12)

$$
\mathcal{L}=\mathcal{L}_{current}+\beta\cdot\mathcal{L}_{output}+\mathbb{1}(\boldsymbol{\theta}_{train}\mathrm{~is~True})\cdot\lambda\cdot\mathcal{L}_{target},
$$

**Appendix C Appendix: Backward transfer**

[Блок 12 в первоисточнике](https://arxiv.org/html/2310.00113#A3.Ex13)

$$
BWT=\frac{1}{T-1}\sum^{T-1}_{i=1}A_{T,i}-A_{i,i},
$$

****

[Блок 13 в первоисточнике](https://arxiv.org/html/2310.00113#A4.Ex14)

$$
\mathrm{AVG}=\frac{1}{5}\sum\limits_{j=1}^{5}\mathrm{Acc_{j}},
$$

**Appendix F Appendix: Importance of the trainable MLP’s target network in HyperMask**

[Блок 14 в первоисточнике](https://arxiv.org/html/2310.00113#A6.Ex15)

$$
D_{i,j}^{l_{k}}=\sum\limits_{w\in l_{k}}|w_{i}-w_{j}|,
$$

**G.1 HyperMask + ENT**

[Блок 15 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex16)

$$
\boldsymbol{\psi}_{i}(\boldsymbol{x})=\mathrm{Softmax}\big(f\big(\boldsymbol{x},\mathcal{H}(\boldsymbol{e}_{i},\Phi)\big)\big),
$$

[Блок 16 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex17)

$$
\psi_{i}^{ENT}(\boldsymbol{x})=-\sum\nolimits_{j=1}^{C}\big(\psi_{i}(\boldsymbol{x})[j]\cdot\log\big(\psi_{i}(\boldsymbol{x})[j]\big)\big),
$$

[Блок 17 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex18)

$$
t^{\star}=\operatorname*{arg\,min}\limits_{i=1,2,...,t}\big(\psi_{i}^{ENT}(\boldsymbol{x})\big).
$$

[Блок 18 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex19)

$$
c^{\star}=\operatorname*{arg\,max}\limits_{j=1,2,...,C}\big(\psi_{t^{\star}}(\boldsymbol{x})[j]\big).
$$

**G.2 HyperMask + FeCAM**

[Блок 19 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex20)

$$
\boldsymbol{\tilde{X}}^{t}=f\big(\boldsymbol{X}_{train}^{t},\mathcal{H}(\boldsymbol{e}_{t},\Phi)\big).
$$

[Блок 20 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex21)

$$
\boldsymbol{\mu}_{c}=\frac{1}{|\boldsymbol{X}_{c}|}\sum\limits_{\boldsymbol{x}\in\boldsymbol{X}_{c}}\boldsymbol{x},
$$

[Блок 21 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex22)

$$
(\boldsymbol{\Sigma}_{c})_{s}=\boldsymbol{\Sigma}_{c}+D_{1}\boldsymbol{I}+D_{2}(\boldsymbol{1}-\boldsymbol{I}),
$$

[Блок 22 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex23)

$$
(\tilde{\boldsymbol{\Sigma}}_{c})_{s}[i,j]=\dfrac{({\boldsymbol{\Sigma}}_{c})_{s}[i,j]}{\sqrt{({\boldsymbol{\Sigma}}_{c})_{s}[i,i]}\cdot\sqrt{({\boldsymbol{\Sigma}}_{c})_{s}[j,j]}},
$$

[Блок 23 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex24)

$$
\boldsymbol{\phi}_{i}(\boldsymbol{x})=f\big(\boldsymbol{x},\mathcal{H}(\boldsymbol{e}_{i},\Phi)\big).
$$

[Блок 24 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex25)

$$
d_{M}\big(\boldsymbol{\phi}_{i}(\boldsymbol{x}),\boldsymbol{\mu}_{c}\big)=\bigg(\frac{\boldsymbol{\phi}_{i}(\boldsymbol{x})}{\lVert\boldsymbol{\phi}_{i}(\boldsymbol{x})\rVert_{2}}-\frac{\boldsymbol{\mu}_{c}}{\lVert\boldsymbol{\mu}_{c}\rVert_{2}}\bigg)^{\top}(\tilde{\boldsymbol{\Sigma}}_{c})^{-1}_{s}\bigg(\frac{\boldsymbol{\phi}_{i}(\boldsymbol{x})}{\lVert\boldsymbol{\phi}_{i}(\boldsymbol{x})\rVert_{2}}-\frac{\boldsymbol{\mu}_{c}}{\lVert\boldsymbol{\mu}_{c}\rVert_{2}}\bigg),
$$

[Блок 25 в первоисточнике](https://arxiv.org/html/2310.00113#A7.Ex26)

$$
c^{\star}=\operatorname*{arg\,min}\limits_{c=1,2,...,|\boldsymbol{\mu}|}\bigg(\min\limits_{i=1,2,...,t}d_{M}\left(\boldsymbol{\phi}_{i}(\boldsymbol{x}),\boldsymbol{\mu}_{c}\right)\bigg),
$$

</details>

Нажмите на строку, чтобы увидеть страницу с подписями, шкалами и обозначениями. Ссылка над изображением открывает соответствующее место в PDF.

<details><summary>С. 2 · рис. 1 · обозначения</summary>

[С. 2 · рис. 1 · обозначения](../articles/094.pdf#page=2)

![С. 2 · рис. 1 · обозначения](source/094-002.jpg)

</details>

<details><summary>С. 4 · обозначения</summary>

[С. 4 · обозначения](../articles/094.pdf#page=4)

![С. 4 · обозначения](source/094-004.jpg)

</details>

<details><summary>С. 5 · обозначения</summary>

[С. 5 · обозначения](../articles/094.pdf#page=5)

![С. 5 · обозначения](source/094-005.jpg)

</details>

<details><summary>С. 6 · рис. 2 · табл. 1 · обозначения</summary>

[С. 6 · рис. 2 · табл. 1 · обозначения](../articles/094.pdf#page=6)

![С. 6 · рис. 2 · табл. 1 · обозначения](source/094-006.jpg)

</details>

<details><summary>С. 9 · рис. 5 · табл. 2 · обозначения</summary>

[С. 9 · рис. 5 · табл. 2 · обозначения](../articles/094.pdf#page=9)

![С. 9 · рис. 5 · табл. 2 · обозначения](source/094-009.jpg)

</details>

<details><summary>С. 12 · обозначения</summary>

[С. 12 · обозначения](../articles/094.pdf#page=12)

![С. 12 · обозначения](source/094-012.jpg)

</details>

<details><summary>С. 13 · табл. 3, 4 · обозначения</summary>

[С. 13 · табл. 3, 4 · обозначения](../articles/094.pdf#page=13)

![С. 13 · табл. 3, 4 · обозначения](source/094-013.jpg)

</details>

<details><summary>С. 14 · рис. 6, 7 · табл. 4 · обозначения</summary>

[С. 14 · рис. 6, 7 · табл. 4 · обозначения](../articles/094.pdf#page=14)

![С. 14 · рис. 6, 7 · табл. 4 · обозначения](source/094-014.jpg)

</details>

<details><summary>С. 15 · рис. 8, 9, 10 · обозначения</summary>

[С. 15 · рис. 8, 9, 10 · обозначения](../articles/094.pdf#page=15)

![С. 15 · рис. 8, 9, 10 · обозначения](source/094-015.jpg)

</details>

<details><summary>С. 16 · рис. 11</summary>

[С. 16 · рис. 11](../articles/094.pdf#page=16)

![С. 16 · рис. 11](source/094-016.jpg)

</details>

<details><summary>С. 17 · обозначения</summary>

[С. 17 · обозначения](../articles/094.pdf#page=17)

![С. 17 · обозначения](source/094-017.jpg)

</details>

<details><summary>С. 18 · обозначения</summary>

[С. 18 · обозначения](../articles/094.pdf#page=18)

![С. 18 · обозначения](source/094-018.jpg)

</details>

<details><summary>С. 19 · рис. 12</summary>

[С. 19 · рис. 12](../articles/094.pdf#page=19)

![С. 19 · рис. 12](source/094-019.jpg)

</details>

<details><summary>С. 20 · рис. 13 · табл. 5 · обозначения</summary>

[С. 20 · рис. 13 · табл. 5 · обозначения](../articles/094.pdf#page=20)

![С. 20 · рис. 13 · табл. 5 · обозначения](source/094-020.jpg)

</details>

<details><summary>С. 21 · рис. 14 · обозначения</summary>

[С. 21 · рис. 14 · обозначения](../articles/094.pdf#page=21)

![С. 21 · рис. 14 · обозначения](source/094-021.jpg)

</details>

<details><summary>С. 22 · табл. 6, 7 · обозначения</summary>

[С. 22 · табл. 6, 7 · обозначения](../articles/094.pdf#page=22)

![С. 22 · табл. 6, 7 · обозначения](source/094-022.jpg)

</details>

<details><summary>С. 23 · обозначения</summary>

[С. 23 · обозначения](../articles/094.pdf#page=23)

![С. 23 · обозначения](source/094-023.jpg)

</details>

<details><summary>С. 24 · обозначения</summary>

[С. 24 · обозначения](../articles/094.pdf#page=24)

![С. 24 · обозначения](source/094-024.jpg)

</details>

<details><summary>С. 25 · табл. 8, 9 · обозначения</summary>

[С. 25 · табл. 8, 9 · обозначения](../articles/094.pdf#page=25)

![С. 25 · табл. 8, 9 · обозначения](source/094-025.jpg)

</details>

<details><summary>С. 26 · рис. 15 · обозначения</summary>

[С. 26 · рис. 15 · обозначения](../articles/094.pdf#page=26)

![С. 26 · рис. 15 · обозначения](source/094-026.jpg)

</details>

<details><summary>С. 28 · табл. 10</summary>

[С. 28 · табл. 10](../articles/094.pdf#page=28)

![С. 28 · табл. 10](source/094-028.jpg)

</details>

<details><summary>С. 29 · табл. 11</summary>

[С. 29 · табл. 11](../articles/094.pdf#page=29)

![С. 29 · табл. 11](source/094-029.jpg)

</details>

<details><summary>С. 30 · табл. 12</summary>

[С. 30 · табл. 12](../articles/094.pdf#page=30)

![С. 30 · табл. 12](source/094-030.jpg)

</details>
