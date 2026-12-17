# A Control-Barrier-Function-Based Algorithm for Policy Adaptation in Reinforcement Learning

Wenjian Hao, Zehui Lu, Nicolas Miguel, Shaoshuai Mou · 2025

Строка **14** · PDF статьи.

[Публикация](https://arxiv.org/pdf/2510.02720v1) · [Ссылка из исходной таблицы](https://arxiv.org/html/2510.02720v1) · [Сохранённый PDF](../articles/014.pdf)

## Проблема

Как выполнить шаг в сторону новой цели, если он ухудшает старую задачу сильнее допустимого?

## Главная идея

Адаптацию параметров политики рассматривают как управляемую динамическую систему. Барьерная функция ограничивает ухудшение исходной цели при оптимизации дополнительной.

## Как устроен подход

Барьер задаётся в пространстве параметров политики. Алгоритм ищет шаг, улучшающий новую цель и оставляющий прежний критерий в разрешённой области. Поэтому гарантия касается конкретного множества политик и предпосылок модели изменения параметров.

Пусть $h=G(\theta_G^*)-G(\theta)$. Запас $h+c$ положителен внутри допустимой области. Вдали от края можно тратить запас. На границе допустима лишь скорость, касательная к границе или направленная внутрь. Отсюда возникает коррекция обычного градиентного шага.

У прежнего оптимума запас до границы равен $c$. Если $c$ положителен, частью этого запаса можно пожертвовать ради новой цели. Когда исходное направление нарушает ограничение, поправка $a$ возвращает направление в допустимое множество. Актор обновляют с меньшим шагом, чем критик. Ограничение на производную относится к непрерывному движению и само по себе не исключает перескока границы при крупном конечном шаге. [С. 5](../articles/014.pdf#page=5)

```mermaid
flowchart TD
  n0["Исходная политика"]
  n1["градиент дополнительной стоимости"]
  n2["барьерная коррекция"]
  n3["обновление параметров"]
  n0 --> n1 --> n2 --> n3
```

[С. 1 · рис. 1](../articles/014.pdf#page=1)

![С. 1 · рис. 1](source/014-001.jpg)

## Формулы и обозначения

$$
B(\theta)=G(\theta_G^*)-G(\theta)+c\ge0
$$

$G$ — прежняя минимизируемая стоимость, $\theta_G^*$ — её исходное решение, $\theta$ — кандидат после адаптации, $c$ — допуск. Ухудшение прежнего критерия на величину больше $c$ выводит параметры за границу.

[Математический раздел первоисточника, II-A Problem Formulation](https://arxiv.org/html/2510.02720v1#S2.E1)

### Связь величин и смысл вычисления

$$
\dot\theta=-\nabla J(\theta)+a,\qquad \nabla h^\top\dot\theta+\kappa(h+c)\ge0
$$

$J$ — новая стоимость, $a$ — вектор коррекции скорости параметров. При фиксированном допуске $c$ функция $\kappa$ обращается в ноль на границе. Скалярное произведение показывает скорость изменения запаса. Если исходный шаг допустим, коррекция не нужна. В задаче оптимизации авторы также назначают цену ослаблению допуска.

## Результаты и вывод

Авторы проверили подход на Cartpole, Lunar Lander и четвероногом роботе. Гарантия связана с инвариантностью допустимого множества в модели обновления.

Барьер на стоимости политики сам по себе не доказывает физическую безопасность каждого состояния.

Для Cartpole дополнительно учитывали положение и скорость тележки. Во всех 50 тестовых эпизодах каждый сравниваемый метод удерживал равновесие 500 шагов. Различие проявилось именно в дополнительной стоимости. В этом опыте предложенный алгоритм снижал её быстрее базовых методов. [С. 8](../articles/014.pdf#page=8) · [С. 9](../articles/014.pdf#page=9)

## Пояснения к понятиям

Это учебные примеры для чтения обзора. Числа в них иллюстрируют расчёт и не являются результатами эксперимента.

<details><summary>Что меняется при замыкании обратной связи</summary>

$$
x_{t+1}=f(x_t,u_t,d_t),\quad y_t=h(x_t)+\epsilon_t,\quad u_t=\pi(y_{0:t},u_{0:t-1}).
$$

$x$ — физическое состояние, $y$ — доступное измерение, $u$ — команда, $d$ — внешнее воздействие, $\epsilon$ — ошибка измерения. Команда меняет следующее состояние, поэтому ошибка в одном месте влияет и на данные, по которым принимаются следующие решения.

**Пример.** Для скалярной модели $x_{t+1}=1{,}1x_t+u_t$ и регулятора $u_t=-kx_t$ отклонение умножается на $1{,}1-k$. При $k=0{,}4$ оно уменьшается с коэффициентом 0,7. При $k=2{,}3$ знак меняется и модуль растёт с коэффициентом 1,2. Увеличение реакции не всегда улучшает устойчивость.

**Четыре проверки.** Точность оценки состояния измеряют относительно эталона. Ошибку слежения — относительно задания. Для устойчивости анализируют эволюцию отклонений. Для ограничений измеряют сами нарушения. Ни один показатель автоматически не заменяет остальные.

</details>

<details><summary>Что можно вывести из таблицы успехов</summary>

Если 80 из 100 испытаний успешны, точечная оценка равна 0,8. При независимых испытаниях с общей вероятностью приближённая стандартная ошибка равна $\sqrt{0{,}8\cdot0{,}2/100}=0{,}04$. Она описывает неопределённость доли для данной модели. Если все эпизоды получены от одной обученной сети, это не оценка разброса между независимыми обучениями.

**Парные испытания.** На одинаковых стартах 12 прежних неудач стали успехами, а семь успехов превратились в неудачи. При 100 стартах прирост равен пяти процентным пунктам. Для анализа неопределённости существенны все 19 несовпадающих пар.

**Проценты и пункты.** Рост с 0,4 до 0,6 равен 20 процентным пунктам и 50% относительно исходного значения. При нулевой базе относительный прирост не определён. Если в статье не указано, как получено число, нельзя менять проценты на пункты только по внешнему виду таблицы.

**Что удалили в абляции.** Исключение одного механизма проверяет его добавочную пользу при остальных сохранённых условиях. Если вместе с модулем менялись число параметров, вычислительный бюджет и набор доступных данных, причина эффекта остаётся неоднозначной.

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

**II-A Problem Formulation**

[Блок 1 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.Ex1)

$$
\boldsymbol{\theta}_{G}^{*}=\arg\min_{\boldsymbol{\theta}\in\mathbb{R}^{p}}G(\boldsymbol{\theta}).
$$

[Блок 2 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.E1)

$$
G(\boldsymbol{\theta}_{G}^{*})-G(\boldsymbol{\theta})+c\geq 0,
$$

[Блок 3 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.E2X)

$$
\displaystyle\min_{(\boldsymbol{\theta},c)\in\mathbb{R}^{p+1}}
$$

[Блок 4 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.E2Xa)

$$
\displaystyle\text{subject to}
$$

[Блок 5 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.E3)

$$
\min_{\boldsymbol{\theta}\in\mathbb{R}^{p}}J(\boldsymbol{\theta})+w\parallel G(\boldsymbol{\theta}_{G}^{*})-G(\boldsymbol{\theta})\parallel^{2}.
$$

**II-B Problem Interpretation as Policy Adaptation in RL**

[Блок 6 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.E4)

$$
\boldsymbol{u}(t)=\boldsymbol{\mu}(\boldsymbol{x}(t),\boldsymbol{\theta}^{\mu}),
$$

**II-B1 Policy Adaptation Problem in RL**

[Блок 7 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.E5)

$$
\min_{\boldsymbol{\theta}^{\mu}\in\mathbb{R}^{p}}G(\boldsymbol{\theta}^{\mu})=\underset{\boldsymbol{x}(t)\sim\mathcal{P}_{0},\boldsymbol{u}(s)\sim\boldsymbol{\mu}}{\mathbb{E}}[\sum_{s=t}^{T}\hat{\gamma}^{s-t}\hat{\phi}(\boldsymbol{x}(s),\boldsymbol{u}(s))],
$$

[Блок 8 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.Ex2)

$$
\hat{Q}_{\mu}(\boldsymbol{x}_{t},\boldsymbol{u}_{t})=\underset{\boldsymbol{x}_{s>t}\sim\mathcal{P},\boldsymbol{u}_{s>t}\sim\boldsymbol{\mu}}{\mathbb{E}}[\sum_{s=t}^{T}\hat{\gamma}^{s-t}\hat{\phi}(\boldsymbol{x}(s),\boldsymbol{u}(s))|\boldsymbol{x}_{t},\boldsymbol{u}_{t}].
$$

[Блок 9 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.E6)

$$
\hat{Q}(\boldsymbol{x}_{t},\boldsymbol{u}_{t},\boldsymbol{\theta}^{\hat{Q}*})=\hat{Q}_{\mu}(\boldsymbol{x}_{t},\boldsymbol{u}_{t}).
$$

[Блок 10 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.E7)

$$
\boldsymbol{\theta}^{\hat{\mu}*}=\arg\min_{\boldsymbol{\theta}^{\mu}\in\mathbb{R}^{p}}\mathbb{E}_{\boldsymbol{x}_{t}\sim\rho_{\mu}}[\hat{Q}(\boldsymbol{x}_{t},\boldsymbol{\mu}(\boldsymbol{x}_{t},\boldsymbol{\theta}^{\mu}),\boldsymbol{\theta}^{\hat{Q}*})],
$$

[Блок 11 в первоисточнике](https://arxiv.org/html/2510.02720v1#S2.E8)

$$
\min_{\boldsymbol{\theta}^{\mu}\in\mathbb{R}^{p}}J(\boldsymbol{\theta}^{\mu})=\mathbb{E}_{\boldsymbol{x}(t)\sim\mathcal{P}_{0},\boldsymbol{u}(s)\sim\boldsymbol{\mu}}[\sum_{s=t}^{T}\gamma^{s-t}\phi(\boldsymbol{x}(s),\boldsymbol{u}(s))],
$$

**III-A Challenges and Key Ideas**

[Блок 12 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E11)

$$
\mathcal{C}_{\theta,c^{*}}=\{\boldsymbol{\theta}\in\mathbb{R}^{p}:h(\boldsymbol{\theta})+c^{*}\geq 0\}.
$$

[Блок 13 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E12)

$$
\sup_{\boldsymbol{a}\in\mathbb{R}^{p}}\{L_{f}B(\boldsymbol{\theta})+L_{g}B(\boldsymbol{\theta})\boldsymbol{a}\}\geq-\kappa(B(\boldsymbol{\theta})),
$$

[Блок 14 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E13)

$$
\mathcal{C}=\{\boldsymbol{\theta}\in\mathbb{R}^{p}:B(\boldsymbol{\theta})\geq 0\}.
$$

[Блок 15 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E14)

$$
\underbrace{L_{f}+L_{g}\boldsymbol{a}+\kappa(h(\boldsymbol{\theta})+c^{*})}_{\hat{g}(\boldsymbol{a},c^{*})}\geq 0,
$$

[Блок 16 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E15X)

$$
\displaystyle L_{f}
$$

[Блок 17 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E15Xa)

$$
\displaystyle L_{g}
$$

[Блок 18 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.Ex4)

$$
\hat{g}(\boldsymbol{a},c^{*})=\nabla_{\boldsymbol{\theta}}h(\boldsymbol{\theta})^{\prime}\boldsymbol{\dot{\theta}}+\kappa(h(\boldsymbol{\theta})+c^{*}),
$$

[Блок 19 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E16)

$$
\mathcal{C}_{\boldsymbol{\dot{\theta}},c^{*}}=\{\boldsymbol{\dot{\theta}}\in\mathbb{R}^{p}:\nabla_{\boldsymbol{\theta}}h(\boldsymbol{\theta})^{\prime}\boldsymbol{\dot{\theta}}+\kappa(h(\boldsymbol{\theta})+c^{*})\geq 0\}.
$$

[Блок 20 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E17X)

$$
\displaystyle(\boldsymbol{a}(\boldsymbol{\theta}),c^{*})=\arg\min_{(\boldsymbol{a},c)\in\mathbb{R}^{p+1}}
$$

[Блок 21 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E17Xa)

$$
\displaystyle\text{subject to}
$$

**III-B The Proposed Closed-Loop System**

[Блок 22 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E18)

$$
(\boldsymbol{a}(\boldsymbol{\theta}),c^{*})=\begin{cases}(\mathbf{0}_{p},0),&\text{if}\ L_{a}\geq 0,\\
(\frac{-L_{a}L_{g}^{\prime}}{L_{g}L_{g}^{\prime}+\gamma_{\mathrm{h}}^{2}/w},L_{b}),&\text{if}\ L_{a}<0,L_{b}\geq 0,\\
(\frac{-L_{a}L_{g}^{\prime}}{L_{g}L_{g}^{\prime}},0),&\text{if}\ L_{a}<0,L_{b}<0,\end{cases}
$$

[Блок 23 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.Ex6)

$$
\boldsymbol{a}(\boldsymbol{\theta})=\begin{cases}\mathbf{0}_{p},&\text{if}\ L_{a}+\gamma_{\mathrm{h}}c\geq 0,\\
\frac{-(L_{a}+\gamma_{\mathrm{h}}c)L_{g}^{\prime}}{L_{g}L_{g}^{\prime}},&\text{else}.\end{cases}
$$

**III-D1 Critic Update**

[Блок 24 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E19)

$$
\boldsymbol{\theta}_{k+1}^{Q}=\boldsymbol{\theta}_{k}^{Q}-\alpha_{Q}\nabla_{\boldsymbol{\theta}^{Q}}{\mathbf{L}}_{Q}(\boldsymbol{\theta}_{k}^{Q},\boldsymbol{\theta}_{k}^{\mu}),\quad\boldsymbol{\theta}_{0}^{Q},\boldsymbol{\theta}_{0}^{\mu}\ \text{given},
$$

**III-D2 Policy Adaptation using CBF-PA**

[Блок 25 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E20X)

$$
\displaystyle\boldsymbol{\theta}_{k+1}^{\mu}=\boldsymbol{\theta}_{k}^{\mu}-\alpha_{\mu}\Big(\mathbb{E}_{\boldsymbol{x}_{t}\sim\rho_{\mu}}[\nabla_{\boldsymbol{\theta}^{\mu}}Q(\boldsymbol{x}_{t},\boldsymbol{\mu}(\boldsymbol{x}_{t},\boldsymbol{\theta}_{k}^{\mu}),\boldsymbol{\theta}_{k+1}^{Q})]
$$

[Блок 26 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.E20Xa)

$$
\displaystyle-\boldsymbol{a}(\boldsymbol{\theta}_{k}^{\mu})\Big),
$$

[Блок 27 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.Ex10)

$$
\begin{aligned}\boldsymbol{\theta}^{\bar{Q}}&\leftarrow\tau\boldsymbol{\theta}^{Q}+(1-\tau)\boldsymbol{\theta}^{\bar{Q}},\\
\boldsymbol{\theta}^{\bar{\mu}}&\leftarrow\tau\boldsymbol{\theta}^{\mu}+(1-\tau)\boldsymbol{\theta}^{\bar{\mu}}.\end{aligned}
$$

**III-E Discussion of Discrete-Time Implementation**

[Блок 28 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.Ex11)

$$
\boldsymbol{\dot{\theta}}^{\mu}=-\mathbb{E}_{\boldsymbol{x}_{t}\sim\rho_{\mu}}[\nabla_{\boldsymbol{\theta}^{\mu}}Q(\boldsymbol{x}_{t},\boldsymbol{\mu}(\boldsymbol{x}_{t},\boldsymbol{\theta}^{\mu}),\boldsymbol{\theta}^{Q})]+\boldsymbol{a}(\boldsymbol{\theta}^{\mu}).
$$

[Блок 29 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.Ex12)

$$
\Delta\geq\frac{\alpha}{2}L_{B}\sup_{\boldsymbol{\theta}\in\mathbb{R}^{p},\boldsymbol{a}\in\mathcal{A}}\lVert-\nabla_{\boldsymbol{\theta}}J(\boldsymbol{\theta})+\boldsymbol{a}\rVert,
$$

[Блок 30 в первоисточнике](https://arxiv.org/html/2510.02720v1#S3.Ex13)

$$
L_{f}B(\boldsymbol{\theta})+L_{g}B(\boldsymbol{\theta})\boldsymbol{a}+\kappa(B(\boldsymbol{\theta})-\Delta)\geq 0
$$

**IV-A An Illustration Example**

[Блок 31 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.Ex14)

$$
\boldsymbol{\theta}_{G}^{*}=\begin{bmatrix}0&0\end{bmatrix}^{\top}=\arg\min_{\boldsymbol{\theta}\in\mathbb{R}^{2}}G(\boldsymbol{\theta}),\ \text{s.t.}\ x\geq 0,y\geq 0.
$$

[Блок 32 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.Ex15)

$$
\bar{G}=\textstyle\frac{1}{K}\sum_{k=1}^{K}G(\boldsymbol{\theta}_{k}).
$$

[Блок 33 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.E21X)

$$
\displaystyle\boldsymbol{\theta}_{k+1}=\boldsymbol{\theta}_{k}-\alpha(\nabla_{\theta}J(\boldsymbol{\theta_{k}})-\boldsymbol{a}(\boldsymbol{\theta}_{k})),
$$

[Блок 34 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.Ex16)

$$
\boldsymbol{\theta}_{k+1}=\boldsymbol{\theta}_{k}-\alpha\nabla_{\theta}J(\boldsymbol{\theta_{k}}),
$$

[Блок 35 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.Ex17)

$$
\boldsymbol{\theta}_{k+1}=\boldsymbol{\theta}_{k}-\alpha\nabla_{\theta}(J(\boldsymbol{\theta_{k}})+w(G(\boldsymbol{\theta_{k}})-G(\boldsymbol{\theta}^{*}))^{2}).
$$

**IV-B Cartpole Example**

[Блок 36 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.E22)

$$
\begin{aligned}&\boldsymbol{x}(t+1)=\boldsymbol{x}(t)+\dot{\boldsymbol{x}}(t)\Delta t,\\
&\ddot{p}_{\mathrm{x}}=\frac{u+lm_{\mathrm{p}}\dot{\theta}^{2}\sin(\theta)}{m_{\mathrm{c}}+m_{\mathrm{p}}}-\frac{lm_{\mathrm{p}}\ddot{\theta}\cos(\theta)}{m_{\mathrm{c}}+m_{\mathrm{p}}},\\
&\ddot{\theta}=\frac{g\sin(\theta)-\cos(\theta)(u+lm_{\mathrm{p}}\dot{\theta}^{2}\sin(\theta))/(m_{\mathrm{c}}+m_{\mathrm{p}})}{l(4/3-m_{\mathrm{p}}\cos(\theta)^{2}/(m_{\mathrm{c}}+m_{\mathrm{p}}))},\end{aligned}
$$

[Блок 37 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.E23)

$$
\hat{\phi}(\theta(t))=\begin{cases}-1,\quad&\text{if}-0.2095\leq\theta(t)\leq 0.2095,\\
0,\quad&\text{else}.\end{cases}
$$

[Блок 38 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.E24)

$$
\phi(p_{\mathrm{x}}(t),\dot{p}_{\mathrm{x}}(t))=0.1(p_{\mathrm{x}}(t)-2)^{2}+0.001\dot{p}_{\mathrm{x}}(t)^{2}.
$$

[Блок 39 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.Ex18)

$$
\phi_{t}^{BC}=\phi(p_{\mathrm{x}}(t),\dot{p}_{\mathrm{x}}(t))+w(\boldsymbol{\mu}(\boldsymbol{x}(t),\boldsymbol{\theta}^{\mu})-\boldsymbol{\mu}(\boldsymbol{x}(t),\boldsymbol{\theta}^{\hat{\mu}*}))^{2}.
$$

**IV-C Lunar Lander Example**

[Блок 40 в первоисточнике](https://arxiv.org/html/2510.02720v1#S4.E25)

$$
\phi(\boldsymbol{u}(t))=\boldsymbol{u}(t)^{\prime}\boldsymbol{u}(t).
$$

**V Real-World Demonstrations**

[Блок 41 в первоисточнике](https://arxiv.org/html/2510.02720v1#S5.E26)

$$
\boldsymbol{\dot{x}}=\begin{bmatrix}\dot{p}_{\mathrm{x}}\\
\dot{p}_{\mathrm{y}}\\
\dot{\theta}\end{bmatrix}=\begin{bmatrix}u_{\mathrm{v}}\cos(\theta)\\
u_{\mathrm{v}}\sin(\theta)\\
u_{\omega}\end{bmatrix},
$$

**V-A Policy Adaptation to a Different Target Position**

[Блок 42 в первоисточнике](https://arxiv.org/html/2510.02720v1#S5.E27)

$$
\hat{\phi}(\boldsymbol{x}(t))=\begin{cases}-(p_{\mathrm{x}}^{2}(t)+p_{\mathrm{y}}^{2}(t))+100,\quad&\text{if collision},\\
-(p_{\mathrm{x}}^{2}(t)+p_{\mathrm{y}}^{2}(t)),\quad&\text{else},\end{cases}
$$

[Блок 43 в первоисточнике](https://arxiv.org/html/2510.02720v1#S5.E28)

$$
\phi(\boldsymbol{x}(t))=\sqrt{(p_{\mathrm{x}}(t)-1.5)^{2}+p_{\mathrm{y}}^{2}(t)}.
$$

**V-B Policy Adaptation to an Additional Obstacle**

[Блок 44 в первоисточнике](https://arxiv.org/html/2510.02720v1#S5.E29)

$$
\phi(\boldsymbol{x}(t))=\begin{cases}\sqrt{(p_{\mathrm{x}}(t)-1.5)^{2}+p_{\mathrm{y}}^{2}(t)}+10,\quad&\text{if collision},\\
\sqrt{(p_{\mathrm{x}}(t)-1.5)^{2}+p_{\mathrm{y}}^{2}(t)},\quad&\text{else},\end{cases}
$$

**VII-A Proof of Lemma 1**

[Блок 45 в первоисточнике](https://arxiv.org/html/2510.02720v1#S7.E30)

$$
\begin{cases}\frac{\partial\mathcal{L}}{\partial\boldsymbol{a}}=\boldsymbol{a}^{\prime}-\lambda_{1}L_{g}=\mathbf{0}_{p},\\
\frac{\partial\mathcal{L}}{\partial c}=wc-\lambda_{1}\frac{\partial\kappa(h(\boldsymbol{\theta})+c)}{\partial c}-\lambda_{2}=0,\\
-\lambda_{1}(L_{f}+L_{g}\boldsymbol{a}+\kappa(h(\boldsymbol{\theta})+c)=0,\\
-\lambda_{2}c=0,\quad\lambda_{1}\geq 0,\quad\lambda_{2}\geq 0.\end{cases}
$$

[Блок 46 в первоисточнике](https://arxiv.org/html/2510.02720v1#S7.Ex20)

$$
\begin{cases}\text{if}\ \lambda_{1}=0,\lambda_{2}\geq 0,\quad&\boldsymbol{a}(\boldsymbol{\theta})=\mathbf{0}_{p},\ c^{*}=0,\\
\text{if}\ \lambda_{1}>0,\lambda_{2}=0,\quad&\boldsymbol{a}(\boldsymbol{\theta})=\frac{-L_{a}L_{g}^{\prime}}{L_{g}L_{g}^{\prime}+\gamma_{\mathrm{h}}^{2}/w},c^{*}=\frac{-\gamma_{\mathrm{h}}L_{a}}{wL_{g}L_{g}^{\prime}+\gamma_{\mathrm{h}}^{2}},\\
\text{if}\ \lambda_{1}>0,\lambda_{2}>0,\quad&\boldsymbol{a}(\boldsymbol{\theta})=\frac{-L_{a}L_{g}^{\prime}}{L_{g}L_{g}^{\prime}},c^{*}=0.\end{cases}
$$

**VII-B Proof of Lemma 2**

[Блок 47 в первоисточнике](https://arxiv.org/html/2510.02720v1#S7.E31.1)

$$
\displaystyle L_{f}
$$

[Блок 48 в первоисточнике](https://arxiv.org/html/2510.02720v1#S7.E31.2)

$$
\displaystyle L_{g}
$$

</details>

Нажмите на строку, чтобы увидеть страницу с подписями, шкалами и обозначениями. Ссылка над изображением открывает соответствующее место в PDF.

<details><summary>С. 2 · обозначения</summary>

[С. 2 · обозначения](../articles/014.pdf#page=2)

![С. 2 · обозначения](source/014-002.jpg)

</details>

<details><summary>С. 3 · формулы</summary>

[С. 3 · формулы](../articles/014.pdf#page=3)

![С. 3 · формулы](source/014-003.jpg)

</details>

<details><summary>С. 4 · формулы</summary>

[С. 4 · формулы](../articles/014.pdf#page=4)

![С. 4 · формулы](source/014-004.jpg)

</details>

<details><summary>С. 5 · формулы</summary>

[С. 5 · формулы](../articles/014.pdf#page=5)

![С. 5 · формулы](source/014-005.jpg)

</details>

<details><summary>С. 6 · формулы</summary>

[С. 6 · формулы](../articles/014.pdf#page=6)

![С. 6 · формулы](source/014-006.jpg)

</details>

<details><summary>С. 7 · рис. 2 · формулы</summary>

[С. 7 · рис. 2 · формулы](../articles/014.pdf#page=7)

![С. 7 · рис. 2 · формулы](source/014-007.jpg)

</details>

<details><summary>С. 8 · рис. 3, 4, 5 · обозначения</summary>

[С. 8 · рис. 3, 4, 5 · обозначения](../articles/014.pdf#page=8)

![С. 8 · рис. 3, 4, 5 · обозначения](source/014-008.jpg)

</details>

<details><summary>С. 9 · рис. 6, 7 · формулы</summary>

[С. 9 · рис. 6, 7 · формулы](../articles/014.pdf#page=9)

![С. 9 · рис. 6, 7 · формулы](source/014-009.jpg)

</details>

<details><summary>С. 10 · рис. 8, 9, 10 · формулы</summary>

[С. 10 · рис. 8, 9, 10 · формулы](../articles/014.pdf#page=10)

![С. 10 · рис. 8, 9, 10 · формулы](source/014-010.jpg)

</details>

<details><summary>С. 11 · рис. 11, 12 · формулы</summary>

[С. 11 · рис. 11, 12 · формулы](../articles/014.pdf#page=11)

![С. 11 · рис. 11, 12 · формулы](source/014-011.jpg)

</details>

<details><summary>С. 12 · рис. 13, 14 · формулы</summary>

[С. 12 · рис. 13, 14 · формулы](../articles/014.pdf#page=12)

![С. 12 · рис. 13, 14 · формулы](source/014-012.jpg)

</details>

<details><summary>С. 13 · рис. 15</summary>

[С. 13 · рис. 15](../articles/014.pdf#page=13)

![С. 13 · рис. 15](source/014-013.jpg)

</details>

<details><summary>С. 14 · формулы</summary>

[С. 14 · формулы](../articles/014.pdf#page=14)

![С. 14 · формулы](source/014-014.jpg)

</details>
