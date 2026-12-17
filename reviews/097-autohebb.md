# AutoHebb: Self-Modifying Neural Networks that Zero-Shot Infer and Continually Learn

Daniel Levine, David van Dijk, Kenneth Kay · 2026

Строка **97** · PDF статьи.

[Публикация](https://arxiv.org/pdf/2610.40757) · [Ссылка из исходной таблицы](https://arxiv.org/abs/2610.40757) · [Сохранённый PDF](../articles/097.pdf)

## Проблема

Как сеть может записывать сведения о новом примере во время исполнения без внешнего оптимизатора на каждом шаге?

## Главная идея

AutoHebb метаобучает локальную пластичность и сигнал нейромодуляции, чтобы сеть менялась в процессе одного эпизода.

## Как устроен подход

AutoHebb разделяет параметры, заданные метаобучением, и пластическое состояние синапсов, которое меняется внутри последовательности примеров. Модулятор регулирует, когда информация записывается. Поэтому порядок входов может менять ответ сети без внешнего оптимизатора на этапе исполнения.

Метаобучение выбирает постоянные веса и чувствительность отдельных синапсов. Внутри последовательности соседние слои образуют локальный след совместной активности. Третий фактор решает, нужно ли это совпадение записать. Модулятор сам использует состояние сети.

```mermaid
flowchart TD
  n0["Активность нейронов"]
  n1["модулированное локальное правило"]
  n2["изменение синапсов"]
  n3["новое поведение"]
  n0 --> n1 --> n2 --> n3
```

[С. 3 · рис. 1 · формулы](../articles/097.pdf#page=3)

![С. 3 · рис. 1 · формулы](source/097-003.jpg)

## Формулы и обозначения

$$
W_{\rm eff}=W+A\odot P_t
$$

$W$ — фиксированная матрица, $A$ — обученный масштаб пластичности каждой связи, $P_t$ — её текущее изменяемое состояние. Признак следующего слоя вычисляется с $W_{\rm eff}$. При $A_{ij}=0$ запись в $P_{ij}$ на выход не влияет.

[Математический раздел первоисточника, 2.1 Architecture](https://arxiv.org/html/2610.40757#S2.E1)

### Связь величин и смысл вычисления

$$
P_i(t+1)=\lambda P_i(t)+\eta m h_i h_{i-1}^\top,\qquad m=\mathcal C(h_L,\phi)
$$

В (4) $P_i$ — пластическая матрица, $\lambda$ — удержание, $\eta$ — шаг, $h_i,h_{i-1}$ — пост- и пресинаптическая активность. $\mathcal C$ с весами $\phi$ выдаёт модулятор по последнему слою. При $m=0$ запись отключена, старый след всё равно затухает при $\lambda<1$.

На пробе сначала формируется ответ, затем среда возвращает сигнал обратной связи, и управляющая сеть вычисляет общий множитель $m$. Поэтому новая запись влияет уже на следующую пробу. Для отдельной связи знак прибавки задаёт произведение $m$ и двух локальных активностей при положительном шаге. Если одна активность нулевая, новая запись отсутствует, а старый след умножается на $\lambda$. При $\lambda=1$ само это умножение не ограничивает накопление повторяющихся прибавок. [С. 4](../articles/097.pdf#page=4)

## Результаты и вывод

Абляции показали вклад метаобучения, геббовской пластичности и автономной нейромодуляции в задачи непрерывного обучения и zero-shot вывода.

Рис. 1 показывает локальное изменение, рис. 2 — внешний поиск параметров. Для оценки обобщения важно, совпадали ли тестовые правила с теми, на которых обучался механизм записи.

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

<details><summary>Время модели, время измерений и устойчивость</summary>

$$
\dot x=-(x-x_\infty)/\tau,\qquad x(t+\Delta t)=x_\infty+(x(t)-x_\infty)e^{-\Delta t/\tau}.
$$

Уравнение точно для постоянных $x_\infty$ и $\tau>0$. За одну постоянную времени остаётся около 36,8% исходного отклонения, за три — около 5%. Если сеть меняет $\tau$ по входу, тот же элемент может быстро реагировать в одном режиме и долго хранить память в другом.

**Почему важен способ расчёта.** Явный шаг Эйлера умножает отклонение на $1-\Delta t/\tau$. При $\Delta t=3\tau$ этот коэффициент равен −2. Непрерывная система затухает, численная схема расходится. Неявный шаг для этого примера даёт множитель $1/(1+\Delta t/\tau)=1/4$. Он устойчивее, но результат всё ещё отличается от точного $e^{-3}$.

**Что проверяет сжатие.** Сравнивают два решения при одном входе и разных начальных состояниях. Сходимость этих решений друг к другу не устанавливает, куда именно они придут, и не заменяет отдельной оценки реакции на разные входы.

</details>

## Материалы первоисточника

<details><summary>Математические записи по разделам статьи</summary>

В приложении сохранён порядок блоков веб-версии, включая вспомогательные выражения. Ссылки ведут к исходным определениям. Если запись не удалось перенести, оставлена ссылка. Номера блоков могут отличаться от нумерации уравнений PDF.

**2.1 Architecture**

[Блок 1 в первоисточнике](https://arxiv.org/html/2610.40757#S2.E1)

$$
\mathbf{h}_{i}=g((\mathbf{W}_{i}+\mathbf{A}_{i}\odot\mathbf{P}_{i}(t))\mathbf{h}_{i-1}+\mathbf{b}_{i})\,,
$$

[Блок 2 в первоисточнике](https://arxiv.org/html/2610.40757#S2.E2)

$$
y=\sigma(\mathbf{W}_{\text{out}}\mathbf{h}_{L}+b_{\text{out}})\,.
$$

[Блок 3 в первоисточнике](https://arxiv.org/html/2610.40757#S2.E3)

$$
m=\mathcal{C}(\mathbf{h}_{L},\boldsymbol{\phi})\,.
$$

**Main network.**

[Блок 4 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E5)

$$
y=(\mathbf{\bar{1}}+\mathbf{P}(t))\mathbf{x},
$$

[Блок 36 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E11)

$$
y=(\mathbf{1}+\alpha_{2}\mathbf{P}_{2}(t))(\mathbf{W}+\alpha_{1}\mathbf{P}_{1}(t))\mathbf{x}\quad,
$$

**Plastic weight updates.**

[Блок 5 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E7)

$$
\mathbf{P}(t)=\sum_{XY}\rho_{XY}(t)\mathbf{x}_{XY}^{T}\,,
$$

[Блок 6 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E8)

$$
\rho_{XY}(t)=-\eta\sum_{i=0}^{t-1}y_{XY}(i)\mathbb{1}_{\{XY\text{ shown at time }i\text{ and model incorrect}\}}\,,
$$

[Блок 7 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex1)

$$
\mathbf{w}^{*}s(\mathbf{x}_{IJ})\mathbf{x}_{IJ}>0\,.
$$

[Блок 8 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex2)

$$
V(t)=\|\mathbf{w}(t)-\mathbf{w}^{*}\|^{2}\,.
$$

[Блок 9 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex12)

$$
V(t+1)\leq V(t)-2\eta|y_{\mathbf{q}_{t}}|\gamma\,.
$$

[Блок 10 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex13)

$$
V(t+1)+2\eta|y_{\mathbf{q}_{t}}|\gamma\leq V(t)\,.
$$

[Блок 11 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex14)

$$
2\eta\gamma\sum_{t=1}^{\infty}|y_{\mathbf{q}_{t}}|\mathbb{1}_{\{\text{incorrect response for }\mathbf{q}_{t}\}}\leq V(0)\,.
$$

[Блок 12 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex15)

$$
\mathbf{v}^{*}=\begin{bmatrix}\mathbf{u}^{\top}\\
-\mathbf{u}^{\top}\end{bmatrix}
$$

[Блок 13 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex16)

$$
\mathbf{w}^{*}=\begin{bmatrix}\mathbf{a}^{\top}\\
\mathbf{b}^{\top}\end{bmatrix}
$$

[Блок 14 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex17)

$$
\mathbf{u}=\mathbf{a}-\mathbf{b}
$$

[Блок 15 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex18)

$$
P(N,d)\geq\prod_{i=2}^{N}(1-2^{i-2-d})\,.
$$

[Блок 16 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex19)

$$
\mathbf{D}^{\top}\mathbf{u}=\mathbf{1}_{N-1}\,,
$$

[Блок 17 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex20)

$$
\mathbf{u}^{\top}(\mathbf{x}_{i}-\mathbf{x}_{i+1})=1\,.
$$

[Блок 18 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex21)

$$
\mathbf{w}^{*}=\begin{bmatrix}\mathbf{u}^{\top}\\
-\mathbf{u}^{\top}\end{bmatrix}
$$

[Блок 19 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex22)

[Блок 20 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex23)

$$
P(N,d)\leq\min\left\{1,\frac{2\displaystyle\sum_{i=0}^{d-1}\binom{\binom{N}{2}-1}{i}}{N!}\right\}\,.
$$

[Блок 21 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex24)

$$
\mathbf{u}^{\top}(\mathbf{x}_{i}-\mathbf{x}_{j})=0\,,
$$

[Блок 22 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex25)

$$
2\displaystyle\sum_{i=0}^{d-1}\binom{\binom{N}{2}-1}{i}
$$

[Блок 23 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex26)

$$
\prod_{i=2}^{N}(1-2^{i-2-d})\leq P(N,d)\leq\min\left\{1,\frac{2\displaystyle\sum_{i=0}^{d-1}\binom{\binom{N}{2}-1}{i}}{N!}\right\}\,,
$$

**Learning.**

[Блок 24 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex27)

$$
|y_{IJ}(t+1)-y_{IJ}(t)|=2\eta d|y_{IJ}(t)|\,,
$$

[Блок 25 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex32)

$$
\lim_{t\to\infty}|\mathbf{w}_{\xi}(t)\mathbf{x}_{IJ}|>0\,.
$$

[Блок 26 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex33)

$$
\mathbf{w}(t)=\mathbf{\bar{1}}+\mathbf{P}(t)
$$

[Блок 27 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex34)

$$
L:=\bigcap_{IJ}H_{IJ}\,.
$$

[Блок 28 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex35)

$$
\mathbf{w}(t)=\mathbf{w}_{0}\mathbf{R}_{\tau_{1}}\mathbf{R}_{\tau_{2}}\cdots\mathbf{R}_{\tau_{t}}\,.
$$

[Блок 29 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex36)

$$
\mathbf{Q}_{\sigma}=\mathbf{R}_{\tau_{t}}\cdots\mathbf{R}_{\tau_{2}}\mathbf{R}_{\tau_{1}}\,.
$$

[Блок 30 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex40)

$$
\langle\mathbf{w}_{0},\mathbf{Q}_{\sigma}^{\top}\mathbf{x}_{IJ}\rangle=0
$$

[Блок 40 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E13)

$$
\mathbf{P}_{1}(t)=\sum_{IJ}\tilde{\mathbf{h}}_{IJ}(t)\mathbf{x}_{IJ}^{\top}\,,
$$

[Блок 41 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E15)

$$
\mathbf{P}_{2}(t)=\sum_{IJ}\mathbf{\beta}_{KL}(t)\mathbf{w}_{KL}^{\top}\,,
$$

[Блок 42 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E16X)

$$
\displaystyle\mathbf{P}_{1}(t+1)
$$

[Блок 43 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E16Xa)

$$
\displaystyle=\sum_{IJ}\tilde{\mathbf{h}}_{IJ}(t)\mathbf{x}_{IJ}^{\top}-\eta\mathbf{h}_{KL}(t)\mathbf{x}_{KL}^{\top}
$$

[Блок 44 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E16Xb)

$$
\displaystyle=\sum_{IJ}\tilde{\mathbf{h}}_{IJ}(t)\mathbf{x}_{IJ}^{\top}-\eta(\mathbf{W}\mathbf{x}_{KL}+\alpha_{1}\mathbf{P}_{1}(t)\mathbf{x}_{KL})\mathbf{x}_{KL}^{\top}
$$

[Блок 45 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E16Xc)

$$
\displaystyle=\sum_{IJ}\tilde{\mathbf{h}}_{IJ}(t)\mathbf{x}_{IJ}^{\top}-\eta\mathbf{W}\mathbf{x}_{KL}\mathbf{x}_{KL}^{\top}-\lambda_{1}d\left(\sum_{J}\tilde{\mathbf{h}}_{KJ}(t)+\sum_{I}\tilde{\mathbf{h}}_{IL}(t)\right)\mathbf{x}_{KL}^{\top}
$$

[Блок 46 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E16Xd)

$$
\displaystyle=\sum_{IJ\neq KL}\tilde{\mathbf{h}}_{IJ}(t)\mathbf{x}_{IJ}^{\top}+\left(\tilde{\mathbf{h}}_{KL}(t)-\eta\mathbf{W}\mathbf{x}_{KL}-\lambda_{1}d\left(\sum_{J}\tilde{\mathbf{h}}_{KJ}(t)+\sum_{I}\tilde{\mathbf{h}}_{IL}(t)\right)\right)\mathbf{x}_{KL}^{\top}\,.
$$

[Блок 47 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex63)

$$
-\lambda_{1}d\left(\sum_{J}\tilde{\mathbf{h}}_{KJ}(t)+\sum_{I}\tilde{\mathbf{h}}_{IL}(t)\right)
$$

[Блок 48 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex64)

$$
f_{t}(\mathbf{x}_{I},\mathbf{x}_{J})=(\mathbf{1}+\alpha_{2}\mathbf{P}_{2}(t))(\mathbf{W}+\alpha_{1}\mathbf{P}_{1}(t))\mathbf{x}_{IJ}
$$

[Блок 49 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex65)

$$
\mathbf{A}_{T}:=\mathbf{W}+\alpha_{1}\mathbf{P}_{1}(T)=[\mathbf{A}_{L}\;\mathbf{A}_{R}]\,,\quad\mathbf{h}_{i}:=\mathbf{A}_{L}\mathbf{x}_{i}\,,\quad r_{i}:=f_{T}(\mathbf{x}_{i},\mathbf{0})\,,
$$

[Блок 50 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex66)

$$
D=\|\mathbf{h}_{N}-\mathbf{h}_{N+1}\|\,,\text{ and}\quad K_{h}=\max_{i<N}\frac{\max\{\|\mathbf{h}_{i+1}-\mathbf{h}_{i}\|,\|\mathbf{h}_{i+N+1}-\mathbf{h}_{i+N}\|\}}{r_{i+1}-r_{i}}\,.
$$

[Блок 51 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex67)

$$
0\leq\lambda_{1}<(2d)^{-1}\,,\quad\frac{1}{D^{2}}<\lambda_{2}<\frac{g+2d\lambda_{1}\Delta\delta}{g\Delta DK_{h}+2d\lambda_{1}\Delta\delta D^{2}}\,.
$$

[Блок 52 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex68)

$$
f_{T+1}(\mathbf{x}_{i},\mathbf{x}_{j})<0<f_{T+1}(\mathbf{x}_{j},\mathbf{x}_{i})
$$

[Блок 53 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex69)

$$
\mathbf{A}_{T}\mathbf{x}_{IJ}=\mathbf{h}_{I}-\mathbf{h}_{J}\,,
$$

[Блок 54 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex70)

$$
\mathbf{b}_{T}\mathbf{h}_{I}=r_{I}\,.
$$

[Блок 55 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex71)

$$
\mathbf{b}_{T+1}=\mathbf{b}_{T}-\lambda_{2}\Delta\mathbf{z}^{\top}\,.
$$

[Блок 56 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex78)

$$
gc>2d\lambda_{1}\Delta\delta H\geq 0.
$$

[Блок 57 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E17X)

$$
\displaystyle f_{T+1}(\mathbf{x}_{I},\mathbf{x}_{J})
$$

[Блок 58 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E17Xa)

$$
\displaystyle=\widetilde{r}_{I}-\widetilde{r}_{J}+\lambda_{1}\Delta H\,\mathbf{q}^{\top}\mathbf{x}_{IJ}.
$$

[Блок 59 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex85)

$$
|\mathbf{q}^{\top}\mathbf{x}_{IJ}|\leq\|\mathbf{q}\|\,\|\mathbf{x}_{IJ}\|=2d,
$$

**A representation of rank.**

[Блок 31 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex41)

$$
\mathbf{w}(t)=\mathbf{\bar{1}}+\mathbf{P}(t)
$$

[Блок 32 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex42)

$$
\mathbf{w}(t)=\begin{bmatrix}\mathbf{a}(t)^{\top}&\mathbf{b}(t)^{\top}\end{bmatrix}\,.
$$

[Блок 33 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex43)

$$
\mathbf{w}(t)^{\dagger}=\begin{bmatrix}-\mathbf{b}(t)^{\top}&-\mathbf{a}(t)^{\top}\end{bmatrix}\,,
$$

[Блок 34 в первоисточнике](https://arxiv.org/html/2610.40757#A2.Ex48)

$$
\mathbb{E}[\mathbf{a}(t)]=-\mathbb{E}[\mathbf{b}(t)]\,.
$$

[Блок 35 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E10)

$$
r_{I_{L}}(t)\approx c_{I}+d\sum_{Y}\rho_{IY}(t)\,.
$$

**Plastic weights.**

[Блок 37 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E12X)

$$
\displaystyle\mathbf{P}_{1}(t+1)
$$

[Блок 38 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E12Xa)

$$
\displaystyle\text{and}
$$

[Блок 39 в первоисточнике](https://arxiv.org/html/2610.40757#A2.E12Xb)

$$
\displaystyle\mathbf{P}_{2}(t+1)
$$

**Appendix E AutoHebb training**

[Блок 60 в первоисточнике](https://arxiv.org/html/2610.40757#A5.Ex88)

$$
\mathcal{L}(\theta,\mathcal{E})=-\frac{1}{T}\sum_{i=1}^{T}(1-\mathbf{y}_{i})\log(1-\hat{\mathbf{y}}_{i})+\mathbf{y}_{i}\log(\hat{\mathbf{y}}_{i}).
$$

[Блок 61 в первоисточнике](https://arxiv.org/html/2610.40757#A5.Ex89)

$$
\mathbf{h}_{i}=g((\mathbf{W}_{i}+(\mathbf{A}_{i}\odot\mathbf{P}_{i}))\mathbf{h}_{i-1}+\mathbf{b}_{i}).
$$

[Блок 62 в первоисточнике](https://arxiv.org/html/2610.40757#A5.E18)

$$
\mathbf{h}_{i}=g((\mathbf{W}_{i}+(\mathbf{A}_{i}\odot\mathbf{P}_{i,1})+(\mathbf{B}_{i}\odot\mathbf{P}_{i,2}))\mathbf{h}_{i-1}+\mathbf{b}_{i})\,,
$$

[Блок 63 в первоисточнике](https://arxiv.org/html/2610.40757#A5.Ex90)

$$
m_{j}=\tanh(\mathbf{W}_{\text{mod},j}\tanh(\mathbf{W}_{\text{hmod},j}\mathbf{h}+\mathbf{w}_{r,j}r+\mathbf{b}_{\text{mod},j})+b_{\text{modout},j}).
$$

**2-Factor Hebbian**

[Блок 64 в первоисточнике](https://arxiv.org/html/2610.40757#A6.E19)

$$
\Delta W\propto A\cdot\mathbf{post}\cdot\mathbf{pre}^{\top}+B\cdot\mathbf{post}+C\cdot\mathbf{pre}+D.
$$

**Appendix G Supplementary mathematical statements**

[Блок 65 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex91)

$$
\mathbf{\pi}:\mathbb{R}^{d}\to\mathbb{R}^{r}
$$

[Блок 66 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex92)

$$
R(M,d)\leq 2\sum_{i=0}^{d-1}{\binom{M-1}{i}}\,.
$$

[Блок 67 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex93)

$$
R(M,d)\leq R(M-1,d)+R(M-1,d-1)\,.
$$

[Блок 68 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex102)

$$
R(M,d)\leq 2{M-2\choose 0}+2\sum_{i=1}^{d-1}{M-1\choose k}\,.
$$

[Блок 69 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex103)

$$
{M-2\choose 0}={M-1\choose 0}=1\,,
$$

[Блок 70 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex104)

$$
R(M,d)\leq 2\sum_{i=0}^{d-1}{M-1\choose k}\,.
$$

[Блок 71 в первоисточнике](https://arxiv.org/html/2610.40757#A7.E20)

$$
\|\mathbf{v}\mathbf{M}_{\mathbf{q}}\|^{2}=\|\mathbf{v}\|^{2}-2\eta(1-\eta d)|\mathbf{v}\mathbf{q}|^{2}\leq\|\mathbf{v}\|^{2}.
$$

[Блок 72 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex110)

$$
\|\mathbf{M}\mathbf{x}\|\leq\|\mathbf{M}\|_{\text{op}}\|\mathbf{x}\|\leq\|\mathbf{M}\|_{F}\|\mathbf{x}\|\,.
$$

[Блок 73 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex111)

$$
\kappa:=\frac{\eta(1-\eta d)a^{2}}{2}>0.
$$

[Блок 74 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex112)

$$
\|\mathbf{w}_{s}-\mathbf{w}_{*}\|\leq\|\mathbf{w}_{t_{k}}-\mathbf{w}_{*}\|<\frac{a}{2\sqrt{2d}}.
$$

[Блок 75 в первоисточнике](https://arxiv.org/html/2610.40757#A7.Ex115)

$$
\lim_{t\to\infty}\mathbf{w}_{t}=\mathbf{w}_{*}.
$$

</details>

Нажмите на строку, чтобы увидеть страницу с подписями, шкалами и обозначениями. Ссылка над изображением открывает соответствующее место в PDF.

<details><summary>С. 4 · рис. 2 · формулы</summary>

[С. 4 · рис. 2 · формулы](../articles/097.pdf#page=4)

![С. 4 · рис. 2 · формулы](source/097-004.jpg)

</details>

<details><summary>С. 5 · рис. 3 · формулы</summary>

[С. 5 · рис. 3 · формулы](../articles/097.pdf#page=5)

![С. 5 · рис. 3 · формулы](source/097-005.jpg)

</details>

<details><summary>С. 6 · рис. 4 · обозначения</summary>

[С. 6 · рис. 4 · обозначения](../articles/097.pdf#page=6)

![С. 6 · рис. 4 · обозначения](source/097-006.jpg)

</details>

<details><summary>С. 7 · рис. 5</summary>

[С. 7 · рис. 5](../articles/097.pdf#page=7)

![С. 7 · рис. 5](source/097-007.jpg)

</details>

<details><summary>С. 9 · табл. 1</summary>

[С. 9 · табл. 1](../articles/097.pdf#page=9)

![С. 9 · табл. 1](source/097-009.jpg)

</details>

<details><summary>С. 10 · табл. 2</summary>

[С. 10 · табл. 2](../articles/097.pdf#page=10)

![С. 10 · табл. 2](source/097-010.jpg)

</details>

<details><summary>С. 11 · рис. 6</summary>

[С. 11 · рис. 6](../articles/097.pdf#page=11)

![С. 11 · рис. 6](source/097-011.jpg)

</details>

<details><summary>С. 12 · табл. 3 · обозначения</summary>

[С. 12 · табл. 3 · обозначения](../articles/097.pdf#page=12)

![С. 12 · табл. 3 · обозначения](source/097-012.jpg)

</details>

<details><summary>С. 13 · рис. 7</summary>

[С. 13 · рис. 7](../articles/097.pdf#page=13)

![С. 13 · рис. 7](source/097-013.jpg)

</details>

<details><summary>С. 20 · обозначения</summary>

[С. 20 · обозначения](../articles/097.pdf#page=20)

![С. 20 · обозначения](source/097-020.jpg)

</details>

<details><summary>С. 21 · формулы</summary>

[С. 21 · формулы](../articles/097.pdf#page=21)

![С. 21 · формулы](source/097-021.jpg)

</details>

<details><summary>С. 22 · обозначения</summary>

[С. 22 · обозначения](../articles/097.pdf#page=22)

![С. 22 · обозначения](source/097-022.jpg)

</details>

<details><summary>С. 23 · обозначения</summary>

[С. 23 · обозначения](../articles/097.pdf#page=23)

![С. 23 · обозначения](source/097-023.jpg)

</details>

<details><summary>С. 24 · формулы</summary>

[С. 24 · формулы](../articles/097.pdf#page=24)

![С. 24 · формулы](source/097-024.jpg)

</details>

<details><summary>С. 25 · обозначения</summary>

[С. 25 · обозначения](../articles/097.pdf#page=25)

![С. 25 · обозначения](source/097-025.jpg)

</details>

<details><summary>С. 26 · обозначения</summary>

[С. 26 · обозначения](../articles/097.pdf#page=26)

![С. 26 · обозначения](source/097-026.jpg)

</details>

<details><summary>С. 27 · формулы</summary>

[С. 27 · формулы](../articles/097.pdf#page=27)

![С. 27 · формулы](source/097-027.jpg)

</details>

<details><summary>С. 28 · рис. 8 · обозначения</summary>

[С. 28 · рис. 8 · обозначения](../articles/097.pdf#page=28)

![С. 28 · рис. 8 · обозначения](source/097-028.jpg)

</details>

<details><summary>С. 29 · формулы</summary>

[С. 29 · формулы](../articles/097.pdf#page=29)

![С. 29 · формулы](source/097-029.jpg)

</details>

<details><summary>С. 30 · формулы</summary>

[С. 30 · формулы](../articles/097.pdf#page=30)

![С. 30 · формулы](source/097-030.jpg)

</details>

<details><summary>С. 31 · формулы</summary>

[С. 31 · формулы](../articles/097.pdf#page=31)

![С. 31 · формулы](source/097-031.jpg)

</details>

<details><summary>С. 32 · формулы</summary>

[С. 32 · формулы](../articles/097.pdf#page=32)

![С. 32 · формулы](source/097-032.jpg)

</details>

<details><summary>С. 33 · обозначения</summary>

[С. 33 · обозначения](../articles/097.pdf#page=33)

![С. 33 · обозначения](source/097-033.jpg)

</details>

<details><summary>С. 34 · рис. 9</summary>

[С. 34 · рис. 9](../articles/097.pdf#page=34)

![С. 34 · рис. 9](source/097-034.jpg)

</details>

<details><summary>С. 35 · рис. 10</summary>

[С. 35 · рис. 10](../articles/097.pdf#page=35)

![С. 35 · рис. 10](source/097-035.jpg)

</details>

<details><summary>С. 36 · рис. 11</summary>

[С. 36 · рис. 11](../articles/097.pdf#page=36)

![С. 36 · рис. 11](source/097-036.jpg)

</details>

<details><summary>С. 37 · рис. 12</summary>

[С. 37 · рис. 12](../articles/097.pdf#page=37)

![С. 37 · рис. 12](source/097-037.jpg)

</details>

<details><summary>С. 38 · рис. 13</summary>

[С. 38 · рис. 13](../articles/097.pdf#page=38)

![С. 38 · рис. 13](source/097-038.jpg)

</details>

<details><summary>С. 39 · рис. 14</summary>

[С. 39 · рис. 14](../articles/097.pdf#page=39)

![С. 39 · рис. 14](source/097-039.jpg)

</details>

<details><summary>С. 40 · рис. 15</summary>

[С. 40 · рис. 15](../articles/097.pdf#page=40)

![С. 40 · рис. 15](source/097-040.jpg)

</details>

<details><summary>С. 41 · рис. 16, 17</summary>

[С. 41 · рис. 16, 17](../articles/097.pdf#page=41)

![С. 41 · рис. 16, 17](source/097-041.jpg)

</details>

<details><summary>С. 42 · рис. 18, 19</summary>

[С. 42 · рис. 18, 19](../articles/097.pdf#page=42)

![С. 42 · рис. 18, 19](source/097-042.jpg)

</details>

<details><summary>С. 43 · табл. 4, 5</summary>

[С. 43 · табл. 4, 5](../articles/097.pdf#page=43)

![С. 43 · табл. 4, 5](source/097-043.jpg)

</details>

<details><summary>С. 44 · табл. 6 · формулы</summary>

[С. 44 · табл. 6 · формулы](../articles/097.pdf#page=44)

![С. 44 · табл. 6 · формулы](source/097-044.jpg)

</details>

<details><summary>С. 45 · обозначения</summary>

[С. 45 · обозначения](../articles/097.pdf#page=45)

![С. 45 · обозначения](source/097-045.jpg)

</details>

<details><summary>С. 46 · табл. 7</summary>

[С. 46 · табл. 7](../articles/097.pdf#page=46)

![С. 46 · табл. 7](source/097-046.jpg)

</details>

<details><summary>С. 47 · обозначения</summary>

[С. 47 · обозначения](../articles/097.pdf#page=47)

![С. 47 · обозначения](source/097-047.jpg)

</details>

<details><summary>С. 48 · формулы</summary>

[С. 48 · формулы](../articles/097.pdf#page=48)

![С. 48 · формулы](source/097-048.jpg)

</details>

<details><summary>С. 49 · обозначения</summary>

[С. 49 · обозначения](../articles/097.pdf#page=49)

![С. 49 · обозначения](source/097-049.jpg)

</details>

<details><summary>С. 50 · обозначения</summary>

[С. 50 · обозначения](../articles/097.pdf#page=50)

![С. 50 · обозначения](source/097-050.jpg)

</details>

<details><summary>С. 51 · формулы</summary>

[С. 51 · формулы](../articles/097.pdf#page=51)

![С. 51 · формулы](source/097-051.jpg)

</details>
