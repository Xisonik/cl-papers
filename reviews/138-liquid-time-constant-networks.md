# Liquid Time-constant Networks

Ramin Hasani, Mathias Lechner, Alexander Amini, Daniela Rus, Radu Grosu · Proceedings of the AAAI Conference on Artificial Intelligence · 2021

Строка **138** · PDF статьи.

[Публикация](https://arxiv.org/pdf/2006.04439) · [Ссылка из исходной таблицы](https://doi.org/10.1609/aaai.v35i9.16936) · [Сохранённый PDF](../articles/138.pdf)

## Проблема

Как один нейрон может хранить медленные изменения и быстро отвечать на новый сильный сигнал?

## Главная идея

В LTC постоянная времени нейрона зависит от входа и скрытого состояния. Сеть может ускорять и замедлять собственную реакцию.

## Как устроен подход

В LTC скрытое состояние меняется в непрерывном времени. Нелинейная проводимость зависит от входа и текущего состояния и изменяет скорость релаксации. Одно и то же звено поэтому может быстро реагировать при одном входе и медленно накапливать сигнал при другом.

При фиксированной проводимости уравнение становится обычной релаксацией к равновесию. Изменение проводимости меняет одновременно скорость забывания и уровень, к которому движется состояние. При численном шаге затухающую часть берут по будущему состоянию, а проводимость вычисляют по текущему.

```mermaid
flowchart TD
  n0["Сигнал"]
  n1["нелинейная проводимость"]
  n2["интегрирование ОДУ"]
  n3["состояние"]
  n0 --> n1 --> n2 --> n3
```

[С. 3 · рис. 1 · табл. 1 · формулы](../articles/138.pdf#page=3)

![С. 3 · рис. 1 · табл. 1 · формулы](source/138-003.jpg)

## Формулы и обозначения

$$
\dot x=-(1/\tau+f)x+fA
$$

$x$ — состояние единицы, $\tau$ — базовая постоянная времени, $f=f(x,u,t)$ — управляемая входом $u$ проводимость, $A$ — уровень, к которому тянет эта связь. Эффективная постоянная времени равна $1/(1/\tau+f)$.

[Математический раздел первоисточника, 1 Introduction](https://arxiv.org/html/2006.04439#S1.E1)

### Связь величин и смысл вычисления

$$
\tau_{\rm eff}=\frac{\tau}{1+\tau f},\quad x_{\rm eq}=\frac{\tau fA}{1+\tau f},\qquad x_{t+\Delta t}=\frac{x_t+\Delta t\,f_tA}{1+\Delta t(1/\tau+f_t)}
$$

$f_t$ — нелинейный отклик на состояние и вход, $A$ — уровень воздействия. При $f=0$ состояние затухает к нулю. При $\tau f=1$ время сокращается вдвое, равновесие равно $A/2$. Последнее равенство — шаг комбинированного решателя.

Если суммарная проводимость $g$ лежит между нулём и $W_i$, скорость затухания равна $1/\tau_i+g$. Отсюда следует граница $\tau_i/(1+\tau_i W_i)\leq\tau_{\mathrm{eff}}\leq\tau_i$. При фиксированном входе в уравнении $\dot x=-(1/\tau_i+g)x+gA$ равновесие равно $gA/(1/\tau_i+g)$. Открытие канала одновременно сокращает время реакции и сдвигает равновесие. При изменении входа эти величины пересчитываются на каждом подшаге решателя. [С. 2](../articles/138.pdf#page=2) · [С. 3](../articles/138.pdf#page=3)

## Результаты и вывод

В первом протоколе распознавания активности человека (табл. 4, n=5) LTC достигла 85,48 ± 0,40% точности, LSTM — 83,59 ± 0,40%, CT-GRU — 85,27 ± 0,39%. Различие с CT-GRU мало по сравнению с указанным разбросом. Этот эксперимент оценивает временное представление, а не успех управления роботом.

При неотрицательной проводимости знаменатель положителен. Это свойство шага не означает точного решения при быстро меняющемся входе. Рис. 1–3 связывают динамические степени свободы с длиной траектории в пространстве представлений.

[Результат и условия сравнения, с. 6](../articles/138.pdf#page=6)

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

## Материалы первоисточника

<details><summary>Математические записи по разделам статьи</summary>

В приложении сохранён порядок блоков веб-версии, включая вспомогательные выражения. Ссылки ведут к исходным определениям. Если запись не удалось перенести, оставлена ссылка. Номера блоков могут отличаться от нумерации уравнений PDF.

**1 Introduction**

[Блок 1 в первоисточнике](https://arxiv.org/html/2006.04439#S1.E1)

$$
\begin{aligned}\frac{d\textbf{x}(t)}{dt}=&-\Big[\frac{1}{\tau}+f(\textbf{x}(t),\textbf{I}(t),t,\theta)\Big]\textbf{x}(t)+\\
&f(\textbf{x}(t),\textbf{I}(t),t,\theta)A.\end{aligned}
$$

**2 LTCs forward-pass by a fused ODE solvers**

[Блок 2 в первоисточнике](https://arxiv.org/html/2006.04439#S2.E2)

$$
x(t_{i+1})=x(t_{i})+\Delta tf(x(t_{i}),x(t_{i+1})).
$$

[Блок 3 в первоисточнике](https://arxiv.org/html/2006.04439#S2.E3)

$$
\textbf{x}(t+\Delta t)=\frac{\textbf{x}(t)~+~\Delta tf(\textbf{x}(t),\textbf{I}(t),t,\theta)A}{1+\Delta t\big(1/\tau+f(\textbf{x}(t),\textbf{I}(t),t,\theta)\big)}.
$$

**4 Bounds on τ\tau and neural state of LTCs**

[Блок 4 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E4)

$$
\tau_{i}/(1+\tau_{i}W_{i})\leq\tau_{sys_{i}}\leq\tau_{i},
$$

[Блок 5 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E5)

$$
{min}(0,A_{i}^{min})\leq x_{i}(t)\leq{max}(0,A_{i}^{max}),
$$

**5 On the expressive power of LTCs**

[Блок 6 в первоисточнике](https://arxiv.org/html/2006.04439#S5.E6)

$$
{max}_{t\,{\in}\,I}|\textbf{x}(t)\,{-}\,\textbf{u}(t)|\,{<}\,\epsilon
$$

**5.1 Measuring expressivity by trajectory length**

[Блок 7 в первоисточнике](https://arxiv.org/html/2006.04439#S5.E9)

$$
\begin{aligned}\mathbb{E}\Bigg[l(z^{(d)}(t))\Bigg]\geq O\Bigg(&\Big(\frac{\sigma_{w}\sqrt{k}}{\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}+k\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}}}}\Big)^{d\times L}\times\\
&\Big(\sigma_{w}+\frac{\left\lVert z^{(d)}\right\rVert}{\min(\delta t,L)}\Big)\Bigg)l(I(t)).\end{aligned}
$$

**S1 Proof of Theorem 1**

[Блок 8 в первоисточнике](https://arxiv.org/html/2006.04439#S1.E1a)

$$
0<f(x_{j}(t),\gamma_{ij},\mu_{ij})<1
$$

[Блок 9 в первоисточнике](https://arxiv.org/html/2006.04439#S1.E2)

$$
\frac{dx_{i}}{dt}=-\Big[\frac{1}{\tau_{i}}+W_{i}\Big]x_{i}(t)+W_{i}A_{i}.
$$

[Блок 10 в первоисточнике](https://arxiv.org/html/2006.04439#S1.E4)

$$
x_{i}(t)=k_{1}e^{-at}+\frac{b}{a}.
$$

[Блок 11 в первоисточнике](https://arxiv.org/html/2006.04439#S1.E5)

$$
\tau_{sys_{i}}^{min}=\frac{1}{a}=\frac{1}{1~+~\tau_{i}W_{i}}.
$$

[Блок 12 в первоисточнике](https://arxiv.org/html/2006.04439#S1.E6)

$$
\frac{dx_{i}}{dt}=-\frac{1}{\tau_{i}}x_{i}(t).
$$

[Блок 13 в первоисточнике](https://arxiv.org/html/2006.04439#S1.E7)

$$
\tau_{sys_{i}}^{max}=\tau_{i}
$$

**S2 Proof of Theorem 2**

[Блок 14 в первоисточнике](https://arxiv.org/html/2006.04439#S2.E8)

$$
\frac{dx_{i}}{dt}=-\Big[\frac{1}{\tau}+f(\textbf{x}_{j}(t),t,\theta)\Big]M+f(\textbf{x}_{j}(t),t,\theta)A_{i}.
$$

[Блок 15 в первоисточнике](https://arxiv.org/html/2006.04439#S2.E9)

[Блок 16 в первоисточнике](https://arxiv.org/html/2006.04439#S2.E10)

$$
\frac{dx_{i}}{dt}\leq 0,~~~\frac{dx_{i}}{dt}\approx\frac{x_{i}(t+\Delta t)-x_{i}(t)}{\Delta t}\leq 0,
$$

[Блок 17 в первоисточнике](https://arxiv.org/html/2006.04439#S2.E11)

$$
\frac{x(t+\Delta t)-M}{\Delta t}\leq 0~\rightarrow~x(t+\Delta t)\leq M
$$

[Блок 18 в первоисточнике](https://arxiv.org/html/2006.04439#S2.E12)

$$
x_{i}(t)\leq{max}(0,A_{i}^{max}).
$$

[Блок 19 в первоисточнике](https://arxiv.org/html/2006.04439#S2.E13)

$$
\frac{x(t+\Delta t)-m}{\Delta t}\leq 0~\rightarrow~x(t+\Delta t)\leq m,
$$

[Блок 20 в первоисточнике](https://arxiv.org/html/2006.04439#S2.E14)

$$
x_{i}(t)\geq{min}(0,A_{i}^{min}).
$$

**S3 Proof of Theorem 3**

[Блок 21 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E15)

$$
\underset{x\in K}{max}|g(x_{1},...,x_{n})-\sum^{N}_{i=1}c_{i}f(\sum^{n}_{j=1}w_{ij}x_{j}-\theta_{i})|<\epsilon
$$

[Блок 22 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E16)

$$
\frac{du_{i}(t)}{dt}=-\frac{u_{i}(t)}{\tau_{i}}+\sum^{m}_{j=1}w_{ij}f(u_{j}(t))+I_{i}(t),
$$

[Блок 23 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E17)

$$
|F(x)-F(y)|\leq L|x-y|,~~~\forall x,y\in S.
$$

[Блок 24 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E18)

$$
\dot{x}=F(x),
$$

[Блок 25 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E19)

$$
\dot{x}=-\frac{x}{\tau}+F(x),
$$

[Блок 26 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E20)

$$
\dot{x}=-(1/\tau+F(x))x+AF(x),
$$

[Блок 27 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E21)

$$
0\leq F_{i}(x)\leq M(\forall i=1,...,n)
$$

[Блок 28 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E22)

$$
\dot{x}=-(1/\tau+M)x+AM,
$$

[Блок 29 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E23)

$$
min\{|x_{i}(0)|,\frac{\tau(AM)}{1+\tau M}\}\leq x_{i}(t)\leq max\{|x_{i}(0)|,\frac{\tau(AM)}{1+\tau M}\},
$$

[Блок 30 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E24)

$$
\sqrt{n}C_{1}\leq x(t)\leq\sqrt{n}C_{2}.
$$

[Блок 31 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E25)

$$
|F(\textbf{x})-\tilde{F}(\textbf{x})|<\epsilon,
$$

[Блок 32 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E26)

$$
\dot{\textbf{x}}=F(\textbf{x}),
$$

[Блок 33 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E27)

$$
\dot{\textbf{y}}=\tilde{F}(\textbf{x}),
$$

[Блок 34 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E28)

$$
|\textbf{x}(t)-\textbf{y}(t)|\leq\frac{\epsilon}{L}(e^{L|t-t_{0}|}-1).
$$

**S3.1 Proof of the Theorem:**

[Блок 35 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E29)

$$
D_{\eta}=\{\textbf{x}\in\mathbb{R}^{n};\exists z\in\tilde{D},|\textbf{x}-\textbf{z}|\leq\eta\}.
$$

[Блок 36 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E30)

$$
\epsilon_{l}<\frac{\eta L_{F}}{2(e^{L_{F}T-1)}}.
$$

[Блок 37 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E31)

$$
max|F(\textbf{x})-Af(\gamma\textbf{x}+\mu)|<\frac{\epsilon_{l}}{2}.
$$

[Блок 38 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E32)

$$
\tilde{F}(\textbf{x})=-(1/\tau+W_{l}f(\gamma\textbf{x}+\mu))\textbf{x}+W_{l}f(\gamma\textbf{x}+\mu)A,
$$

[Блок 39 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E33)

$$
\tau_{sys}=\frac{1}{\tau/1+\tau W_{l}f(\gamma x+\mu)}.
$$

[Блок 40 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E36)

$$
\underset{x\in D_{\eta}}{max}|F(\textbf{x})-\tilde{F}(\textbf{x})|<\epsilon_{l}
$$

[Блок 41 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E37)

$$
\dot{\textbf{x}}=F(\textbf{x}),
$$

[Блок 42 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E38)

$$
\dot{\tilde{\textbf{x}}}=\tilde{F}(\textbf{x}).
$$

[Блок 43 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E41)

$$
\underset{t\in I}{max}|\textbf{x}(t)-\tilde{\textbf{x}}(t)|<\frac{\eta}{2}.
$$

[Блок 44 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E42)

$$
\dot{\tilde{\textbf{x}}}=-\frac{1}{\tau_{sys}}\tilde{\textbf{x}}+W_{l}f(\gamma\tilde{\textbf{x}}+\mu)A.
$$

[Блок 45 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E43)

$$
\dot{\tilde{\textbf{y}}}=\gamma\dot{\tilde{\textbf{x}}}=-\frac{1}{\tau_{sys}}\tilde{\textbf{y}}+Ef(\tilde{\textbf{y}})+\frac{\mu}{\tau_{sys}},
$$

[Блок 46 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E44)

$$
\tilde{\textbf{z}}=(\tilde{x}_{1},...,\tilde{x}_{n},\tilde{y}_{1},...,\tilde{y}_{n}),
$$

[Блок 47 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E45)

$$
\tilde{G}(\tilde{\textbf{z}})=-\frac{1}{\tau_{sys}}\tilde{\textbf{z}}+Wf(\tilde{\textbf{z}})+\frac{\mu_{1}}{\tau_{sys}},
$$

[Блок 48 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E50)

$$
\dot{\tilde{\textbf{z}}}=\tilde{G}(\tilde{\textbf{z}}),~~~~\tilde{y}(0)=\gamma\tilde{x}(0)+\mu,
$$

[Блок 49 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E51)

$$
G(\textbf{z})=-\frac{1}{\tau_{sys}}\textbf{z}+Wf(\textbf{z}),
$$

[Блок 50 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E52)

$$
\dot{\textbf{z}}=-\frac{1}{\tau_{sys}}\textbf{z}+Wf(\textbf{z}),
$$

[Блок 51 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E53)

$$
|\tilde{G}(\textbf{z})-G(\textbf{z})|=|\frac{\mu}{\tau_{sys}}|<\frac{\eta L_{\tilde{G}}}{2(e^{L_{\tilde{G}}T}-1)}.
$$

[Блок 52 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E54)

$$
\dot{\tilde{\textbf{z}}}=\tilde{G}(\textbf{z}),~~~\begin{cases}\tilde{x}(0)=x_{0}\in D\\
\tilde{y}(0)=\gamma x_{0}+\mu\end{cases}
$$

[Блок 53 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E55)

$$
\dot{\textbf{z}}=G(\textbf{z}),~~~\begin{cases}u(0)=x_{0}\in D\\
\tilde{h}(0)=\gamma x_{0}+\mu\end{cases}
$$

[Блок 54 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E56)

$$
\underset{t\in I}{max}|\tilde{\textbf{z}}(t)-\textbf{z}(t)|<\frac{\eta}{2},
$$

[Блок 55 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E57)

$$
\underset{t\in I}{max}|\tilde{\textbf{x}}(t)-\textbf{u}(t)|<\frac{\eta}{2},
$$

[Блок 56 в первоисточнике](https://arxiv.org/html/2006.04439#S3.E58)

$$
\underset{t\in I}{max}|\textbf{x}(t)-\textbf{u}(t)|<\frac{\eta}{2}+\frac{\eta}{2}=\eta<\epsilon.
$$

**S4.1 Notations**

[Блок 57 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E59)

$$
\mathbb{E}[\left\lVert X\right\rVert]=\sigma\sqrt{2}\frac{\Gamma((k+1)/2)}{\Gamma(k/2)}.
$$

[Блок 58 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E60)

[Блок 59 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E61)

[Блок 60 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E62)

$$
\mathbb{E}[\left\lVert X-\mu\right\rVert]\geq\mathbb{E}[\left\lVert X\right\rVert].
$$

**S4.2 Beginning of the proof of Theorem 4**

[Блок 61 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E63)

$$
\frac{dx}{dt}^{(d+1)}=f(h^{(d)}),~~~~~~~h^{(d)}=W^{(d)}x^{(d)}+b^{(d)}.
$$

[Блок 62 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E64)

$$
\frac{dz}{dt}^{(d+1)}=f(h^{(d)}),~~~~~~~h^{(d)}=W^{(d)}z^{(d)}+b^{(d)}
$$

[Блок 63 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E65)

$$
\mathcal{A}_{W^{(d)}_{\parallel}}=\{i:i\in[k],|h_{i}^{(d+1)}|<1\}
$$

[Блок 64 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E66)

$$
\mathbb{E}_{W^{(d)}}\Bigg[\left\lVert\frac{dz}{dt}^{(d+1)}\right\rVert\Bigg]=\mathbb{E}_{W^{(d)}_{\parallel}}\mathbb{E}_{W^{(d)}_{\bot}}\Big[\left\lVert f(W^{(d)}z^{(d)})\right\rVert\Big].
$$

[Блок 65 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E67)

$$
\mathbb{E}_{W^{(d)}}\Bigg[\left\lVert\frac{dz}{dt}^{(d+1)}\right\rVert\Bigg]=\mathbb{E}_{W^{(d)}_{\parallel}}\mathbb{E}_{W^{(d)}_{\bot}}\Bigg[\Bigg(\sum_{i\in\mathcal{A}_{W^{(d)}_{\parallel}}}\big((W^{(d)}_{\bot})_{i}\ z^{(d)}+(W^{(d)}_{\parallel})_{i}\ z^{(d)}\big)^{2}\Bigg)^{1/2}\Bigg].
$$

[Блок 66 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E68)

$$
\frac{dz}{dt}^{(d+1)}_{\bot}=W^{(d)}z^{(d)}1_{\mathcal{A}}-\langle W^{(d)}z^{(d)}1_{\mathcal{A}},\hat{z}^{(d+1)}\rangle\hat{z}^{(d+1)},~~~~~\hat{.}=unit~vector
$$

[Блок 67 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E69)

[Блок 68 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E70)

[Блок 69 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E71)

$$
\left\lVert\frac{dz}{dt}^{(d+1)}_{\bot}\right\rVert\geq\left\lVert\frac{dz}{dt}^{(d+1)}_{\bot}.1_{\mathcal{A}}\right\rVert
$$

[Блок 70 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E72)

$$
\frac{dz}{dt}^{(d)}=\frac{dz}{dt}^{(d)}_{\bot}+\frac{dz}{dt}^{(d)}_{\parallel}
$$

[Блок 71 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E73)

[Блок 72 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E82)

$$
p=\mathbb{P}(|h^{(d+1)}_{i}|<1)\geq\mathbb{P}(|A|<1)\geq\frac{1}{\sqrt{2\pi}\sigma_{w}},~~~~\forall~\sigma_{w}\geq 1,
$$

[Блок 73 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E85)

$$
\mathbb{E}\Big[\left\lVert z^{(d)}_{\bot}\right\rVert\Big]=\mathbb{E}\Bigg[\left\lVert\int_{t}\frac{dz}{dt}^{(d)}_{\bot}dt\right\rVert\Bigg]
$$

[Блок 74 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E86)

$$
\int_{t}\left\lVert f(t)\right\rVert dt\geq\left\lVert\int_{t}f(t)dt\right\rVert.
$$

[Блок 75 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E87)

$$
\Lambda x=\int_{t}\Lambda f(t)dt\leq\int_{t}\left\lVert\Lambda\right\rVert_{S^{*}}\left\lVert f(t)\right\rVert_{S}dt=\int_{t}\left\lVert f(t)\right\rVert dt.
$$

[Блок 76 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E88)

$$
\mathbb{E}\Bigg[\left\lVert\int_{t}\frac{dz}{dt}^{(d)}_{\bot}dt\right\rVert\Bigg]\geq\mathbb{E}\Bigg[\int_{t}\left\lVert\frac{dz}{dt}^{(d)}_{\bot}\right\rVert dt\Bigg]=l(z^{(d)}_{\bot}(t)).
$$

[Блок 77 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E92)

$$
p=\mathbb{P}(|h^{(d+1)}_{i}|<1)\geq\frac{1}{\sqrt{2\pi}\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}}}
$$

[Блок 78 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E94)

$$
\frac{dx}{dt}^{(d+1)}=-w^{(d+1)}_{\tau}x^{(d+1)}+f(h^{(d)}),~~~~~~~h^{(d)}=W^{(d)}x^{(d)}+b^{(d)}.
$$

[Блок 79 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E95)

$$
\frac{dz}{dt}^{(d+1)}=-W^{(d+1)}_{\tau}z^{(d+1)}+f(h^{(d)}),~~~~~~~h^{(d)}=W^{(d)}z^{(d)}+b^{(d)}
$$

[Блок 80 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E96)

$$
z^{(d+1)}(t+\delta t)=(1-\delta tW^{(d+1)}_{\tau})z^{(d+1)}+\delta tf(h^{(d)}),~~~~~~~h^{(d)}=W^{(d)}z^{(d)}+b^{(d)}.
$$

[Блок 81 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E97)

$$
z^{(d+1)}(t+\delta t)=z^{(d+1)}+\delta tf(h^{(d)}),~~~~~~~h^{(d)}=W^{(d)}z^{(d)}+b^{(d)}.
$$

[Блок 82 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E98)

$$
\mathcal{N}(|W_{\tau}|;\sigma_{b}\sqrt{\frac{2}{\pi}},~(1-\frac{2}{\pi})\sigma^{2}_{b}).
$$

[Блок 83 в первоисточнике](https://arxiv.org/html/2006.04439#S4.E99)

$$
\mathbb{E}\Bigg[l(z^{(d)}(t))\Bigg]\geq O\Bigg(\frac{(\sigma_{w}-\sigma_{b})\sqrt{k}}{\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}+k\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}}}}\Bigg)^{d\times L}l(I(t)),
$$

**Proof of Theorem 5**

[Блок 84 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E100)

$$
\frac{dx}{dt}^{(d+1)}=-(w^{(d+1)}_{\tau}+f(h^{(d)}))x^{(d+1)}+A^{(d)}f(h^{(d)}),~~~~~~~h^{(d)}=W^{(d)}x^{(d)}+b^{(d)}.
$$

[Блок 85 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E101)

$$
\frac{dz}{dt}^{(d+1)}=-(w^{(d+1)}_{\tau}+f(h^{(d)}))z^{(d+1)}+A^{(d)}f(h^{(d)}),~~~~~~~h^{(d)}=W^{(d)}z^{(d)}+b^{(d)}.
$$

[Блок 86 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E102)

$$
\mathbb{E}_{W^{(d)}}\Bigg[\left\lVert\frac{dz}{dt}^{(d+1)}\right\rVert\Bigg]=\mathbb{E}_{W^{(d)}_{\parallel}}\mathbb{E}_{W^{(d)}_{\bot}}\Big[\left\lVert-(w^{(d+1)}_{\tau}+f(h^{(d)}))z^{(d+1)}+A^{(d)}f(h^{(d)})\right\rVert\Big].
$$

[Блок 87 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E107)

$$
\mathbb{E}_{W^{(d)}_{\parallel}}\mathbb{E}_{W^{(d)}_{\bot}}\Big[\left\lVert(w^{(d+1)}_{\tau}+f(h^{(d)}))\right\rVert\left\lVert z^{(d+1)}\right\rVert\Big].
$$

[Блок 88 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E108)

$$
\mathbb{E}_{W^{(d)}_{\parallel}}\mathbb{E}_{W^{(d)}_{\bot}}\Big[\left\lVert(w^{(d+1)}_{\tau}+f(h^{(d)}))\right\rVert\Big]\mathbb{E}\Big[\left\lVert z^{(d+1)}\right\rVert\Big].
$$

[Блок 89 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E109)

$$
\mathcal{A}_{W^{(d)}_{\parallel}}=\{i:i\in[k],|h_{i}^{(d+1)}|<1\}
$$

[Блок 90 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E110)

$$
\mathbb{E}_{W^{(d)}_{\parallel}}\mathbb{E}_{W^{(d)}_{\bot}}\Bigg[\Bigg(\sum_{i\in\mathcal{A}_{W^{(d)}_{\parallel}}}\big((W^{(d)}_{\bot}+\frac{w^{(d+1)}_{\tau}}{|\mathcal{A}|})_{i}\ z^{(d)}+(W^{(d)}_{\parallel}+\frac{w^{(d+1)}_{\tau}}{|\mathcal{A}|})_{i}\ z^{(d)}\big)^{2}\Bigg)^{1/2}\Bigg]\mathbb{E}\Big[\left\lVert z^{(d+1)}\right\rVert\Big].
$$

[Блок 91 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E111)

[Блок 92 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E112)

[Блок 93 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E114)

$$
\begin{gathered}\mathbb{E}_{W^{(d)}_{\bot}}\Big[\left\lVert(w^{(d+1)}_{\tau}+f(h^{(d)}))\right\rVert\Big]\mathbb{E}\Big[\left\lVert z^{(d+1)}\right\rVert\Big]\geq\\
\frac{1}{\sqrt{2}}\Bigg(-\sigma_{w}\sqrt{k}p(1-p)^{k-1}+\sigma_{w}\frac{\sqrt{k}p}{{\sqrt{(k-1)p+1}}}\Bigg)\mathbb{E}\Big[\left\lVert z^{(d)}_{\bot}\right\rVert\Big]~\mathbb{E}\Big[\left\lVert z^{(d+1)}\right\rVert\Big].\end{gathered}
$$

[Блок 94 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E115)

$$
p=\mathbb{P}(|h^{(d+1)}_{i}|<1)\geq\frac{1}{\sqrt{2\pi}\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}}}
$$

[Блок 95 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E116)

$$
\begin{gathered}\mathbb{E}_{W^{(d)}_{\bot}}\Big[\left\lVert(w^{(d+1)}_{\tau}+f(h^{(d)}))\right\rVert\Big]\mathbb{E}\Big[\left\lVert z^{(d+1)}\right\rVert\Big]\geq\\
O\Bigg(\frac{\sigma_{w}\sqrt{k}}{\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}+k\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}}}}\Bigg)\mathbb{E}\Big[\left\lVert z^{(d)}_{\bot}\right\rVert\Big]~\mathbb{E}\Big[\left\lVert z^{(d+1)}\right\rVert\Big]\end{gathered}
$$

[Блок 96 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E120)

$$
\begin{gathered}\mathbb{E}_{W^{(d)}}\Bigg[\left\lVert\frac{dz}{dt}^{(d+1)}_{\bot}\right\rVert\Bigg]\geq O\Bigg(\frac{\sigma_{w}\sqrt{k}}{\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}+k\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}}}}\Bigg)\mathbb{E}\Big[\left\lVert z^{(d)}_{\bot}\right\rVert\Big]~\mathbb{E}\Big[\left\lVert z^{(d+1)}\right\rVert\Big]+\\
O\Bigg(\frac{\sigma_{w}^{2}\sqrt{k}}{\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}+k\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}}}}\Bigg)\mathbb{E}\Big[\left\lVert z^{(d)}_{\bot}\right\rVert\Big].\end{gathered}
$$

[Блок 97 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E121)

$$
\begin{gathered}\mathbb{E}_{W^{(d)}}\Bigg[\left\lVert\frac{dz}{dt}^{(d+1)}_{\bot}\right\rVert\Bigg]\geq O\Bigg(\frac{\sigma_{w}\sqrt{k}}{\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}+k\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}}}}\Bigg)\mathbb{E}\Big[\left\lVert z^{(d)}_{\bot}\right\rVert\Big]~\Big(\sigma_{w}+\frac{\left\lVert z^{(d+1)}\right\rVert}{\min(\delta t,L)}\Big).\end{gathered}
$$

[Блок 98 в первоисточнике](https://arxiv.org/html/2006.04439#Sx2.E122)

$$
\begin{gathered}\mathbb{E}\Bigg[l(z^{(d)}(t))\Bigg]\geq O\Bigg(\Big(\frac{\sigma_{w}\sqrt{k}}{\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}+k\sqrt{\sigma^{2}_{w}+\sigma^{2}_{b}}}}\Big)^{d\times L}\Big(\sigma_{w}+\frac{\left\lVert z^{(d)}\right\rVert}{\min(\delta t,L)}\Big)\Bigg)l(I(t)).\end{gathered}
$$

</details>

Нажмите на строку, чтобы увидеть страницу с подписями, шкалами и обозначениями. Ссылка над изображением открывает соответствующее место в PDF.

<details><summary>С. 1 · формулы</summary>

[С. 1 · формулы](../articles/138.pdf#page=1)

![С. 1 · формулы](source/138-001.jpg)

</details>

<details><summary>С. 2 · формулы</summary>

[С. 2 · формулы](../articles/138.pdf#page=2)

![С. 2 · формулы](source/138-002.jpg)

</details>

<details><summary>С. 4 · табл. 2 · формулы</summary>

[С. 4 · табл. 2 · формулы](../articles/138.pdf#page=4)

![С. 4 · табл. 2 · формулы](source/138-004.jpg)

</details>

<details><summary>С. 5 · рис. 2 · формулы</summary>

[С. 5 · рис. 2 · формулы](../articles/138.pdf#page=5)

![С. 5 · рис. 2 · формулы](source/138-005.jpg)

</details>

<details><summary>С. 6 · рис. 3 · табл. 3, 4 · обозначения</summary>

[С. 6 · рис. 3 · табл. 3, 4 · обозначения](../articles/138.pdf#page=6)

![С. 6 · рис. 3 · табл. 3, 4 · обозначения](source/138-006.jpg)

</details>

<details><summary>С. 7 · рис. 4 · табл. 5, 6 · обозначения</summary>

[С. 7 · рис. 4 · табл. 5, 6 · обозначения](../articles/138.pdf#page=7)

![С. 7 · рис. 4 · табл. 5, 6 · обозначения](source/138-007.jpg)

</details>

<details><summary>С. 10 · формулы</summary>

[С. 10 · формулы](../articles/138.pdf#page=10)

![С. 10 · формулы](source/138-010.jpg)

</details>

<details><summary>С. 11 · формулы</summary>

[С. 11 · формулы](../articles/138.pdf#page=11)

![С. 11 · формулы](source/138-011.jpg)

</details>

<details><summary>С. 12 · формулы</summary>

[С. 12 · формулы](../articles/138.pdf#page=12)

![С. 12 · формулы](source/138-012.jpg)

</details>

<details><summary>С. 13 · формулы</summary>

[С. 13 · формулы](../articles/138.pdf#page=13)

![С. 13 · формулы](source/138-013.jpg)

</details>

<details><summary>С. 14 · формулы</summary>

[С. 14 · формулы](../articles/138.pdf#page=14)

![С. 14 · формулы](source/138-014.jpg)

</details>

<details><summary>С. 15 · формулы</summary>

[С. 15 · формулы](../articles/138.pdf#page=15)

![С. 15 · формулы](source/138-015.jpg)

</details>

<details><summary>С. 16 · формулы</summary>

[С. 16 · формулы](../articles/138.pdf#page=16)

![С. 16 · формулы](source/138-016.jpg)

</details>

<details><summary>С. 17 · формулы</summary>

[С. 17 · формулы](../articles/138.pdf#page=17)

![С. 17 · формулы](source/138-017.jpg)

</details>

<details><summary>С. 18 · формулы</summary>

[С. 18 · формулы](../articles/138.pdf#page=18)

![С. 18 · формулы](source/138-018.jpg)

</details>

<details><summary>С. 19 · формулы</summary>

[С. 19 · формулы](../articles/138.pdf#page=19)

![С. 19 · формулы](source/138-019.jpg)

</details>

<details><summary>С. 20 · формулы</summary>

[С. 20 · формулы](../articles/138.pdf#page=20)

![С. 20 · формулы](source/138-020.jpg)

</details>

<details><summary>С. 21 · формулы</summary>

[С. 21 · формулы](../articles/138.pdf#page=21)

![С. 21 · формулы](source/138-021.jpg)

</details>

<details><summary>С. 22 · формулы</summary>

[С. 22 · формулы](../articles/138.pdf#page=22)

![С. 22 · формулы](source/138-022.jpg)

</details>

<details><summary>С. 24 · табл. S1, S2</summary>

[С. 24 · табл. S1, S2](../articles/138.pdf#page=24)

![С. 24 · табл. S1, S2](source/138-024.jpg)

</details>

<details><summary>С. 25 · рис. S1 · обозначения</summary>

[С. 25 · рис. S1 · обозначения](../articles/138.pdf#page=25)

![С. 25 · рис. S1 · обозначения](source/138-025.jpg)

</details>
