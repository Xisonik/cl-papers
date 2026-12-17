# A Unified Causal-Origin Taxonomy of Distributional Shifts in Reinforcement Learning

Ardianto Wibowo, Paulo E Santos, Amer Baghdadi, Matthew Stephenson, Karl Sammut, Jean-Philippe Diguet · 2026

Строка **35** · PDF статьи.

[Публикация](https://arxiv.org/pdf/2606.16933v2) · [Ссылка из исходной таблицы](https://arxiv.org/html/2606.16933v2) · [Сохранённый PDF](../articles/035.pdf)

## Проблема

Можно ли по изменению распределения наблюдений понять, какой компонент системы стал работать иначе?

## Главная идея

Таксономия описывает сдвиг по его причинному источнику в процессе взаимодействия агента со средой. Это позволяет различать внешне похожие ухудшения.

## Как устроен подход

Таксономия разбирает, какой механизм изменил распределение траекторий. Это позволяет различить дрейф датчика, замену политики, изменение физики и изменение правила вознаграждения, которые могут выглядеть одинаково по суммарному падению отдачи.

Камера может снимать темнее при том же положении. Возможен и другой случай — новая стратегия чаще заезжает в тёмную часть карты. Гистограммы яркости похожи, но в первом случае меняется условный канал наблюдения, во втором — частота посещения состояний.

Источники сдвига могут сочетаться. Например, после замены камеры прежняя политика выбирает другие действия, и робот попадает в ранее редкие позы. Чтобы отделить первичное изменение датчика от последствий новых посещений, полезно сначала сравнить выходы камер при фиксированных позах. Затем при одинаковых начальных состояниях и командах сопоставляют физические переходы. Для проверки политики отдельно фиксируют подаваемые ей наблюдения. [С. 3](../articles/035.pdf#page=3) · [С. 11](../articles/035.pdf#page=11)

```mermaid
flowchart TD
  n0["Фактор изменения"]
  n1["затронутый компонент процесса"]
  n2["измерение деградации"]
  n3["оценка восстановления"]
  n0 --> n1 --> n2 --> n3
```

[С. 9 · рис. 1](../articles/035.pdf#page=9)

![С. 9 · рис. 1](source/035-009.jpg)

## Формулы и обозначения

$$
p(s,o,a,s',r)=p(s)p(o\mid s)\pi(a\mid o)p(s'\mid s,a)p(r\mid s,a,s')
$$

$s,s'$ — соседние состояния, $o$ — наблюдение, $a$ — действие, $r$ — награда, $\pi$ — политика. Каждый множитель относится к отдельному звену причинной цепочки.

[Математический раздел первоисточника, 4.1 Internal and External Shift under the MDP formulation](https://arxiv.org/html/2606.16933v2#S4.E6)

### Связь величин и смысл вычисления

$$
p_t(o)=\int p_t(o\mid s)\,d_t(s)\,ds
$$

$d_t$ задаёт посещаемость состояний $s$, $p_t(o\mid s)$ — канал измерения, $p_t(o)$ — наблюдаемое распределение. Интегрирование скрывает источник изменения. Это следствие факторизации ниже для одного временного среза.

## Результаты и вывод

Результат — таксономия и протокол оценки. Их вклад состоит в сопоставимости сценариев, а не в превосходстве нового контроллера.

Рис. 3 полезен как порядок диагностики. Сравнение кадров в фиксированных позах проверяет датчик, сравнение переходов при одинаковой команде — динамику. Одного падения отдачи для выбора способа адаптации мало.

## Пояснения к понятиям

Это учебные примеры для чтения обзора. Числа в них иллюстрируют расчёт и не являются результатами эксперимента.

<details><summary>Откуда берётся скрытое состояние и зачем сравнивают два прогноза</summary>

Один и тот же кадр почти неподвижной стопы возможен перед началом скольжения и после остановки. Скрытое состояние $z_t$ кодирует недоступную напрямую причину или полезное сжатие истории. Оно не обязано содержать отдельно читаемую координату трения.

$$
p^-(z_t)=\int p(z_t\mid z_{t-1},a_{t-1})\,q_{t-1}(z_{t-1})\,dz_{t-1},\qquad q_t(z_t)\propto p(o_t\mid z_t)p^-(z_t).
$$

Первое выражение переносит прежнюю неопределённость вперёд после действия $a$. Второе учитывает показание $o$. Знак пропорциональности означает, что произведение нормируется до единичной суммарной вероятности. В нейросетевой реализации обе операции могут приближаться обученными блоками.

**Пример.** До измерения вероятность скольжения 0,2. Наблюдаемый признак встречается с вероятностью 0,8 при скольжении и 0,1 без него. После измерения вероятность становится $0{,}8\cdot0{,}2/(0{,}8\cdot0{,}2+0{,}1\cdot0{,}8)=2/3$. Так один шаг меняет представление о режиме без единого обновления весов.

**Предел вывода.** Если два режима дают одинаковую историю при данных действиях, один лишь более мощный кодировщик их не различит. Нужен другой информативный сигнал или действие. При оценке модели мира различают реконструкцию с доступным будущим кадром и открытый многошаговый прогноз, которому этот кадр недоступен.

</details>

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

## Материалы первоисточника

<details><summary>Математические записи по разделам статьи</summary>

В приложении сохранён порядок блоков веб-версии, включая вспомогательные выражения. Ссылки ведут к исходным определениям. Если запись не удалось перенести, оставлена ссылка. Номера блоков могут отличаться от нумерации уравнений PDF.

**2.1 Classical Dataset Shift in Machine Learning**

[Блок 1 в первоисточнике](https://arxiv.org/html/2606.16933v2#S2.E1)

$$
P(x,y)=P(y|x)\,P(x),
$$

[Блок 2 в первоисточнике](https://arxiv.org/html/2606.16933v2#S2.Ex1)

$$
x=f(x_{0})
$$

**2.2 Markov Decision Processes in Reinforcement Learning**

[Блок 3 в первоисточнике](https://arxiv.org/html/2606.16933v2#S2.E2)

$$
p(o\mid s)=\Pr\{O_{t}=o\mid S_{t}=s\}.
$$

**2.3 In-Distribution (ID) and Out-of-Distribution (OOD)**

[Блок 4 в первоисточнике](https://arxiv.org/html/2606.16933v2#S2.Ex2)

$$
P_{\text{train}}(X,Y)=P_{\text{deploy}}(X,Y).
$$

[Блок 5 в первоисточнике](https://arxiv.org/html/2606.16933v2#S2.Ex3)

$$
P_{\text{train}}(X,Y)\neq P_{\text{deploy}}(X,Y).
$$

**2.4 Stationarity and Non-Stationarity**

[Блок 6 в первоисточнике](https://arxiv.org/html/2606.16933v2#S2.Ex4)

$$
P(Z_{t_{1}},\dots,Z_{t_{k}})=P(Z_{t_{1}+\tau},\dots,Z_{t_{k}+\tau}).
$$

[Блок 7 в первоисточнике](https://arxiv.org/html/2606.16933v2#S2.Ex5)

$$
P(X_{t+1}=x^{\prime}\mid X_{t}=x)=P(x^{\prime}\mid x),
$$

****

[Блок 8 в первоисточнике](https://arxiv.org/html/2606.16933v2#S3.E3)

$$
\frac{q^{\pi^{c}}(\tau)}{p^{\pi}(\tau)}=\prod_{t}\underbrace{\frac{q(s_{t+1}\mid s_{t},a_{t})}{p(s_{t+1}\mid s_{t},a_{t})}}_{\text{model bias}}\;\prod_{t}\underbrace{\frac{\pi^{c}(a_{t}\mid s_{t})}{\pi(a_{t}\mid s_{t})}}_{\text{policy shift}}.
$$

[Блок 9 в первоисточнике](https://arxiv.org/html/2606.16933v2#S3.E4)

$$
d^{\text{train}}\xrightarrow{\ \text{guide}\ }\pi_{k+1}\xrightarrow{\ \text{rollout}\ }d^{\pi_{k+1}},\qquad\eta(\pi_{k+1}).
$$

[Блок 29 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex26)

$$
w_{1}=-0.7486,\quad b_{1}=0.1359,\qquad w_{2}=0.2063,\quad b_{2}=-0.4605.
$$

[Блок 30 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex28)

$$
\pi_{\text{FP32}}(x)=\arg\max_{a}Q_{\text{FP32}}(a)=a_{1}.
$$

[Блок 31 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex30)

$$
z_{1q}=x_{q}w_{1q}+b_{1q}=44\cdot(-95)+17=-4163,\qquad z_{2q}=x_{q}w_{2q}+b_{2q}=44\cdot 26-58=1086.
$$

[Блок 32 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex31)

$$
Q_{\text{INT8}}(a_{1})=\frac{z_{1q}}{127^{2}}\approx-0.2581,\qquad Q_{\text{INT8}}(a_{2})=\frac{z_{2q}}{127^{2}}\approx 0.0673.
$$

[Блок 33 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex32)

$$
\pi_{\text{INT8}}(x)=\arg\max_{a}Q_{\text{INT8}}(a)=a_{2}.
$$

**4.1 Internal and External Shift under the MDP formulation**

[Блок 10 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.E5)

$$
s\sim p(s),\qquad o\sim p(o\mid s),\qquad a\sim\pi(a\mid o),\qquad s^{\prime}\sim p(s^{\prime}\mid s,a),\qquad r\sim p(r\mid s,a,s^{\prime}).
$$

[Блок 11 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.E6)

$$
p(s,o,a,s^{\prime},r)=p(s)\,p(o\mid s)\,\pi(a\mid o)\,p(s^{\prime}\mid s,a)\,p(r\mid s,a,s^{\prime}),
$$

[Блок 12 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.Ex6)

$$
X=(s,o),\qquad Y=(a,s^{\prime},r).
$$

[Блок 13 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.E9)

$$
p(Y\mid X)=\pi(a\mid o)\,p(s^{\prime}\mid s,a)\,p(r\mid s,a,s^{\prime}),\qquad p(X)=p(o\mid s)\,p(s),
$$

[Блок 14 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.E10)

$$
p(s,o,a,s^{\prime},r)=\underbrace{p(s)\,p(s^{\prime}\mid s,a)\,p(r\mid s,a,s^{\prime})}_{\text{External (Environment-driven)}}\;\;\underbrace{p(o\mid s)\,\pi(a\mid o)}_{\text{Internal (Agent-driven)}}.
$$

**4.3 Formal Definition of Distributional Shift in RL**

[Блок 15 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.Ex13)

$$
p_{\mathrm{pre}}(o,s,a,s^{\prime},r)\neq p_{\mathrm{post}}(o,s,a,s^{\prime},r).
$$

[Блок 16 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.Ex14)

$$
p(s),\quad p(o\mid s),\quad\pi(a\mid o),\quad p(s^{\prime}\mid s,a),\quad p(r\mid s,a,s^{\prime}).
$$

[Блок 17 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.Ex16)

$$
p_{\text{pre}}(o\mid s)\neq p_{\text{post}}(o\mid s)\quad\text{or}\quad\pi_{\text{pre}}(a\mid o)\neq\pi_{\text{post}}(a\mid o).
$$

**4.4 Distributional Shift Extension to Decentralized MARL**

[Блок 18 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.Ex17)

$$
p(s^{\prime}\mid s,a,a^{-1}),\qquad p(r\mid s,a,a^{-1},s^{\prime}),
$$

[Блок 19 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.Ex18)

$$
p(s^{\prime}\mid s,a,\pi_{a^{-1}})=\sum_{a^{-1}}p(s^{\prime}\mid s,a,a^{-1})\,\pi_{a^{-1}}(a^{-1}\mid o^{-1}),
$$

[Блок 20 в первоисточнике](https://arxiv.org/html/2606.16933v2#S4.Ex19)

**5.3.3 Reward-mechanism shift (p⁡(r∣s,a,s′)p(r\mid s,a,s^{\prime}))**

[Блок 21 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.E11)

$$
R_{\text{train}}(s_{t},a_{t},s_{t+1})=\begin{cases}+R_{g},&\text{if }s_{t+1}\text{ reaches the goal},\\
-1,&\text{otherwise}.\end{cases}
$$

[Блок 22 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.E12)

$$
R_{\text{test}}(s_{t},a_{t},s_{t+1},t)=\begin{cases}+R_{g},&\text{if }s_{t+1}\text{ reaches the goal and }t\leq T_{\max},\\
-\lambda,&\text{if the episode terminates without success}\\
&\text{or if success occurs at }t>T_{\max},\\
-1,&\text{otherwise}.\end{cases}
$$

**5.4.1 Observation-mapping shift (p⁡(o∣s)p(o\mid s))**

[Блок 23 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex20)

$$
\tilde{o}=\operatorname{roll}\!\big(\operatorname{roll}(o,n,\text{axis}=0),\;n,\;\text{axis}=1\big).
$$

[Блок 24 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex21)

$$
o=\begin{bmatrix}1&2&3\\
4&5&6\\
7&8&9\end{bmatrix}.
$$

[Блок 25 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex22)

$$
\operatorname{roll}(o,1,0)=\begin{bmatrix}7&8&9\\
1&2&3\\
4&5&6\end{bmatrix},
$$

[Блок 26 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex23)

$$
\tilde{o}=\operatorname{roll}\!\big(\operatorname{roll}(o,1,0),\,1,1\big)=\begin{bmatrix}9&7&8\\
3&1&2\\
6&4&5\end{bmatrix}.
$$

**5.4.2 Policy-induced shift (π⁡(a∣o)\pi(a\mid o))**

[Блок 27 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex24)

$$
\tilde{x}=Q(x;n_{\text{bits}},c),
$$

[Блок 28 в первоисточнике](https://arxiv.org/html/2606.16933v2#S5.Ex25)

$$
Q(x;n,c)=\frac{\operatorname{round}\!\big(\operatorname{clip}(x,-c,c)\,\tfrac{q_{\max}}{c}\big)}{\tfrac{q_{\max}}{c}},\qquad q_{\max}=2^{\,n-1}-1.
$$

**6.1 User-defined Variables**

[Блок 34 в первоисточнике](https://arxiv.org/html/2606.16933v2#S6.E13)

$$
\mathcal{T}_{\text{shift}}=\left\{t\;\middle|\;\Delta_{\text{current}}(t)<(1-\delta_{\text{detect}})\cdot\mathrm{Mean}(\mathcal{W}_{\text{pre}}(t))\right\}.
$$

**6.2 Evaluation Metrics**

[Блок 35 в первоисточнике](https://arxiv.org/html/2606.16933v2#S6.E14)

$$
\Delta_{\text{shift}}=\mathrm{Mean}(\mathcal{W}_{\text{pre}})-\mathcal{W}_{\text{post}}(t_{\text{shift}}+1),
$$

[Блок 36 в первоисточнике](https://arxiv.org/html/2606.16933v2#S6.E15)

$$
\Delta_{\text{drop}}=\mathrm{Mean}(\mathcal{W}_{\text{pre}})-\min(\mathcal{W}_{\text{post}}).
$$

[Блок 37 в первоисточнике](https://arxiv.org/html/2606.16933v2#S6.E16)

$$
t_{\min}=\arg\min(\mathcal{W}_{\text{post}}),
$$

[Блок 38 в первоисточнике](https://arxiv.org/html/2606.16933v2#S6.E17)

$$
T_{\text{rec}}=\min\left(\min\left\{\,t-t_{\text{shift}}\;\middle|\;\mathcal{W}_{\text{post}}(t)\geq\eta\cdot\mathrm{Mean}(\mathcal{W}_{\text{pre}}),\;t\geq t_{\min}\right\},\;|\mathcal{W}_{\text{post}}|\right),
$$

[Блок 39 в первоисточнике](https://arxiv.org/html/2606.16933v2#S6.E18)

$$
\Gamma_{\text{post}}=\frac{\mathrm{Mean}(\mathcal{W}_{\text{post}})}{\mathrm{Mean}(\mathcal{W}_{\text{pre}})}.
$$

[Блок 40 в первоисточнике](https://arxiv.org/html/2606.16933v2#S6.E19)

$$
A_{\text{adapt}}=\frac{\Gamma_{\text{post}}}{1+T_{\text{rec}}/|\mathcal{W}_{\text{post}}|},
$$

</details>

Нажмите на строку, чтобы увидеть страницу с подписями, шкалами и обозначениями. Ссылка над изображением открывает соответствующее место в PDF.

<details><summary>С. 3 · формулы</summary>

[С. 3 · формулы](../articles/035.pdf#page=3)

![С. 3 · формулы](source/035-003.jpg)

</details>

<details><summary>С. 4 · формулы</summary>

[С. 4 · формулы](../articles/035.pdf#page=4)

![С. 4 · формулы](source/035-004.jpg)

</details>

<details><summary>С. 5 · обозначения</summary>

[С. 5 · обозначения](../articles/035.pdf#page=5)

![С. 5 · обозначения](source/035-005.jpg)

</details>

<details><summary>С. 7 · формулы</summary>

[С. 7 · формулы](../articles/035.pdf#page=7)

![С. 7 · формулы](source/035-007.jpg)

</details>

<details><summary>С. 8 · формулы</summary>

[С. 8 · формулы](../articles/035.pdf#page=8)

![С. 8 · формулы](source/035-008.jpg)

</details>

<details><summary>С. 10 · рис. 2 · обозначения</summary>

[С. 10 · рис. 2 · обозначения](../articles/035.pdf#page=10)

![С. 10 · рис. 2 · обозначения](source/035-010.jpg)

</details>

<details><summary>С. 11 · рис. 3 · формулы</summary>

[С. 11 · рис. 3 · формулы](../articles/035.pdf#page=11)

![С. 11 · рис. 3 · формулы](source/035-011.jpg)

</details>

<details><summary>С. 12 · формулы</summary>

[С. 12 · формулы](../articles/035.pdf#page=12)

![С. 12 · формулы](source/035-012.jpg)

</details>

<details><summary>С. 13 · рис. 4 · обозначения</summary>

[С. 13 · рис. 4 · обозначения](../articles/035.pdf#page=13)

![С. 13 · рис. 4 · обозначения](source/035-013.jpg)

</details>

<details><summary>С. 14 · рис. 5 · обозначения</summary>

[С. 14 · рис. 5 · обозначения](../articles/035.pdf#page=14)

![С. 14 · рис. 5 · обозначения](source/035-014.jpg)

</details>

<details><summary>С. 15 · рис. 6 · обозначения</summary>

[С. 15 · рис. 6 · обозначения](../articles/035.pdf#page=15)

![С. 15 · рис. 6 · обозначения](source/035-015.jpg)

</details>

<details><summary>С. 16 · табл. 1 · обозначения</summary>

[С. 16 · табл. 1 · обозначения](../articles/035.pdf#page=16)

![С. 16 · табл. 1 · обозначения](source/035-016.jpg)

</details>

<details><summary>С. 17 · обозначения</summary>

[С. 17 · обозначения](../articles/035.pdf#page=17)

![С. 17 · обозначения](source/035-017.jpg)

</details>

<details><summary>С. 19 · рис. 7</summary>

[С. 19 · рис. 7](../articles/035.pdf#page=19)

![С. 19 · рис. 7](source/035-019.jpg)

</details>

<details><summary>С. 20 · рис. 8</summary>

[С. 20 · рис. 8](../articles/035.pdf#page=20)

![С. 20 · рис. 8](source/035-020.jpg)

</details>

<details><summary>С. 21 · рис. 9 · формулы</summary>

[С. 21 · рис. 9 · формулы](../articles/035.pdf#page=21)

![С. 21 · рис. 9 · формулы](source/035-021.jpg)

</details>

<details><summary>С. 22 · обозначения</summary>

[С. 22 · обозначения](../articles/035.pdf#page=22)

![С. 22 · обозначения](source/035-022.jpg)

</details>

<details><summary>С. 23 · обозначения</summary>

[С. 23 · обозначения](../articles/035.pdf#page=23)

![С. 23 · обозначения](source/035-023.jpg)

</details>

<details><summary>С. 24 · рис. 10</summary>

[С. 24 · рис. 10](../articles/035.pdf#page=24)

![С. 24 · рис. 10](source/035-024.jpg)

</details>

<details><summary>С. 25 · рис. 11</summary>

[С. 25 · рис. 11](../articles/035.pdf#page=25)

![С. 25 · рис. 11](source/035-025.jpg)

</details>

<details><summary>С. 26 · формулы</summary>

[С. 26 · формулы](../articles/035.pdf#page=26)

![С. 26 · формулы](source/035-026.jpg)

</details>

<details><summary>С. 27 · рис. 12 · формулы</summary>

[С. 27 · рис. 12 · формулы](../articles/035.pdf#page=27)

![С. 27 · рис. 12 · формулы](source/035-027.jpg)

</details>

<details><summary>С. 28 · табл. 2 · формулы</summary>

[С. 28 · табл. 2 · формулы](../articles/035.pdf#page=28)

![С. 28 · табл. 2 · формулы](source/035-028.jpg)

</details>

<details><summary>С. 29 · табл. 3</summary>

[С. 29 · табл. 3](../articles/035.pdf#page=29)

![С. 29 · табл. 3](source/035-029.jpg)

</details>
