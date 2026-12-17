# Recurrent Equilibrium Networks: Flexible Dynamic Models with Guaranteed Stability and Robustness

Max Revay, Ruigang Wang, Ian R. Manchester · 2021

Строка **151** · PDF статьи.

[Публикация](https://arxiv.org/pdf/2104.05942) · [Ссылка из исходной таблицы](https://arxiv.org/abs/2104.05942) · [Сохранённый PDF](../articles/151.pdf)

## Проблема

Что означает равновесие внутри одного шага, если сама рекуррентная сеть продолжает меняться во времени?

## Главная идея

REN соединяет рекуррентную динамику с неявным равновесным слоем; параметризация позволяет заранее ограничить устойчивость и усиление.

## Как устроен подход

В REN нелинейный блок определяется равновесным уравнением, связанным с обновлением рекуррентного состояния. Параметризация строится так, чтобы сохранять свойства сжатия при обучении. Можно также задать дополнительные ограничения на инкрементальное усиление.

Внешнее состояние $x_t$ хранит историю. Внутренний вектор $w_t$ должен согласовываться с собственным мгновенным выходом. Сначала решают эту алгебраическую задачу при фиксированном входе. Только после этого определяют состояние следующего момента и выход.

Внутри одного такта REN ищет согласованные между собой выходы нелинейных узлов. Долговременную память несёт отдельное состояние, которое переходит на следующий такт. При строго нижнетреугольной матрице $D_{11}$ первый узел не зависит от остальных, а каждый следующий зависит лишь от уже вычисленных. Тогда достаточно одного прохода по строкам. Для контура с циклами теорема 1 даёт достаточные матричные условия при покомпонентной нелинейности с наклонами секущих от нуля до единицы. [С. 4](../articles/151.pdf#page=4) · [С. 5](../articles/151.pdf#page=5)

```mermaid
flowchart TD
  n0["Вход и состояние"]
  n1["решение неявного равновесия"]
  n2["следующее состояние и выход"]
  n0 --> n1 --> n2
```

[С. 4 · рис. 1 · формулы](../articles/151.pdf#page=4)

![С. 4 · рис. 1 · формулы](source/151-004.jpg)

## Формулы и обозначения

$$
\|x_t^a-x_t^b\|\le K\alpha^t\|a-b\|
$$

$a,b$ — разные начальные состояния, внешний сигнал одинаков, $K$ — постоянный множитель, $0\le\alpha<1$ — скорость затухания. Формула ограничивает влияние начального состояния, а не абсолютную величину выходного сигнала.

[Математический раздел первоисточника, II Learning Stable and Robust Models](https://arxiv.org/html/2104.05942#S2.E4)

### Связь величин и смысл вычисления

$$
w_t=\sigma(D_{11}w_t+C_1x_t+D_{12}u_t+b_v),\quad 2\Lambda-\Lambda D_{11}-D_{11}^\top\Lambda\succ0
$$

$D_{11}$ задаёт мгновенную обратную связь, $C_1,D_{12}$ — вклады памяти и входа $u_t$, $b_v$ — смещение. При наклоне активации в $[0,1]$ положительная диагональная $\Lambda$ в этом достаточном условии обеспечивает корректность внутреннего решения.

## Результаты и вывод

Получено семейство выразительных динамических моделей с гарантиями устойчивости и робастности при выполнении условий построения сети.

Единственность $w_t$ и сжатие траекторий $x_t$ — разные требования. Для ограничения усиления при различных входах нужны дополнительные условия, проверяемые отдельно.

## Пояснения к понятиям

Это учебные примеры для чтения обзора. Числа в них иллюстрируют расчёт и не являются результатами эксперимента.

<details><summary>Время модели, время измерений и устойчивость</summary>

$$
\dot x=-(x-x_\infty)/\tau,\qquad x(t+\Delta t)=x_\infty+(x(t)-x_\infty)e^{-\Delta t/\tau}.
$$

Уравнение точно для постоянных $x_\infty$ и $\tau>0$. За одну постоянную времени остаётся около 36,8% исходного отклонения, за три — около 5%. Если сеть меняет $\tau$ по входу, тот же элемент может быстро реагировать в одном режиме и долго хранить память в другом.

**Почему важен способ расчёта.** Явный шаг Эйлера умножает отклонение на $1-\Delta t/\tau$. При $\Delta t=3\tau$ этот коэффициент равен −2. Непрерывная система затухает, численная схема расходится. Неявный шаг для этого примера даёт множитель $1/(1+\Delta t/\tau)=1/4$. Он устойчивее, но результат всё ещё отличается от точного $e^{-3}$.

**Что проверяет сжатие.** Сравнивают два решения при одном входе и разных начальных состояниях. Сходимость этих решений друг к другу не устанавливает, куда именно они придут, и не заменяет отдельной оценки реакции на разные входы.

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

**II Learning Stable and Robust Models**

[Блок 1 в первоисточнике](https://arxiv.org/html/2104.05942#S2.E1)

$$
x_{t+1}=f(x_{t},u_{t},\theta),\quad y_{t}=g(x_{t},u_{t},\theta)
$$

[Блок 2 в первоисточнике](https://arxiv.org/html/2104.05942#S2.E2)

$$
\min_{\theta\in\Theta}\;\mathcal{L}(\tilde{z},\theta).
$$

[Блок 3 в первоисточнике](https://arxiv.org/html/2104.05942#S2.E3)

$$
\mathcal{L}(\tilde{z},\theta)=\|y-\tilde{y}\|_{T}^{2}
$$

[Блок 4 в первоисточнике](https://arxiv.org/html/2104.05942#S2.E4)

$$
|x_{t}^{a}-x_{t}^{b}|\leq K\alpha^{t}|a-b|
$$

[Блок 5 в первоисточнике](https://arxiv.org/html/2104.05942#S2.E5)

$$
\sum_{t=0}^{T}\begin{bmatrix}y_{t}^{a}-y_{t}^{b}\\
u_{t}-v_{t}\end{bmatrix}^{\top}\begin{bmatrix}Q&S^{\top}\\
S&R\end{bmatrix}\begin{bmatrix}y_{t}^{a}-y_{t}^{b}\\
u_{t}-v_{t}\end{bmatrix}\geq-d(a,b),\;\forall T
$$

[Блок 6 в первоисточнике](https://arxiv.org/html/2104.05942#S2.Ex1)

$$
\|\mathfrak{R}_{a}(u)-\mathfrak{R}_{a}(v)\|_{T}\leq\gamma\|u-v\|_{T},\;.
$$

[Блок 7 в первоисточнике](https://arxiv.org/html/2104.05942#S2.Ex2)

$$
\langle\mathfrak{R}_{a}(u)-\mathfrak{R}_{a}(v),u–v\rangle_{T}\geq\nu\|u-v\|_{T}^{2}
$$

[Блок 8 в первоисточнике](https://arxiv.org/html/2104.05942#S2.Ex3)

$$
\langle\mathfrak{R}_{a}(u)-\mathfrak{R}_{a}(v),u–v\rangle_{T}\geq\rho\|\mathfrak{R}_{a}(u)-\mathfrak{R}_{a}(v)\|_{T}^{2}
$$

[Блок 9 в первоисточнике](https://arxiv.org/html/2104.05942#S2.Ex4)

$$
y=\mathfrak{W}_{a}(u)=\boldsymbol{W}_{1}^{-1}\mathfrak{R}_{a}(\boldsymbol{W}_{2}u)
$$

[Блок 10 в первоисточнике](https://arxiv.org/html/2104.05942#S2.Ex5)

$$
\|\boldsymbol{W}_{1}(\mathfrak{W}_{a}(u)-\mathfrak{W}_{a}(v))\|_{T}\leq\gamma\|\boldsymbol{W}_{2}(u-v)\|_{T}.
$$

**III Recurrent Equilibrium Networks**

[Блок 11 в первоисточнике](https://arxiv.org/html/2104.05942#S3.E8)

$$
w_{t}=\sigma(D_{11}w_{t}+C_{1}x_{t}+D_{12}u_{t}+b_{v}),
$$

**III-B Well-posedness of Equilibrium Networks and Acyclic RENs**

[Блок 12 в первоисточнике](https://arxiv.org/html/2104.05942#S3.E14)

$$
2\Lambda-\Lambda{D_{11}}-{D_{11}}^{\top}\Lambda\succ 0,
$$

**III-C Evaluating RENs and their gradients**

[Блок 13 в первоисточнике](https://arxiv.org/html/2104.05942#S3.E15)

$$
\frac{\partial w_{t}^{*}}{\partial(\cdot)}=(I-JD)^{-1}J\frac{\partial(Dw_{t}^{\star}+b_{w})}{\partial(\cdot)}
$$

**III-D Contracting and Robust RENs**

[Блок 14 в первоисточнике](https://arxiv.org/html/2104.05942#S3.E16)

$$
0\leq\frac{\sigma(y)-\sigma(x)}{y-x}\leq 1,\quad\forall x,y\in\mathbb{R},\;x\neq y.
$$

[Блок 15 в первоисточнике](https://arxiv.org/html/2104.05942#S3.E17)

$$
\begin{bmatrix}\bar{\alpha}^{2}P&-C_{1}^{\top}\Lambda\\
-\Lambda C_{1}&W\end{bmatrix}-\begin{bmatrix}A^{\top}\\
B_{1}^{\top}\end{bmatrix}P\begin{bmatrix}A^{\top}\\
B_{1}^{\top}\end{bmatrix}^{\top}\succ 0
$$

[Блок 16 в первоисточнике](https://arxiv.org/html/2104.05942#S3.E18)

$$
\begin{aligned}\begin{bmatrix}\bar{\alpha}^{2}P&-C_{1}^{\top}\Lambda&C_{2}^{\top}S^{\top}\\
-\Lambda C_{1}&W&D_{21}^{\top}S^{\top}-\Lambda D_{12}\\
SC_{2}&SD_{21}-D_{12}^{\top}\Lambda&R+SD_{22}+D_{22}^{\top}S^{\top}\end{bmatrix}\\
-\begin{bmatrix}A^{\top}\\
B_{1}^{\top}\\
B_{2}^{\top}\end{bmatrix}P\begin{bmatrix}A^{\top}\\
B_{1}^{\top}\\
B_{2}^{\top}\end{bmatrix}^{\top}+\begin{bmatrix}C_{2}^{\top}\\
D_{21}^{\top}\\
D_{22}^{\top}\end{bmatrix}Q\begin{bmatrix}C_{2}^{\top}\\
D_{21}^{\top}\\
D_{22}^{\top}\end{bmatrix}^{\top}\succ 0.\end{aligned}
$$

[Блок 17 в первоисточнике](https://arxiv.org/html/2104.05942#S3.E19)

$$
V(\Delta x_{t+1})\leq~\alpha^{2}V(\Delta x_{t})-\Gamma(\Delta v_{t},\Delta w_{t})
$$

**IV Convex Parameterizations of RENs**

[Блок 18 в первоисточнике](https://arxiv.org/html/2104.05942#S4.E20)

[Блок 19 в первоисточнике](https://arxiv.org/html/2104.05942#S4.E21)

$$
{H(\theta_{\mathrm{cvx}}):=}\begin{bmatrix}E+E^{\top}-\frac{1}{\bar{\alpha}^{2}}\mathcal{P}&-\mathcal{C}_{1}^{\top}&F^{\top}\\
-\mathcal{C}_{1}&\mathcal{W}&\mathcal{B}_{1}^{\top}\\
F&\mathcal{B}_{1}&\mathcal{P}\end{bmatrix}\succ 0,
$$

[Блок 20 в первоисточнике](https://arxiv.org/html/2104.05942#S4.Ex11)

$$
\Theta_{C}:=\{\theta_{\mathrm{cvx}}\mid\exists\,\mathcal{P}=\mathcal{P}^{\top}\succ 0\;\mathrm{s.t.}\;H(\theta_{\mathrm{cvx}})\succ 0\}.
$$

[Блок 21 в первоисточнике](https://arxiv.org/html/2104.05942#S4.E22)

$$
\begin{aligned}&\begin{bmatrix}E+E^{\top}-\frac{1}{\bar{\alpha}^{2}}\mathcal{P}&-\mathcal{C}_{1}^{\top}&C_{2}^{\top}S^{\top}\\
-\mathcal{C}_{1}&\mathcal{W}&D_{21}^{\top}S^{\top}-\mathcal{D}_{12}\\
SC_{2}&SD_{21}-\mathcal{D}_{12}^{\top}&R+SD_{22}+D_{22}^{\top}S^{\top}\end{bmatrix}\\
&-\begin{bmatrix}F^{\top}\\
\mathcal{B}_{1}^{\top}\\
\mathcal{B}_{2}^{\top}\end{bmatrix}\mathcal{P}^{-1}\begin{bmatrix}F^{\top}\\
\mathcal{B}_{1}^{\top}\\
\mathcal{B}_{2}^{\top}\end{bmatrix}^{\top}+\begin{bmatrix}C_{2}^{\top}\\
D_{21}^{\top}\\
D_{22}^{\top}\end{bmatrix}Q\begin{bmatrix}C_{2}^{\top}\\
D_{21}^{\top}\\
D_{22}^{\top}\end{bmatrix}^{\top}\succ 0\end{aligned}
$$

[Блок 22 в первоисточнике](https://arxiv.org/html/2104.05942#S4.Ex12)

****

[Блок 23 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E23)

$$
H=\begin{bmatrix}H_{11}&H_{12}&H_{13}\\
H_{21}&H_{22}&H_{23}\\
H_{31}&H_{32}&H_{33}\end{bmatrix}=X^{\top}X+\epsilon I\succ 0
$$

[Блок 24 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E24)

$$
F=H_{31},\quad\mathcal{B}_{1}=H_{32},\quad\mathcal{P}=H_{33},\quad\mathcal{C}_{1}=-H_{21}.
$$

[Блок 25 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E25)

$$
E=\frac{1}{2}(H_{11}+\tfrac{1}{\bar{\alpha}^{2}}\mathcal{P}+Y_{1}-Y_{1}^{\top}),
$$

[Блок 26 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E26)

$$
H_{22}=\mathcal{W}=2\Lambda-\mathcal{D}_{11}-\mathcal{D}_{11}^{\top}
$$

[Блок 27 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E27)

$$
H_{22}=\Phi-L-L^{\top}
$$

[Блок 28 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E28)

$$
\Lambda=\frac{1}{2}\Phi,\quad\mathcal{D}_{11}=L.
$$

[Блок 29 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E29)

$$
\mathcal{D}_{11}=\Lambda-\frac{1}{2}(H_{22}+Y_{2}-Y_{2}^{\top}),
$$

[Блок 32 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E31)

$$
\begin{aligned}H=&X^{\top}X+\epsilon I+\\
&\begin{bmatrix}\mathcal{C}_{2}^{\top}\\
\mathcal{D}_{21}^{\top}\\
\mathcal{B}_{2}\end{bmatrix}\mathcal{R}^{-1}\begin{bmatrix}\mathcal{C}_{2}^{\top}\\
\mathcal{D}_{21}^{\top}\\
\mathcal{B}_{2}\end{bmatrix}^{\top}-\begin{bmatrix}C_{2}^{\top}\\
D_{21}^{\top}\\
0\end{bmatrix}Q\begin{bmatrix}C_{2}^{\top}\\
D_{21}^{\top}\\
0\end{bmatrix}^{\top}\succ 0,\end{aligned}
$$

[Блок 39 в первоисточнике](https://arxiv.org/html/2104.05942#S6.Ex3)

$$
y_{t}=f(u_{t},u_{t-1},...u_{t-h}),
$$

**V-B Direct Parameterizations of Robust RENs**

[Блок 30 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E30.1)

$$
\displaystyle\mathcal{R}:=R+SD_{22}+D_{22}^{\top}S^{\top}+D_{22}^{\top}QD_{22}\succ 0,
$$

[Блок 31 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E30.2)

$$
\displaystyle H(\theta_{\mathrm{cvx}})\succ\begin{bmatrix}\mathcal{C}_{2}^{\top}\\
\mathcal{D}_{21}^{\top}\\
\mathcal{B}_{2}\end{bmatrix}\mathcal{R}^{-1}\begin{bmatrix}\mathcal{C}_{2}^{\top}\\
\mathcal{D}_{21}^{\top}\\
\mathcal{B}_{2}\end{bmatrix}^{\top}-\begin{bmatrix}C_{2}^{\top}\\
D_{21}^{\top}\\
0\end{bmatrix}Q\begin{bmatrix}C_{2}^{\top}\\
D_{21}^{\top}\\
0\end{bmatrix}^{\top},
$$

**V-B2 Models with D22≠0D_{22}\neq 0**

[Блок 33 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E32)

$$
R+SD_{22}+D_{22}^{\top}S^{\top}+D_{22}^{\top}\mathcal{Q}D_{22}\succ 0
$$

[Блок 34 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E33)

$$
D_{22}=-\mathcal{Q}^{-1}S^{\top}+L_{Q}^{-1}NL_{R},
$$

[Блок 35 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E34)

$$
\begin{aligned}M&=X_{3}^{\top}X_{3}+Y_{3}-Y_{3}^{\top}+Z_{3}^{\top}Z_{3}+\epsilon I,\\
N&=\begin{bmatrix}(I-M)(I+M)^{-1}\\
-2Z_{3}(I+M)^{-1}\end{bmatrix}.\end{aligned}
$$

[Блок 36 в первоисточнике](https://arxiv.org/html/2104.05942#S5.E35)

$$
N=\begin{bmatrix}(I+M)^{-1}(I-M)&-2(I+M)^{-1}Z_{3}^{\top}\end{bmatrix}
$$

**V-C Random Sampling of Nonlinear Systems and Echo State Networks**

[Блок 37 в первоисточнике](https://arxiv.org/html/2104.05942#S5.Ex1)

$$
g(x_{t},u_{t},\theta)=g_{0}(x_{t},u_{t})+\sum_{i}\theta_{i}g^{i}(x_{t},u_{t}).
$$

[Блок 38 в первоисточнике](https://arxiv.org/html/2104.05942#S5.Ex2)

$$
y_{t}=C_{2}\tilde{x}_{t}+D_{21}\tilde{w}_{t}+D_{22}\tilde{u}_{t}+b_{y}
$$

**VII Use Case: Stable and Robust Nonlinear System Identification**

[Блок 40 в первоисточнике](https://arxiv.org/html/2104.05942#S7.E39)

$$
\mathcal{L}_{se}(\tilde{z},\theta)=||\tilde{y}-\mathfrak{R}_{a}(\tilde{u})||^{2}_{T}
$$

[Блок 41 в первоисточнике](https://arxiv.org/html/2104.05942#S7.E40)

$$
\text{NRMSE}=\frac{||\tilde{y}-\mathfrak{R}_{a}(\tilde{u})||_{T}}{||\tilde{y}||_{T}}.
$$

[Блок 42 в первоисточнике](https://arxiv.org/html/2104.05942#S7.E41)

$$
\underline{\gamma}=\underset{u,v,a}{\max}\frac{||\mathfrak{R}_{a}(u)-\mathfrak{R}_{a}(v)||_{T}}{||u-v||_{T}}.
$$

**VIII Use Case: Learning Nonlinear Observers**

[Блок 43 в первоисточнике](https://arxiv.org/html/2104.05942#S8.E42)

$$
x_{t+1}=f_{m}(x_{t},u_{t},w_{t}),\quad y_{t}=g_{m}(x_{t},u_{t},w_{t})
$$

[Блок 44 в первоисточнике](https://arxiv.org/html/2104.05942#S8.E43)

$$
\hat{x}_{t+1}=f_{m}(\hat{x}_{t},u_{t},0)+l(\hat{x}_{t},u_{t},y_{t})
$$

[Блок 45 в первоисточнике](https://arxiv.org/html/2104.05942#S8.E44)

$$
\hat{x}_{t+1}=f_{o}(\hat{x}_{t},u_{t},y_{t})
$$

[Блок 46 в первоисточнике](https://arxiv.org/html/2104.05942#S8.E45)

$$
f_{m}(x,u,0)=f_{o}(x,u,g_{m}(x,u,0)),\;\forall(x,u)\in\mathbb{X}\times\mathbb{U}.
$$

[Блок 47 в первоисточнике](https://arxiv.org/html/2104.05942#S8.E46)

$$
|f_{o}(x,u,g_{m}(x,u,w))-f_{m}(x,u,w)|\leq\rho.
$$

[Блок 48 в первоисточнике](https://arxiv.org/html/2104.05942#S8.E47)

$$
\lim\sup_{t\rightarrow\infty}|\hat{x}_{t}-x_{t}|\leq\frac{\rho}{1-\alpha}\sqrt{\frac{\overline{\sigma}}{\underline{\sigma}}},
$$

[Блок 49 в первоисточнике](https://arxiv.org/html/2104.05942#S8.E48)

$$
\mathcal{L}_{o}(\tilde{z},\theta)=\sum_{i=1}^{N}\left|f^{i}_{m}-f_{o}(x^{i},u^{i},g^{i}_{m})\right|^{2}.
$$

**VIII-A Example: Reaction-Diffusion PDE**

[Блок 50 в первоисточнике](https://arxiv.org/html/2104.05942#S8.Ex4)

$$
R(\xi,z,t)=\frac{1}{2}\xi(1-\xi)(\xi-\tfrac{1}{2}).
$$

[Блок 51 в первоисточнике](https://arxiv.org/html/2104.05942#S8.Ex5)

$$
\frac{\partial\xi(z,t)}{\partial t}\approx\frac{\xi^{i}_{t+\Delta t}-\xi^{i}_{t}}{\Delta t},\quad\frac{\partial^{2}\xi(z,t)}{\partial z^{2}}\approx\frac{\xi^{i+1}_{t}+\xi^{i-1}_{t}-2\xi^{i}_{t}}{\Delta z^{2}}.
$$

[Блок 52 в первоисточнике](https://arxiv.org/html/2104.05942#S8.E52)

$$
\bar{\xi}_{t+\Delta t}=a_{rd}(\bar{\xi}_{t},b_{t}),\quad y_{t}=c_{rd}(\bar{\xi}_{t}).
$$

[Блок 53 в первоисточнике](https://arxiv.org/html/2104.05942#S8.Ex6)

$$
\mathcal{L}(\tilde{z},\theta)=\frac{1}{T}\sum_{t=0}^{T-1}|{a_{rd}}(\tilde{\xi}_{t},\tilde{b}_{t})-f_{o}(\tilde{\xi}_{t},\tilde{b}_{t},\tilde{y}_{t})|^{2},
$$

**IX Use Case: Data-Driven Feedback Control Design**

[Блок 54 в первоисточнике](https://arxiv.org/html/2104.05942#S9.E59)

$$
\begin{bmatrix}\zeta\\
\tilde{y}\end{bmatrix}=\begin{bmatrix}\mathcal{T}_{0}&\mathcal{T}_{1}\\
\mathcal{T}_{2}&0\end{bmatrix}\begin{bmatrix}w\\
\tilde{u}\end{bmatrix}
$$

[Блок 55 в первоисточнике](https://arxiv.org/html/2104.05942#S9.E60)

$$
\zeta=\mathcal{T}_{0}w+\mathcal{T}_{1}\mathcal{Q}(\mathcal{T}_{2}w)
$$

**IX-A Echo State Network and Convex Optimization**

[Блок 56 в первоисточнике](https://arxiv.org/html/2104.05942#S9.E61)

$$
\min_{\theta}J(\zeta)\quad\textrm{s.t.}\quad c(\zeta)\leq 0
$$

[Блок 57 в первоисточнике](https://arxiv.org/html/2104.05942#S9.Ex7)

$$
q_{t+1}=f_{q}(q_{t},\tilde{y}_{t}),\quad\tilde{u}_{t}=g_{q}(q_{t},\tilde{y}_{t},\theta)
$$

[Блок 58 в первоисточнике](https://arxiv.org/html/2104.05942#S9.Ex8)

$$
g_{q}(q_{t},\tilde{y}_{t},\theta)=\sum_{i}\theta_{i}g_{q}^{i}(q_{t},\tilde{y}_{t}).
$$

[Блок 59 в первоисточнике](https://arxiv.org/html/2104.05942#S9.Ex9)

$$
\mathcal{Q}(\tilde{y})=\sum_{i}\theta_{i}\mathcal{Q}^{i}(\tilde{y})
$$

[Блок 60 в первоисточнике](https://arxiv.org/html/2104.05942#S9.Ex10)

$$
q_{t+1}=f_{q}(q_{t},\tilde{y}_{t}^{j}),\quad\tilde{u}_{t}^{ij}=g^{i}_{q}(q_{t},\tilde{y}_{t}^{j}).
$$

[Блок 61 в первоисточнике](https://arxiv.org/html/2104.05942#S9.Ex11)

$$
\zeta^{j}=\mathcal{T}_{0}w^{j}+\sum_{i}\theta_{i}\mathcal{T}_{1}\tilde{u}^{ij}.
$$

[Блок 62 в первоисточнике](https://arxiv.org/html/2104.05942#S9.Ex12)

$$
\theta^{\star}=\arg\min_{\theta}\;J(\zeta)+R(\theta)\quad\textrm{s.t.}\quad c(\zeta^{j})\leq 0
$$

**IX-B Example**

[Блок 63 в первоисточнике](https://arxiv.org/html/2104.05942#S9.Ex13)

$$
\mathcal{T}_{0}=\mathcal{T}_{1}=-\mathcal{T}_{2}=\frac{0.3}{q^{2}-2\rho\cos(\phi)q+\rho^{2}}
$$

[Блок 64 в первоисточнике](https://arxiv.org/html/2104.05942#S9.Ex14)

$$
q_{t+1}=A_{q}q_{t}+B_{q}\tilde{y}_{t},\quad v_{t+1}=C_{q}q_{t}+D_{q}\tilde{y}_{t},
$$

**-A Proof of Theorem 1**

[Блок 65 в первоисточнике](https://arxiv.org/html/2104.05942#A0.E64)

$$
\Gamma(\Delta v,\Delta w)=\begin{bmatrix}\Delta v\\
\Delta w\end{bmatrix}^{\top}\begin{bmatrix}0&\Lambda\\
\Lambda&-2\Lambda\end{bmatrix}\begin{bmatrix}\Delta v\\
\Delta w\end{bmatrix}\geq 0,
$$

[Блок 66 в первоисточнике](https://arxiv.org/html/2104.05942#A0.E65)

$$
\begin{bmatrix}\alpha^{2}P&-C_{1}^{\top}\Lambda\\
-\Lambda C_{1}&W\end{bmatrix}-\begin{bmatrix}A^{\top}\\
B_{1}^{\top}\end{bmatrix}P\begin{bmatrix}A^{\top}\\
B_{1}^{\top}\end{bmatrix}^{\top}\succeq 0
$$

[Блок 67 в первоисточнике](https://arxiv.org/html/2104.05942#A0.E66)

$$
|\Delta x_{t+1}|^{2}_{P}\leq\alpha^{2}|\Delta x_{t}|_{P}^{2}-\Gamma(\Delta v_{t},\Delta w_{t})\leq\alpha^{2}|\Delta x_{t}|_{P}^{2}.
$$

**-C Proof of Theorem 3**

[Блок 68 в первоисточнике](https://arxiv.org/html/2104.05942#A0.Ex17)

$$
\begin{bmatrix}\bar{\alpha}^{2}E^{\top}\mathcal{P}^{-1}E&-\mathcal{C}_{1}^{\top}\\
-\mathcal{C}_{1}&\mathcal{W}\end{bmatrix}-\begin{bmatrix}F^{\top}\\
\mathcal{B}_{1}^{\top}\end{bmatrix}\mathcal{P}^{-1}\begin{bmatrix}F^{\top}\\
\mathcal{B}_{1}^{\top}\end{bmatrix}^{\top}\succ 0.
$$

**-D Proof of Proposition 1**

[Блок 69 в первоисточнике](https://arxiv.org/html/2104.05942#A0.Ex18)

$$
R-S\mathcal{Q}^{-1}S^{\top}\succ(L_{Q}D_{22}-L_{Q}^{-\top}S^{\top})^{\top}(L_{Q}D_{22}-L_{Q}^{-\top}S^{\top}),
$$

[Блок 70 в первоисточнике](https://arxiv.org/html/2104.05942#A0.Ex19)

$$
\begin{aligned}(I+&M)^{\top}(I+M)-(I+M)^{\top}N^{\top}N(I+M)\\
&=2(M^{\top}+M)-4Z_{3}^{\top}Z_{3}=4(X_{3}^{\top}X_{3}+\epsilon I)\succ 0.\end{aligned}
$$

[Блок 71 в первоисточнике](https://arxiv.org/html/2104.05942#A0.Ex20)

$$
\begin{aligned}R+SD_{22}+D_{22}^{\top}S^{\top}+D_{22}^{\top}\mathcal{Q}D_{22}=&L_{R}^{\top}(I-N^{\top}N)L_{R}\succ 0.\end{aligned}
$$

**-E Proof of Proposition 2**

[Блок 72 в первоисточнике](https://arxiv.org/html/2104.05942#A0.Ex21)

$$
\begin{aligned}\Delta x_{t+1}&=f_{o}(\hat{x}_{t},u_{t},y_{t})-f_{m}(x_{t},u_{t})\\
&=f_{o}(x_{t}+\Delta x_{t},u_{t},y_{t})-f_{o}(x_{t},u_{t},y_{t})+e_{t}\end{aligned}
$$

</details>

Нажмите на строку, чтобы увидеть страницу с подписями, шкалами и обозначениями. Ссылка над изображением открывает соответствующее место в PDF.

<details><summary>С. 3 · формулы</summary>

[С. 3 · формулы](../articles/151.pdf#page=3)

![С. 3 · формулы](source/151-003.jpg)

</details>

<details><summary>С. 5 · формулы</summary>

[С. 5 · формулы](../articles/151.pdf#page=5)

![С. 5 · формулы](source/151-005.jpg)

</details>

<details><summary>С. 6 · формулы</summary>

[С. 6 · формулы](../articles/151.pdf#page=6)

![С. 6 · формулы](source/151-006.jpg)

</details>

<details><summary>С. 7 · формулы</summary>

[С. 7 · формулы](../articles/151.pdf#page=7)

![С. 7 · формулы](source/151-007.jpg)

</details>

<details><summary>С. 8 · формулы</summary>

[С. 8 · формулы](../articles/151.pdf#page=8)

![С. 8 · формулы](source/151-008.jpg)

</details>

<details><summary>С. 9 · рис. 2 · формулы</summary>

[С. 9 · рис. 2 · формулы](../articles/151.pdf#page=9)

![С. 9 · рис. 2 · формулы](source/151-009.jpg)

</details>

<details><summary>С. 10 · рис. 3, 4, 5, 6 · табл. I · формулы</summary>

[С. 10 · рис. 3, 4, 5, 6 · табл. I · формулы](../articles/151.pdf#page=10)

![С. 10 · рис. 3, 4, 5, 6 · табл. I · формулы](source/151-010.jpg)

</details>

<details><summary>С. 11 · формулы</summary>

[С. 11 · формулы](../articles/151.pdf#page=11)

![С. 11 · формулы](source/151-011.jpg)

</details>

<details><summary>С. 12 · рис. 7, 8 · формулы</summary>

[С. 12 · рис. 7, 8 · формулы](../articles/151.pdf#page=12)

![С. 12 · рис. 7, 8 · формулы](source/151-012.jpg)

</details>

<details><summary>С. 13 · формулы</summary>

[С. 13 · формулы](../articles/151.pdf#page=13)

![С. 13 · формулы](source/151-013.jpg)

</details>

<details><summary>С. 14 · рис. 9 · формулы</summary>

[С. 14 · рис. 9 · формулы](../articles/151.pdf#page=14)

![С. 14 · рис. 9 · формулы](source/151-014.jpg)

</details>

<details><summary>С. 15 · обозначения</summary>

[С. 15 · обозначения](../articles/151.pdf#page=15)

![С. 15 · обозначения](source/151-015.jpg)

</details>
