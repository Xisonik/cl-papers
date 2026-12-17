# Trajectory-Calibrated Merging of Embodied Policies

Wenshuo Chen, Honglei Jin, Le Yang, Jianfei Song, Shaofeng Liang, Lei Wang и соавт. · 2026

Строка **108** · PDF статьи.

[Публикация](https://arxiv.org/pdf/2611.25575) · [Ссылка из исходной таблицы](https://arxiv.org/abs/2611.25575) · [Сохранённый PDF](../articles/108.pdf)

## Проблема

Почему веса, хорошо воспроизводящие команды на готовых кадрах, могут плохо управлять роботом в замкнутом контуре?

## Главная идея

Калибровка слияния использует реальные для политики траектории и динамику внутренних признаков, чтобы сохранить разные навыки в одной модели.

## Как устроен подход

Специалистов запускают на калибровочных траекториях и собирают реальные входы слоёв. Регрессия подбирает параметры с учётом того, какие признаки встречаются при исполнении задачи. Таким образом ошибка на часто посещаемых состояниях весит больше, чем на направлениях, не встреченных в данных.

В пределах траектории одно наблюдение связано с промежуточными состояниями генератора действий. Перед подгонкой очередного блока признаки пересчитывают через уже объединённые слои. Так учитывается сдвиг внутренних признаков, но нет гарантии покрытия всех состояний, в которые робот может попасть из-за ошибочной команды. Бюджет считают по использованным строкам признаков каждого эксперта и модуля. После сбора пар «вход — целевой выход» их перестановка не меняет регрессию. [С. 5](../articles/108.pdf#page=5) · [С. 11](../articles/108.pdf#page=11)

При первом расхождении действий следующие изображения и память уже меняются. В TCR вход текущего слоя получают с учётом ранее объединённых блоков. Коррекцию к исходной матрице выбирают по тому, как она действует на реально встречающиеся входные направления.

```mermaid
flowchart TD
  n0["Специалисты"]
  n1["калибровочные траектории"]
  n2["согласование представлений"]
  n3["объединённая политика"]
  n0 --> n1 --> n2 --> n3
```

[С. 2 · рис. 1 · обозначения](../articles/108.pdf#page=2)

![С. 2 · рис. 1 · обозначения](source/108-002.jpg)

## Формулы и обозначения

$$
C^\star=\arg\min_C\left[\sum_i\frac{\omega_i}{n_i}\left\|X_i(P+C)^\top-X_iW_i^\top\right\|_F^2+\lambda\|C\|_F^2\right],\qquad W^{\rm M}=P+C^\star.
$$

Ищут поправку $C$ к исходной матрице $P$. На калибровочных признаках $X_i$ объединённый слой должен воспроизводить выходы слоя специалиста $W_i$. Деление на число строк $n_i$ отделяет размер выборки от заданного веса $\omega_i$. Штраф с коэффициентом $\lambda$ удерживает решение около $P$. Успех целой политики оценивают отдельно.

[Математический раздел первоисточника, Match the experts’ linear outputs.](https://arxiv.org/html/2611.25575#S3.E5)

### Связь величин и смысл вычисления

$$
W^{\rm M}=\left(\sum_iW_i\Gamma_i+\lambda P\right)(\Gamma+\lambda I)^{-1},\quad\Gamma_i=\frac{\omega_i}{n_i}X_i^\top X_i,\quad\Gamma=\sum_i\Gamma_i
$$

$P$ — исходное приближение, $W_i$ — специалист, $X_i$ содержит $n_i$ строк признаков, $\omega_i$ — вес специалиста. При $\lambda>0$ плохо представленные направления сохраняют влияние $P$. В полностью ненаблюдаемом направлении решение совпадает с $P$.

## Результаты и вывод

На LIBERO четыре специалиста π0.5 объединены в одну политику. В 1200 эпизодах TCR достиг 77,83% успеха. Преимущество над прямым усреднением весов составило 33,00 п. п., над RegMean — 24,17, над FeatCal — 9,50. Отдельный опыт продолжения обучения дал 97,75% против 94,00% со старта из общей базы.

В каждом из трёх запусков использовали четыре набора LIBERO, по десять задач в наборе и по десять эпизодов на задачу. Это 400 эпизодов за запуск. У методов совпадали задачи и начальные условия. Калибровочные входы отличались от контрольных стартов, хотя сам банк стартов авторы изучали при разработке. [С. 17](../articles/108.pdf#page=17)

Рис. 1 показывает два прохода калибровки, рис. 2 разделяет согласие отдельных команд и успех эпизода. Из 77,83% и разницы 33,00 п. п. следует 44,83% для простого усреднения в том же сравнении.

[Численные данные в первоисточнике, с. 2](../articles/108.pdf#page=2)

## Пояснения к понятиям

Это учебные примеры для чтения обзора. Числа в них иллюстрируют расчёт и не являются результатами эксперимента.

<details><summary>Почему одинаковые функции могут иметь разные веса</summary>

Представим два скрытых признака $h=(2,5)^\top$ и выходную строку $w=(1,3)$. Ответ равен 17. Поменяем признаки местами. При одновременной перестановке весов строка $(3,1)$ по-прежнему даёт 17. Если поменять только признаки, получится 11.

$$
h'=Ph,\qquad w'=wP^\top,\qquad w'h'=wP^\top Ph=wh .
$$

$P$ — матрица перестановки. Она ортогональна, поэтому $P^\top P=I$. Порядок классов и физических приводов обычно задан извне и не обладает такой свободой. В рекуррентной модели перестановка должна согласовать также координаты, возвращающиеся на следующем шаге.

**Почему важна проверка на траектории.** Сходство признаков на фиксированном наборе устанавливает только отношение между представлениями. Близость команд проверяет ещё и считывание. Успех в замкнутом контуре проверяет последствия. Даже небольшой поворот захвата меняет следующий кадр, поэтому третий тест сильнее первых двух.

</details>

<details><summary>Что меняется при замыкании обратной связи</summary>

$$
x_{t+1}=f(x_t,u_t,d_t),\quad y_t=h(x_t)+\epsilon_t,\quad u_t=\pi(y_{0:t},u_{0:t-1}).
$$

$x$ — физическое состояние, $y$ — доступное измерение, $u$ — команда, $d$ — внешнее воздействие, $\epsilon$ — ошибка измерения. Команда меняет следующее состояние, поэтому ошибка в одном месте влияет и на данные, по которым принимаются следующие решения.

**Пример.** Для скалярной модели $x_{t+1}=1{,}1x_t+u_t$ и регулятора $u_t=-kx_t$ отклонение умножается на $1{,}1-k$. При $k=0{,}4$ оно уменьшается с коэффициентом 0,7. При $k=2{,}3$ знак меняется и модуль растёт с коэффициентом 1,2. Увеличение реакции не всегда улучшает устойчивость.

**Четыре проверки.** Точность оценки состояния измеряют относительно эталона. Ошибку слежения — относительно задания. Для устойчивости анализируют эволюцию отклонений. Для ограничений измеряют сами нарушения. Ни один показатель автоматически не заменяет остальные.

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

**3.1 Experts, Output Policy, and Calibration Objective**

[Блок 1 в первоисточнике](https://arxiv.org/html/2611.25575#S3.E1)

$$
\Theta^{\star}=\arg\min_{\Theta}\sum_{i=1}^{M}\mathbb{E}_{x\sim\mu_{i}}\,\mathcal{L}\bigl(f_{\Theta}(x),f_{\Theta_{i}}(x)\bigr).
$$

**Across task execution.**

[Блок 2 в первоисточнике](https://arxiv.org/html/2611.25575#S3.E2)

$$
(\mathbf{a}_{r},\mathcal{H}_{r+1})=\mathcal{G}_{\Theta_{i}}(x_{r},\mathcal{H}_{r};\xi_{r}),\qquad x_{r+1}\sim\mathcal{P}_{\mathrm{env}}\bigl(\,\cdot\mid x_{r},\operatorname{Exec}(\mathbf{a}_{r})\bigr).
$$

**Sampling and budget.**

[Блок 3 в первоисточнике](https://arxiv.org/html/2611.25575#S3.E3)

$$
\mu^{E}=\frac{1}{M}\sum_{i=1}^{M}\mu_{i}^{E},\qquad\mathcal{D}_{i}^{E}=\{\tilde{x}^{(i)}_{r,f}:(r,f)\in\mathcal{I}_{i}^{E}\}.
$$

**Recompute features before fitting each block.**

[Блок 4 в первоисточнике](https://arxiv.org/html/2611.25575#S3.E4)

$$
X_{i,b,j}=\operatorname{Rows}\left\{\phi_{i,b,j}\bigl(h_{b}^{\mathrm{M}}(\tilde{x})\bigr):\tilde{x}\in\mathcal{D}_{i}^{E}\right\}.
$$

**Match the experts’ linear outputs.**

[Блок 5 в первоисточнике](https://arxiv.org/html/2611.25575#S3.E5)

$$
C^{\star}=\arg\min_{C}\sum_{i}\frac{\omega_{i}}{n_{i}}\left\|X_{i}(P+C)^{\top}-X_{i}W_{i}^{\top}\right\|_{F}^{2}+\lambda\|C\|_{F}^{2},\qquad W^{\mathrm{M}}=P+C^{\star}.
$$

[Блок 6 в первоисточнике](https://arxiv.org/html/2611.25575#S3.E6)

$$
W^{\mathrm{M}}=\left(\sum_{i}W_{i}\Gamma_{i}+\lambda P\right)(\Gamma+\lambda I)^{-1}.
$$

**Weighting the experts.**

[Блок 7 в первоисточнике](https://arxiv.org/html/2611.25575#S3.E7)

$$
e_{i}^{\mathrm{prior}}=\frac{\|X_{i}(P-W_{i})^{\top}\|_{F}^{2}}{n_{i}d_{\mathrm{out}}},\qquad\omega_{i}^{\mathrm{rel}}=\frac{1/\max(e_{i}^{\mathrm{prior}},\epsilon)}{\sum_{i^{\prime}=1}^{M}1/\max(e_{i^{\prime}}^{\mathrm{prior}},\epsilon)}.
$$

**3.4 Two Calibration Passes, One Deployed Policy**

[Блок 8 в первоисточнике](https://arxiv.org/html/2611.25575#S3.E8)

$$
\Theta^{(1)}=\mathcal{S}(\bar{\Theta},\mathcal{D}_{A}^{E};\mathrm{rel}),\qquad\Theta^{\mathrm{TCR}}=\mathcal{S}(\Theta^{(1)},\mathcal{D}_{B}^{E};\mathrm{uni}).
$$

**A.2 The Relative-Risk Identity**

[Блок 9 в первоисточнике](https://arxiv.org/html/2611.25575#A1.E9)

$$
\sum_{i}\frac{\omega_{i}^{\mathrm{rel}}}{n_{i}}E_{i}(C)=\sum_{i}\frac{E_{i}(C)}{Z_{\mathrm{rel}}\,n_{i}e_{i}^{\mathrm{prior}}}=\frac{d_{\mathrm{out}}}{Z_{\mathrm{rel}}}\sum_{i}\frac{E_{i}(C)}{E_{i}(0)}.
$$

**A.3 Numerical and Implementation Choices**

[Блок 10 в первоисточнике](https://arxiv.org/html/2611.25575#A1.E10)

$$
C^{\star}=\widetilde{Y}^{\top}(\widetilde{X}\widetilde{X}^{\top}+\lambda I)^{-1}\widetilde{X}.
$$

[Блок 11 в первоисточнике](https://arxiv.org/html/2611.25575#A1.E11)

$$
\rho=\min\!\left(1,\frac{R_{\mathrm{cap}}}{\max(\|C^{\star}\|_{F},10^{-12})}\right),\qquad W^{\mathrm{M}}=P+\rho\,C^{\star}.
$$

**Held-out action agreement.**

[Блок 12 в первоисточнике](https://arxiv.org/html/2611.25575#A2.E12)

$$
\operatorname{MSE}(m)=\frac{1}{|\mathcal{T}|}\sum_{t\in\mathcal{T}}\frac{1}{N_{t}}\sum_{r=1}^{N_{t}}\frac{\|S_{a}(\mathbf{a}^{(m)}_{t,r}-\mathbf{a}^{E}_{t,r})\|_{2}^{2}}{D_{t,r}}.
$$

**B.4 Continued-Training Protocol**

[Блок 13 в первоисточнике](https://arxiv.org/html/2611.25575#A2.E13)

$$
\operatorname{nAUC}_{m}=\frac{1}{B}\int_{0}^{B}S_{m}(u)\,du.
$$

**Offline action agreement.**

[Блок 14 в первоисточнике](https://arxiv.org/html/2611.25575#A2.E14)

$$
\operatorname{RMSE}_{\mathrm{expert}}=\sqrt{\frac{1}{N_{\mathrm{req}}HD_{a}}\sum_{r=1}^{N_{\mathrm{req}}}\sum_{h=1}^{H}\sum_{p=1}^{D_{a}}\left(\hat{a}_{r,h,p}-a^{E}_{r,h,p}\right)^{2}}.
$$

**Sequential prior updates.**

[Блок 15 в первоисточнике](https://arxiv.org/html/2611.25575#A3.E15)

$$
W_{k}=(B_{k}+\lambda W_{k-1})(\Gamma_{k}+\lambda I)^{-1},\qquad B_{k}=\sum_{i}W_{i}\Gamma_{i,k},
$$

[Блок 16 в первоисточнике](https://arxiv.org/html/2611.25575#A3.E16)

$$
E_{k}=E_{k-1}Q_{k}+R_{k},\qquad Q_{k}=\lambda(\Gamma_{k}+\lambda I)^{-1},\qquad R_{k}=(B_{k}-W_{\ast}\Gamma_{k})(\Gamma_{k}+\lambda I)^{-1}.
$$

[Блок 17 в первоисточнике](https://arxiv.org/html/2611.25575#A3.E17)

$$
q_{\mathrm{joint}}=\frac{\lambda}{a+b+\lambda},\qquad q_{\mathrm{seq}}=\frac{\lambda^{2}}{(a+\lambda)(b+\lambda)}.
$$

**Multiple passes.**

[Блок 18 в первоисточнике](https://arxiv.org/html/2611.25575#A3.E18)

$$
E_{K}=E_{0}\prod_{k=1}^{K}Q_{k}+\sum_{j=1}^{K}R_{j}\prod_{k=j+1}^{K}Q_{k}.
$$

**Compromise toward other experts.**

[Блок 19 в первоисточнике](https://arxiv.org/html/2611.25575#A4.E19)

$$
t=\frac{(a_{\mathrm{merge}}-a_{\mathrm{owner}})^{\top}(\bar{a}_{\mathrm{other}}-a_{\mathrm{owner}})}{\lVert\bar{a}_{\mathrm{other}}-a_{\mathrm{owner}}\rVert_{2}^{2}},\qquad\bar{a}_{\mathrm{other}}=\frac{1}{3}\sum_{j\neq\mathrm{owner}}a_{j}.
$$

**D.3 Cross-Benchmark Results by Task Group**

[Блок 20 в первоисточнике](https://arxiv.org/html/2611.25575#A4.E20)

$$
S_{m,k,g}=\frac{1}{|\mathcal{T}_{g}|}\sum_{t\in\mathcal{T}_{g}}s_{m,k,t},\qquad S_{m,k}=\frac{1}{|\mathcal{T}|}\sum_{g}|\mathcal{T}_{g}|S_{m,k,g}.
$$

**E.1 A Conditional Conflict Bound**

[Блок 21 в первоисточнике](https://arxiv.org/html/2611.25575#A5.Ex1)

$$
\mathcal{E}_{M}(W)=\frac{1}{M}\sum_{i=1}^{M}\frac{1}{n_{i}}\big\|X_{i}(W-W_{i})^{\top}\big\|_{F}^{2}=\frac{1}{M}\sum_{i=1}^{M}\operatorname{tr}\!\big((W-W_{i})\Sigma_{i}(W-W_{i})^{\top}\big).
$$

**Proposition 1 (fixed-feature conflict bound).**

[Блок 22 в первоисточнике](https://arxiv.org/html/2611.25575#A5.E21)

$$
\mathcal{E}_{M}(W)\;\geq\;\frac{\gamma\delta^{2}}{2}\Big(1-\frac{1}{M}\Big).
$$

[Блок 23 в первоисточнике](https://arxiv.org/html/2611.25575#A5.Ex2)

$$
\mathcal{E}_{M}(W)\geq\frac{\gamma}{M}\sum_{i}\|Y-Z_{i}\|_{F}^{2}\geq\frac{\gamma}{M}\sum_{i}\|\bar{Z}-Z_{i}\|_{F}^{2}=\frac{\gamma}{M^{2}}\sum_{i<j}\|Z_{i}-Z_{j}\|_{F}^{2}\geq\frac{\gamma}{M^{2}}\cdot\frac{M(M-1)}{2}\,\delta^{2},
$$

</details>

Нажмите на строку, чтобы увидеть страницу с подписями, шкалами и обозначениями. Ссылка над изображением открывает соответствующее место в PDF.

<details><summary>С. 4 · формулы</summary>

[С. 4 · формулы](../articles/108.pdf#page=4)

![С. 4 · формулы](source/108-004.jpg)

</details>

<details><summary>С. 5 · формулы</summary>

[С. 5 · формулы](../articles/108.pdf#page=5)

![С. 5 · формулы](source/108-005.jpg)

</details>

<details><summary>С. 6 · формулы</summary>

[С. 6 · формулы](../articles/108.pdf#page=6)

![С. 6 · формулы](source/108-006.jpg)

</details>

<details><summary>С. 7 · табл. 1</summary>

[С. 7 · табл. 1](../articles/108.pdf#page=7)

![С. 7 · табл. 1](source/108-007.jpg)

</details>

<details><summary>С. 8 · табл. 2, 3</summary>

[С. 8 · табл. 2, 3](../articles/108.pdf#page=8)

![С. 8 · табл. 2, 3](source/108-008.jpg)

</details>

<details><summary>С. 9 · рис. 2 · табл. 4 · обозначения</summary>

[С. 9 · рис. 2 · табл. 4 · обозначения](../articles/108.pdf#page=9)

![С. 9 · рис. 2 · табл. 4 · обозначения](source/108-009.jpg)

</details>

<details><summary>С. 10 · табл. 5 · обозначения</summary>

[С. 10 · табл. 5 · обозначения](../articles/108.pdf#page=10)

![С. 10 · табл. 5 · обозначения](source/108-010.jpg)

</details>

<details><summary>С. 15 · формулы</summary>

[С. 15 · формулы](../articles/108.pdf#page=15)

![С. 15 · формулы](source/108-015.jpg)

</details>

<details><summary>С. 16 · табл. 6 · формулы</summary>

[С. 16 · табл. 6 · формулы](../articles/108.pdf#page=16)

![С. 16 · табл. 6 · формулы](source/108-016.jpg)

</details>

<details><summary>С. 17 · обозначения</summary>

[С. 17 · обозначения](../articles/108.pdf#page=17)

![С. 17 · обозначения](source/108-017.jpg)

</details>

<details><summary>С. 18 · обозначения</summary>

[С. 18 · обозначения](../articles/108.pdf#page=18)

![С. 18 · обозначения](source/108-018.jpg)

</details>

<details><summary>С. 20 · формулы</summary>

[С. 20 · формулы](../articles/108.pdf#page=20)

![С. 20 · формулы](source/108-020.jpg)

</details>

<details><summary>С. 21 · рис. 3 · табл. 7 · формулы</summary>

[С. 21 · рис. 3 · табл. 7 · формулы](../articles/108.pdf#page=21)

![С. 21 · рис. 3 · табл. 7 · формулы](source/108-021.jpg)

</details>

<details><summary>С. 23 · формулы</summary>

[С. 23 · формулы](../articles/108.pdf#page=23)

![С. 23 · формулы](source/108-023.jpg)

</details>

<details><summary>С. 24 · табл. 8 · обозначения</summary>

[С. 24 · табл. 8 · обозначения](../articles/108.pdf#page=24)

![С. 24 · табл. 8 · обозначения](source/108-024.jpg)

</details>

<details><summary>С. 25 · рис. 4 · формулы</summary>

[С. 25 · рис. 4 · формулы](../articles/108.pdf#page=25)

![С. 25 · рис. 4 · формулы](source/108-025.jpg)

</details>

<details><summary>С. 26 · табл. 9 · обозначения</summary>

[С. 26 · табл. 9 · обозначения](../articles/108.pdf#page=26)

![С. 26 · табл. 9 · обозначения](source/108-026.jpg)

</details>

<details><summary>С. 27 · табл. 10, 11</summary>

[С. 27 · табл. 10, 11](../articles/108.pdf#page=27)

![С. 27 · табл. 10, 11](source/108-027.jpg)

</details>

<details><summary>С. 28 · табл. 12, 13</summary>

[С. 28 · табл. 12, 13](../articles/108.pdf#page=28)

![С. 28 · табл. 12, 13](source/108-028.jpg)

</details>

<details><summary>С. 29 · табл. 14, 15 · формулы</summary>

[С. 29 · табл. 14, 15 · формулы](../articles/108.pdf#page=29)

![С. 29 · табл. 14, 15 · формулы](source/108-029.jpg)

</details>

<details><summary>С. 30 · табл. 16 · формулы</summary>

[С. 30 · табл. 16 · формулы](../articles/108.pdf#page=30)

![С. 30 · табл. 16 · формулы](source/108-030.jpg)

</details>

<details><summary>С. 31 · табл. 17 · обозначения</summary>

[С. 31 · табл. 17 · обозначения](../articles/108.pdf#page=31)

![С. 31 · табл. 17 · обозначения](source/108-031.jpg)

</details>

<details><summary>С. 32 · табл. 18 · обозначения</summary>

[С. 32 · табл. 18 · обозначения](../articles/108.pdf#page=32)

![С. 32 · табл. 18 · обозначения](source/108-032.jpg)

</details>

<details><summary>С. 33 · рис. 5</summary>

[С. 33 · рис. 5](../articles/108.pdf#page=33)

![С. 33 · рис. 5](source/108-033.jpg)

</details>

<details><summary>С. 34 · рис. 6</summary>

[С. 34 · рис. 6](../articles/108.pdf#page=34)

![С. 34 · рис. 6](source/108-034.jpg)

</details>

<details><summary>С. 35 · рис. 7, 8</summary>

[С. 35 · рис. 7, 8](../articles/108.pdf#page=35)

![С. 35 · рис. 7, 8](source/108-035.jpg)

</details>

<details><summary>С. 36 · формулы</summary>

[С. 36 · формулы](../articles/108.pdf#page=36)

![С. 36 · формулы](source/108-036.jpg)

</details>

<details><summary>С. 37 · рис. 9 · табл. 19 · обозначения</summary>

[С. 37 · рис. 9 · табл. 19 · обозначения](../articles/108.pdf#page=37)

![С. 37 · рис. 9 · табл. 19 · обозначения](source/108-037.jpg)

</details>

<details><summary>С. 38 · рис. 10 · обозначения</summary>

[С. 38 · рис. 10 · обозначения](../articles/108.pdf#page=38)

![С. 38 · рис. 10 · обозначения](source/108-038.jpg)

</details>

<details><summary>С. 39 · формулы</summary>

[С. 39 · формулы](../articles/108.pdf#page=39)

![С. 39 · формулы](source/108-039.jpg)

</details>
