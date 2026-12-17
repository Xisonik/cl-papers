# Behavior-Consistent Deep Reinforcement Learning

Marcel Hussing, Liv G. d'Aliberti, Claas Voelcker, Benjamin Eysenbach, Eric Eaton · 2026

Строка **105** · PDF статьи.

[Публикация](https://arxiv.org/pdf/2605.21214) · [Ссылка из исходной таблицы](https://arxiv.org/abs/2605.21214) · [Сохранённый PDF](../articles/105.pdf)

## Проблема

Могут ли два обучения давать одинаковую отдачу, но совершенно разное поведение в одной точке пространства состояний?

## Главная идея

QED уменьшает расхождение поведения между независимыми запусками RL. Температуру выбирают по локальному несогласию критиков.

## Как устроен подход

QED добивается воспроизводимого поведения разных запусков обучения. Авторы связывают температуру политики с расхождением оценок ценности. Поскольку при обучении доступен один запуск, расхождение двух его критиков используют как приближение межзапускового расхождения.

Если два действия почти равноценны, малое расхождение критиков меняет победителя. QED повышает температуру там, где оценка нестабильна. Тогда небольшая разница ценности слабее меняет отношение вероятностей к общей опорной политике.

Внутри запуска два критика учатся на общих переходах. В одном состоянии из текущей политики берут восемь действий. Расхождения оценок сводят к экспектилю уровня 0,9, который сильнее учитывает крупные расхождения, и нормируют по размерности действия. При согласии критиков остаётся обычная настройка по целевой энтропии, а сверху температура ограничена значением 0,2. Если оба критика одинаково ошиблись, разность этого не покажет. [С. 6](../articles/105.pdf#page=6) · [С. 22](../articles/105.pdf#page=22)

```mermaid
flowchart TD
  n0["Состояние"]
  n1["два критика"]
  n2["расхождение"]
  n3["температура выбора действия"]
  n0 --> n1 --> n2 --> n3
```

[С. 2 · рис. 1](../articles/105.pdf#page=2)

![С. 2 · рис. 1](source/105-002.jpg)

## Формулы и обозначения

$$
\pi(a\mid s)\propto\pi_0(a\mid s)\exp(Q(s,a)/\alpha(s))
$$

$\pi_0$ — общая опорная политика, $Q$ — оценка команды $a$ в состоянии $s$, $\alpha(s)$ — температура. При большой температуре небольшие расхождения $Q$ слабее меняют распределение действий.

[Математический раздел первоисточника, KL-Constrained RL.](https://arxiv.org/html/2605.21214#S2.Ex3)

### Связь величин и смысл вычисления

$$
\alpha(s)=\max\left(\alpha_{\min},\frac{\Vert Q^{(1)}(s,\cdot)-Q^{(2)}(s,\cdot)\Vert _\infty}{\kappa}\right)
$$

$Q^{(1)},Q^{(2)}$ — две функции ценности, норма берёт наибольшее расхождение по действиям, $\kappa$ задаёт масштаб допуска, $\alpha_{\min}$ — нижний предел сглаживания. На практике расхождение внутри запуска служит заменой недоступного сравнения независимых обучений.

## Результаты и вывод

На 18 задачах непрерывного управления QED проверяли с двумя базовыми алгоритмами. Авторы сообщают уменьшение межзапускового расхождения политик до двух порядков и примерно 50%-е снижение дисперсии отдачи при сопоставимом качестве. Это показатель согласованности запусков, а не 50%-й прирост средней отдачи.

Основной эксперимент охватывает 18 задач dm_control, по десять случайных инициализаций. Сходная суммарная награда допускает разные действия в одном состоянии, поэтому совпадение средних результатов само по себе ещё не говорит о воспроизводимости поведения. [С. 22](../articles/105.pdf#page=22)

Рис. 1 сопоставляет действия на общих состояниях. Снижение разброса возвратов и сближение политик — разные выводы. Два одинаково ошибающихся критика могут дать малое расхождение при большой абсолютной ошибке.

[Результат и условия сравнения, с. 3](../articles/105.pdf#page=3)

## Пояснения к понятиям

Это учебные примеры для чтения обзора. Числа в них иллюстрируют расчёт и не являются результатами эксперимента.

<details><summary>Решение на несколько шагов вперёд. Актор, критик и целевая сеть</summary>

Рассмотрим робота, который может схватить предмет сразу или сначала переместить камеру. Немедленная награда второго действия может быть отрицательной из-за времени. При этом оно может повысить вероятность успешного захвата. Чтобы учесть этот эффект, действие оценивают вместе с его продолжением.

$$
G_t=\sum_{j=0}^{H-1}\gamma^jr_{t+j},\quad Q^\pi(s,a)=\mathbb E[G_t\mid s_t=s,a_t=a],\quad V^\pi(s)=\mathbb E_{a\sim\pi(\cdot\mid s)}Q^\pi(s,a).
$$

$H$ — число рассматриваемых шагов, $r$ — награда, $\gamma$ — дисконт, $\pi$ — правило выбора действий. Актор реализует $\pi$. Критик приближает $Q$ или $V$. Разность $A=Q-V$ показывает, насколько конкретное действие лучше типичного выбора в том же состоянии.

**Пример.** Немедленный захват даёт 0,5 в среднем. Осмотр стоит 0,1, но повышает ожидаемую награду следующего шага до 0,9. При $\gamma=0{,}9$ ценность осмотра равна $-0{,}1+0{,}9\cdot0{,}9=0{,}71$. При $\gamma=0{,}5$ она уже 0,35. Одни и те же наблюдения дают другое решение при другом горизонте планирования.

**Откуда берётся цель обучения.** На реальном переходе $(s,a,r,s')$ известна только первая награда. В цель подставляют $r+\gamma(1-d)V^-(s')$, где $d$ отмечает истинное завершение, а минус обозначает запаздывающую копию сети. Если и прогноз, и цель быстро меняются одними весами, исправление ошибки одновременно передвигает ориентир. Запаздывание ослабляет эту обратную связь. При техническом ограничении длины эпизода важно проверить, действительно ли задача завершилась.

</details>

<details><summary>Почему важен порядок аргументов KL и что именно сохраняет дистилляция</summary>

$$
D_{\rm KL}(p\Vert q)=\sum_a p(a)\log\frac{p(a)}{q(a)}
=\mathbb E_{a\sim p}[\log p(a)-\log q(a)].
$$

Первое распределение определяет, где усредняют. Если $p(a)>0$, а $q(a)=0$, штраф бесконечен. При натуральном логарифме результат измеряется в натах. KL не является симметричным расстоянием.

**Пример.** Для $p=(0{,}9,0{,}1)$ и $q=(0{,}5,0{,}5)$ получаем $D_{\rm KL}(p\Vert q)\approx0{,}368$, а в обратную сторону около 0,511. Перестановка аргументов меняет и градиент. Когда учитель $p$ фиксирован, минимизация первого выражения по ученику $q$ равносильна минимизации кросс-энтропии $-\sum_a p(a)\log q(a)$.

**В разных статьях объект сравнения разный.** Для политики это распределение действий при одном входе, для вариационного метода — распределение весов, для модели мира — распределение скрытого состояния. Малый KL по действиям на буфере не гарантирует совпадения вне буфера. Малый KL по скрытым кодам не заменяет проверку успешности поведения.

</details>

<details><summary>Что меняется при замыкании обратной связи</summary>

$$
x_{t+1}=f(x_t,u_t,d_t),\quad y_t=h(x_t)+\epsilon_t,\quad u_t=\pi(y_{0:t},u_{0:t-1}).
$$

$x$ — физическое состояние, $y$ — доступное измерение, $u$ — команда, $d$ — внешнее воздействие, $\epsilon$ — ошибка измерения. Команда меняет следующее состояние, поэтому ошибка в одном месте влияет и на данные, по которым принимаются следующие решения.

**Пример.** Для скалярной модели $x_{t+1}=1{,}1x_t+u_t$ и регулятора $u_t=-kx_t$ отклонение умножается на $1{,}1-k$. При $k=0{,}4$ оно уменьшается с коэффициентом 0,7. При $k=2{,}3$ знак меняется и модуль растёт с коэффициентом 1,2. Увеличение реакции не всегда улучшает устойчивость.

**Четыре проверки.** Точность оценки состояния измеряют относительно эталона. Ошибку слежения — относительно задания. Для устойчивости анализируют эволюцию отклонений. Для ограничений измеряют сами нарушения. Ни один показатель автоматически не заменяет остальные.

</details>

## Материалы первоисточника

<details><summary>Математические записи по разделам статьи</summary>

В приложении сохранён порядок блоков веб-версии, включая вспомогательные выражения. Ссылки ведут к исходным определениям. Если запись не удалось перенести, оставлена ссылка. Номера блоков могут отличаться от нумерации уравнений PDF.

**2 Preliminaries**

[Блок 1 в первоисточнике](https://arxiv.org/html/2605.21214#S2.Ex1)

$$
Q^{\pi}(s,a)=\mathbb{E}_{\tau\sim\pi}\Bigl[\sum_{t=0}^{\infty}\gamma^{t}\,r(s_{t},a_{t})\,\bigm|\,s_{0}=s,a_{0}=a\Bigr]
$$

**KL-Constrained RL.**

[Блок 2 в первоисточнике](https://arxiv.org/html/2605.21214#S2.Ex2)

$$
\max_{\pi}\;\;\mathbb{E}_{\tau\sim\pi}\Bigl[\sum_{t=0}^{\infty}\gamma^{t}\Bigl(r(s_{t},a_{t})\;-\;\alpha\,D_{\mathrm{KL}}\!\bigl(\pi(\cdot\mid s_{t})\,\|\,\pi_{0}(\cdot\mid s_{t})\bigr)\Bigr)\Bigr],
$$

[Блок 3 в первоисточнике](https://arxiv.org/html/2605.21214#S2.Ex3)

$$
\pi^{\star}(a\mid s)=\frac{\pi_{0}(a\mid s)\exp(Q^{\star}(s,a)/\alpha)}{\sum_{a^{\prime}\in\mathcal{A}}\pi_{0}(a^{\prime}\mid s)\exp(Q^{\star}(s,a^{\prime})/\alpha)\ }\kern 5.0pt.
$$

**Maximum Entropy RL.**

[Блок 4 в первоисточнике](https://arxiv.org/html/2605.21214#S2.Ex4)

$$
\pi^{\star}_{\rm ME}=\arg\max_{\pi}\;\mathbb{E}_{\tau\sim\pi}\Bigl[\sum_{t=0}^{\infty}\gamma^{t}\bigl(r(s_{t},a_{t})+\alpha\,H(\pi(\cdot\!\mid\!s_{t}))\bigr)\Bigr],
$$

[Блок 5 в первоисточнике](https://arxiv.org/html/2605.21214#S2.E1)

$$
\alpha_{\rm TE}\in\arg\min_{\alpha\in\mathbb{R}_{>0}}\mathbb{E}_{s\sim\mathcal{D},\;a\sim\pi(\cdot\mid s)}\Bigl[\alpha\bigl(-\log\pi(a\mid s)-H_{\text{target}}\bigr)\Bigr].
$$

**3 Behavior-consistent RL**

[Блок 6 в первоисточнике](https://arxiv.org/html/2605.21214#S3.E2)

$$
\mathcal{V}(\mathcal{A})\doteq\mathbb{E}_{\pi^{(i)},\pi^{(j)}\sim\mathcal{A}}\left[\mathbb{E}_{s\sim\mu_{\pi}}\left[D\left(\pi^{(i)}(\cdot\mid s),\pi^{(j)}(\cdot\mid s)\right)\right]\right].
$$

**4 High-temperature maximum entropy RL**

[Блок 7 в первоисточнике](https://arxiv.org/html/2605.21214#S4.E3)

$$
\alpha(s)\doteq\max\left\{\alpha_{\min},\frac{\|Q^{(1)}(s,\cdot)-Q^{(2)}(s,\cdot)\|_{\infty}}{\kappa}\right\}.
$$

[Блок 8 в первоисточнике](https://arxiv.org/html/2605.21214#S4.Ex5)

$$
D_{\mathrm{KL}}(\pi^{(1)}(\cdot\mid s)\|\pi^{(2)}(\cdot\mid s))\leq 2\kappa\kern 5.0pt.
$$

[Блок 9 в первоисточнике](https://arxiv.org/html/2605.21214#S4.Ex6)

$$
(\mathcal{T}_{\alpha}Q)(s,a)\doteq r(s,a)+\gamma\mathbb{E}_{s^{\prime}\sim P(\cdot\mid s,a)}\left[\alpha(s^{\prime})\log\sum_{a^{\prime}\in\mathcal{A}}\exp\left(\frac{Q(s^{\prime},a^{\prime})}{\alpha(s^{\prime})}\right)\right].
$$

[Блок 10 в первоисточнике](https://arxiv.org/html/2605.21214#S4.Ex7)

**5.1 An empirical proxy for setting α⁡(s)\alpha(s)**

[Блок 11 в первоисточнике](https://arxiv.org/html/2605.21214#S5.Ex8)

$$
\widetilde{\Delta}(s;Q_{\theta_{1}},Q_{\theta_{2}})=\operatorname{Expectile}_{\tau}\Bigl(\bigl\{|Q_{\theta_{1}}(s,a_{i})-Q_{\theta_{2}}(s,a_{i})|\bigr\}_{i=1}^{N}\,\big|\,a_{i}\sim\pi(\cdot\mid s)\Bigr).
$$

[Блок 12 в первоисточнике](https://arxiv.org/html/2605.21214#S5.E4)

$$
\alpha_{\text{QED}}(s)=\operatorname{clip}\left(\frac{\widetilde{\Delta}(s;Q_{\theta_{1}},Q_{\theta_{2}})}{kd},\alpha_{\min},\alpha_{\max}\right),
$$

**A.1 Proof of Theorem 4.1**

[Блок 13 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E5)

$$
\alpha(s)\doteq\max\left\{\alpha_{\min},\frac{\|Q^{(1)}(s,\cdot)-Q^{(2)}(s,\cdot)\|_{\infty}}{\kappa}\right\}.
$$

[Блок 14 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex9)

$$
D_{\mathrm{KL}}(\pi^{(1)}(\cdot\mid s)\|\pi^{(2)}(\cdot\mid s))\leq 2\kappa.
$$

[Блок 15 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex10)

$$
\log\frac{\pi^{(1)}(a\mid s)}{\pi^{(2)}(a\mid s)}=\frac{Q^{(1)}(s,a)-Q^{(2)}(s,a)}{\alpha(s)}+\log\frac{Z^{(2)}}{Z^{(1)}}.
$$

[Блок 16 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex11)

$$
D_{\mathrm{KL}}(\pi^{(1)}\|\pi^{(2)})=\frac{\mathbb{E}_{a\sim\pi^{(1)}}[Q^{(1)}(s,a)-Q^{(2)}(s,a)]}{\alpha(s)}+\log\frac{Z^{(2)}}{Z^{(1)}}.
$$

[Блок 17 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex12)

$$
\frac{\mathbb{E}_{a\sim\pi^{(1)}}[Q^{(1)}(s,a)-Q^{(2)}(s,a)]}{\alpha(s)}\leq\frac{\mathbb{E}_{a\sim\pi^{(1)}}[|Q^{(1)}(s,a)-Q^{(2)}(s,a)|]}{\alpha(s)}\leq\frac{\|Q^{(1)}(s,\cdot)-Q^{(2)}(s,\cdot)\|_{\infty}}{\alpha(s)}.
$$

[Блок 18 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex15)

$$
\log\frac{Z^{(2)}}{Z^{(1)}}\leq\frac{\|Q^{(1)}(s,\cdot)-Q^{(2)}(s,\cdot)\|_{\infty}}{\alpha(s)}.
$$

[Блок 19 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex16)

$$
D_{\mathrm{KL}}(\pi^{(1)}\|\pi^{(2)})\leq\frac{2\|Q^{(1)}(s,\cdot)-Q^{(2)}(s,\cdot)\|_{\infty}}{\alpha(s)}.
$$

**Symmetric KL.**

[Блок 20 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex17)

$$
D_{\mathrm{KL}}(\pi^{(1)}\|\pi^{(2)})\leq 2\kappa,\qquad D_{\mathrm{KL}}(\pi^{(2)}\|\pi^{(1)})\leq 2\kappa.
$$

[Блок 21 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex18)

$$
\frac{1}{2}\left[D_{\mathrm{KL}}(\pi^{(1)}\|\pi^{(2)})+D_{\mathrm{KL}}(\pi^{(2)}\|\pi^{(1)})\right]\leq 2\kappa.
$$

**A.2 Proof of Theorem 4.2**

[Блок 22 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex19)

$$
(\mathcal{T}_{\alpha}Q)(s,a)\doteq r(s,a)+\gamma\mathbb{E}_{s^{\prime}\sim P(\cdot\mid s,a)}\left[\alpha(s^{\prime})\log\sum_{a^{\prime}\in\mathcal{A}}\exp\left(\frac{Q(s^{\prime},a^{\prime})}{\alpha(s^{\prime})}\right)\right].
$$

[Блок 23 в первоисточнике](https://arxiv.org/html/2605.21214#A1.Ex20)

$$
\|Q_{t}^{(i)}-Q^{\star}\|_{\infty}\leq\gamma^{t}\|Q_{0}^{(i)}-Q^{\star}\|_{\infty}+\frac{\gamma\alpha_{\min}\log|\mathcal{A}|}{1-\gamma}(1-\gamma^{t})+\frac{\Delta_{0}\log|\mathcal{A}|}{\kappa}\,t\gamma^{t}.
$$

[Блок 24 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E6)

$$
0\leq(\mathcal{T}_{\alpha}Q)(s,a)-(\mathcal{T}Q)(s,a)\leq\gamma\log|\mathcal{A}|\,\mathbb{E}_{s^{\prime}\sim P(\cdot\mid s,a)}[\alpha(s^{\prime})].
$$

[Блок 25 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E7)

$$
\|\mathcal{T}_{\alpha_{t}}Q-\mathcal{T}Q\|_{\infty}\leq\gamma\log|\mathcal{A}|\,\|\alpha_{t}\|_{\infty}.
$$

[Блок 26 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E8)

$$
\|Q_{t+1}^{(1)}-Q_{t+1}^{(2)}\|_{\infty}=\|\mathcal{T}_{\alpha_{t}}Q_{t}^{(1)}-\mathcal{T}_{\alpha_{t}}Q_{t}^{(2)}\|_{\infty}\leq\gamma\|Q_{t}^{(1)}-Q_{t}^{(2)}\|_{\infty}.
$$

[Блок 27 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E9)

$$
\|Q_{t}^{(1)}-Q_{t}^{(2)}\|_{\infty}\leq\gamma^{t}\Delta_{0}.
$$

[Блок 28 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E10)

$$
\|\alpha_{t}\|_{\infty}\leq\alpha_{\min}+\frac{\|Q_{t}^{(1)}-Q_{t}^{(2)}\|_{\infty}}{\kappa}\leq\alpha_{\min}+\frac{\gamma^{t}\Delta_{0}}{\kappa}.
$$

[Блок 29 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E11X)

$$
\displaystyle e_{t+1}^{(i)}
$$

[Блок 30 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E11Xa)

$$
\displaystyle\leq\|\mathcal{T}Q_{t}^{(i)}-\mathcal{T}Q^{\star}\|_{\infty}+\|\mathcal{T}_{\alpha_{t}}Q_{t}^{(i)}-\mathcal{T}Q_{t}^{(i)}\|_{\infty}
$$

[Блок 31 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E11Xb)

$$
\displaystyle\leq\gamma e_{t}^{(i)}+\gamma\log|\mathcal{A}|\left(\alpha_{\min}+\frac{\gamma^{t}\Delta_{0}}{\kappa}\right).
$$

[Блок 32 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E12X)

$$
\displaystyle e_{t}^{(i)}
$$

[Блок 33 в первоисточнике](https://arxiv.org/html/2605.21214#A1.E12Xa)

$$
\displaystyle=\gamma^{t}e_{0}^{(i)}+\frac{\gamma\alpha_{\min}\log|\mathcal{A}|}{1-\gamma}(1-\gamma^{t})+\frac{\Delta_{0}\log|\mathcal{A}|}{\kappa}\,t\gamma^{t}.
$$

**On-policy inter-run evaluation.**

[Блок 34 в первоисточнике](https://arxiv.org/html/2605.21214#A5.Ex21)

$$
\tilde{\pi}_{i}(\cdot\mid s)=\mathcal{N}(\mu_{i}(s),\operatorname{diag}(\sigma_{i}^{2}(s))),\qquad\tilde{\pi}_{j}(\cdot\mid s)=\mathcal{N}(\mu_{j}(s),\operatorname{diag}(\sigma_{j}^{2}(s))).
$$

[Блок 35 в первоисточнике](https://arxiv.org/html/2605.21214#A5.Ex22)

$$
D_{m}(\pi_{i},\pi_{j})=\frac{1}{|\mathcal{S}_{\mathrm{eval}}^{m,t}|}\sum_{s\in\mathcal{S}_{\mathrm{eval}}^{m,t}}\frac{1}{2}\left[D_{\mathrm{KL}}\bigl(\tilde{\pi}_{i}(\cdot\mid s)\,\|\,\tilde{\pi}_{j}(\cdot\mid s)\bigr)+D_{\mathrm{KL}}\bigl(\tilde{\pi}_{j}(\cdot\mid s)\,\|\,\tilde{\pi}_{i}(\cdot\mid s)\bigr)\right].
$$

[Блок 36 в первоисточнике](https://arxiv.org/html/2605.21214#A5.Ex23)

$$
\mathcal{V}_{m}(t)=\frac{1}{I(I-1)}\sum_{i\neq j}D_{m}(\pi_{i},\pi_{j}),
$$

</details>

Нажмите на строку, чтобы увидеть страницу с подписями, шкалами и обозначениями. Ссылка над изображением открывает соответствующее место в PDF.

<details><summary>С. 3 · обозначения</summary>

[С. 3 · обозначения](../articles/105.pdf#page=3)

![С. 3 · обозначения](source/105-003.jpg)

</details>

<details><summary>С. 4 · формулы</summary>

[С. 4 · формулы](../articles/105.pdf#page=4)

![С. 4 · формулы](source/105-004.jpg)

</details>

<details><summary>С. 5 · формулы</summary>

[С. 5 · формулы](../articles/105.pdf#page=5)

![С. 5 · формулы](source/105-005.jpg)

</details>

<details><summary>С. 6 · формулы</summary>

[С. 6 · формулы](../articles/105.pdf#page=6)

![С. 6 · формулы](source/105-006.jpg)

</details>

<details><summary>С. 7 · формулы</summary>

[С. 7 · формулы](../articles/105.pdf#page=7)

![С. 7 · формулы](source/105-007.jpg)

</details>

<details><summary>С. 8 · рис. 2 · обозначения</summary>

[С. 8 · рис. 2 · обозначения](../articles/105.pdf#page=8)

![С. 8 · рис. 2 · обозначения](source/105-008.jpg)

</details>

<details><summary>С. 9 · рис. 3 · обозначения</summary>

[С. 9 · рис. 3 · обозначения](../articles/105.pdf#page=9)

![С. 9 · рис. 3 · обозначения](source/105-009.jpg)

</details>

<details><summary>С. 10 · рис. 4 · обозначения</summary>

[С. 10 · рис. 4 · обозначения](../articles/105.pdf#page=10)

![С. 10 · рис. 4 · обозначения](source/105-010.jpg)

</details>

<details><summary>С. 11 · рис. 5 · обозначения</summary>

[С. 11 · рис. 5 · обозначения](../articles/105.pdf#page=11)

![С. 11 · рис. 5 · обозначения](source/105-011.jpg)

</details>

<details><summary>С. 12 · рис. 6 · обозначения</summary>

[С. 12 · рис. 6 · обозначения](../articles/105.pdf#page=12)

![С. 12 · рис. 6 · обозначения](source/105-012.jpg)

</details>

<details><summary>С. 19 · формулы</summary>

[С. 19 · формулы](../articles/105.pdf#page=19)

![С. 19 · формулы](source/105-019.jpg)

</details>

<details><summary>С. 20 · формулы</summary>

[С. 20 · формулы](../articles/105.pdf#page=20)

![С. 20 · формулы](source/105-020.jpg)

</details>

<details><summary>С. 21 · табл. 1, 2 · формулы</summary>

[С. 21 · табл. 1, 2 · формулы](../articles/105.pdf#page=21)

![С. 21 · табл. 1, 2 · формулы](source/105-021.jpg)

</details>

<details><summary>С. 22 · обозначения</summary>

[С. 22 · обозначения](../articles/105.pdf#page=22)

![С. 22 · обозначения](source/105-022.jpg)

</details>

<details><summary>С. 23 · рис. 7 · обозначения</summary>

[С. 23 · рис. 7 · обозначения](../articles/105.pdf#page=23)

![С. 23 · рис. 7 · обозначения](source/105-023.jpg)

</details>

<details><summary>С. 25 · рис. 8 · обозначения</summary>

[С. 25 · рис. 8 · обозначения](../articles/105.pdf#page=25)

![С. 25 · рис. 8 · обозначения](source/105-025.jpg)

</details>

<details><summary>С. 26 · рис. 9 · обозначения</summary>

[С. 26 · рис. 9 · обозначения](../articles/105.pdf#page=26)

![С. 26 · рис. 9 · обозначения](source/105-026.jpg)

</details>

<details><summary>С. 27 · рис. 10 · обозначения</summary>

[С. 27 · рис. 10 · обозначения](../articles/105.pdf#page=27)

![С. 27 · рис. 10 · обозначения](source/105-027.jpg)

</details>

<details><summary>С. 28 · рис. 11 · обозначения</summary>

[С. 28 · рис. 11 · обозначения](../articles/105.pdf#page=28)

![С. 28 · рис. 11 · обозначения](source/105-028.jpg)

</details>
