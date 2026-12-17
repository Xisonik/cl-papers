# ARCADE: Adaptive Robot Control with Online Changepoint-Aware Bayesian Dynamics Learning

Rishabh Dev Yadav, Avirup Das, Hongyu Song, Samuel Kaski, Wei Pan · 2025

Строка **28** · PDF статьи.

[Публикация](https://arxiv.org/pdf/2512.14331v1) · [Ссылка из исходной таблицы](https://arxiv.org/html/2512.14331v1) · [Сохранённый PDF](../articles/028.pdf)

## Проблема

После скачка нагрузки старая статистика точна для прежнего робота. Сколько этой статистики стоит сохранить?

## Главная идея

ARCADE использует вероятность смены режима, чтобы решить, сколько старых данных сохранять в байесовской модели динамики.

## Как устроен подход

Номинальная физика даёт исходный прогноз, а байесовская модель доучивает остаток. Гипотезы о времени смены режима позволяют перераспределять доверие между старым и новым опытом. Этим объясняется способность быстро реагировать на скачок динамики.

Вместо одной жёсткой даты смены ведут гипотезы о границах режимов. Каждую оценивают по правдоподобию очередной невязки и априорной вероятности соответствующей смены. Новая гипотеза имеет мало данных, поэтому предсказывает менее уверенно.

После нового измерения сравнивают две гипотезы. Первая продолжает прежний режим, вторая допускает смену. Если остаток правдоподобнее при новой модели, его наблюдение повышает шансы смены относительно исходных шансов. После пересчёта оценок сохраняют только $K$ наиболее вероятных продолжений. Так старые измерения сохраняют вес внутри гипотезы о продолжении, а сброс режима остаётся альтернативой обычным колебаниям груза. [С. 7](../articles/028.pdf#page=7) · [С. 13](../articles/028.pdf#page=13)

```mermaid
flowchart TD
  n0["Новый переход"]
  n1["проверка смены режима"]
  n2["ослабление старой информации"]
  n3["обновление динамики"]
  n4["управление"]
  n0 --> n1 --> n2 --> n3 --> n4
```

[С. 2 · рис. 2 · обозначения](../articles/028.pdf#page=2)

![С. 2 · рис. 2 · обозначения](source/028-002.jpg)

## Формулы и обозначения

$$
x_{k+1}=f_{\rm nom}(x_k,u_k)+\theta_k z_k+\epsilon_k
$$

$x$ — состояние, $u$ — команда, $k$ — шаг, $f_{\rm nom}$ — расчёт по номинальной модели, $z$ — признаки перехода, $\theta$ — оцениваемые коэффициенты остатка, $\epsilon$ — непредсказуемый шум.

[Математический раздел первоисточника, динамика с адаптивной поправкой](https://arxiv.org/html/2512.14331v1#S2.E4)

### Связь величин и смысл вычисления

$$
\delta_*^j\mid z_*,h\sim\mathcal N(z_*^\top\mu_h^j,\ z_*^\top\Sigma_h^jz_*+\sigma_j^2)
$$

$\delta_*^j$ — остаток по координате $j$ после вычитания номинальной физики, $z_*$ — признаки, $h$ — гипотеза. $\mu,\Sigma$ описывают неопределённые веса поправки. Первое слагаемое дисперсии зависит от изученности направления признаков, второе — шум измерения или процесса.

## Результаты и вывод

На Cartpole и в полётах с качающимся или сбрасываемым грузом улучшились прогноз и восстановление слежения. Теоретический результат связывает regret с числом сдвигов.

Рис. 2 связывает оценивание с предиктивным управлением. При многократном движении по одному направлению остальные коэффициенты могут остаться неизвестными. Этим объясняется условие на минимальное собственное значение суммы $zz^\top$ в теории.

Для Cartpole распределение ошибки CRMSE оценивали на 20 тестовых траекториях при каждом из десяти разбиений данных. В задаче с грузом важно различать зависящую от состояния ошибку во время качания и сохраняющуюся после сброса ошибку по вертикали. [С. 8](../articles/028.pdf#page=8) · [С. 9](../articles/028.pdf#page=9)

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

## Материалы первоисточника

<details><summary>Математические записи по разделам статьи</summary>

В приложении сохранён порядок блоков веб-версии, включая вспомогательные выражения. Ссылки ведут к исходным определениям. Если запись не удалось перенести, оставлена ссылка. Номера блоков могут отличаться от нумерации уравнений PDF.

**II Methodology**

[Блок 1 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.E1)

$$
x_{k+1}=f_{\text{nom}}(x_{k},u_{k})+f_{\Delta}(x_{k},u_{k})+\epsilon_{k},
$$

**II-A Offline Training**

[Блок 2 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.E2)

$$
z_{k}\sim q_{\phi}(z_{k}\mid x_{k},u_{k}),\quad f_{\Delta}\sim\mathcal{N}(\theta_{0}z_{k},\sigma^{2}I),
$$

****

[Блок 3 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.E4)

$$
x_{k+1}=f_{\rm nom}(x_{k},u_{k})+\theta_{k}z_{k}+\epsilon_{k},
$$

[Блок 4 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.Ex2)

$$
x_{k+1}=f_{\rm nom}(x_{k},u_{k})+\theta^{\star}z_{k}+\epsilon_{k},\quad\epsilon_{k}\sim\mathcal{N}(0,\sigma^{2}I),
$$

[Блок 5 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.Ex3)

$$
\lambda_{\min}\left(\sum_{k=1}^{T}z_{k}z_{k}^{\top}\right)\to\infty\quad\text{as }T\to\infty,
$$

[Блок 6 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.Ex4)

$$
\mathbb{E}\left[\|\mu^{j}_{(T)}-\theta^{\star j}\|^{2}\right]\to 0,\quad\text{and}\quad\operatorname{tr}(\Sigma^{j}_{(T)})\to 0.
$$

[Блок 7 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.Ex5)

$$
\lambda_{\min}\left(\sum_{t\in s}z_{t}z_{t}^{\top}\right)\geq\alpha T_{s}\text{ for some }\alpha>0.
$$

[Блок 8 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.Ex6)

$$
z_{k}^{\top}\Sigma_{k,h}^{j}z_{k}\leq\min\left\{\tau^{2}R^{2},\frac{R^{2}\sigma_{j}^{2}}{\alpha t(k)}\right\}\leq\tau^{2}R^{2}+\frac{R^{2}\sigma_{j}^{2}}{\alpha},
$$

[Блок 9 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.Ex7)

$$
p(\theta^{j}\mid h)=\mathcal{N}\left(\mu^{j}_{k-1,h},\frac{1}{\gamma_{k}}\Sigma^{j}_{k-1,h}\right),\quad\forall j=1,\dots,d
$$

[Блок 10 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.E7)

$$
\mathcal{L}_{k,h}=\mathcal{L}_{k-1,h}+\log p(\delta_{k}\mid z_{k},c_{k})\\
+\log p(c_{k}\mid c_{1:k-1},x_{1:k},u_{1:k}),
$$

[Блок 11 в первоисточнике](https://arxiv.org/html/2512.14331v1#S2.Ex9)

$$
p(\delta_{*}\mid z_{*},h)=\prod_{j=1}^{d}\mathcal{N}\left(\delta_{*}^{j}\mid z_{*}^{\top}\mu^{j}_{k,h},\ z_{*}^{\top}\Sigma^{j}_{k,h}z_{*}+\sigma_{j}^{2}\right)
$$

**A-A Proof of Lemma II.1**

[Блок 12 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex20)

$$
\left\lVert\Sigma^{j}_{T}\right\rVert_{2}\leq\frac{\sigma_{j}^{2}}{\lambda_{\min}(Z_{T}^{\top}Z_{T})}.
$$

[Блок 13 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex21)

$$
\mathbb{E}\left[\|\mu^{j}_{T}-\theta^{\star j}\|^{2}\right]=\operatorname{tr}(\Sigma^{j}_{T})+\|\mathbb{E}[\mu^{j}_{T}]-\theta^{\star j}\|^{2}.
$$

**A-B Proof of Lemma II.2**

[Блок 14 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex22)

$$
\left(\Sigma^{j}_{k,h}\right)^{-1}=\gamma_{k}\left(\Sigma^{j}_{k-1,h}\right)^{-1}+\tfrac{1}{\sigma_{j}^{2}}z_{k-1}z_{k-1}^{\top}.
$$

[Блок 15 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex23)

$$
\left(\Sigma^{j}_{k,h}\right)^{-1}\succeq\tfrac{1}{\sigma_{j}^{2}}\sum_{t\in S_{s}}z_{t}z_{t}^{\top}\implies\Sigma^{j}_{k,h}\preceq\left(\tfrac{1}{\sigma_{j}^{2}}\sum_{t\in S_{s}}z_{t}z_{t}^{\top}\right)^{-1}
$$

[Блок 16 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex26)

$$
z_{k}^{\top}\Sigma^{j}_{k,h}z_{k}\leq\tau^{2}R^{2}\text{ at }t(k)=1.
$$

[Блок 17 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex27)

$$
z_{k}^{\top}\Sigma^{j}_{k,h}z_{k}\leq\min\left\{\tau^{2}R^{2},\frac{R^{2}\sigma_{j}^{2}}{\alpha\,t(k)}\right\}\leq\tau^{2}R^{2}+\frac{R^{2}\sigma_{j}^{2}}{\alpha},
$$

**A-C Changepoint Scoring**

[Блок 18 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex28)

$$
\mathcal{L}_{k,h}:=\log p(\delta_{1:k},c_{1:k}^{(h)}\mid x_{1:k},u_{1:k})
$$

[Блок 19 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.SS3.p2.2)

$$
\log p(\delta_{1:k},c_{1:k}\mid x_{1:k},u_{1:k})\\
=\log p(\delta_{1:k-1},c_{1:k-1}\mid x_{1:k-1},u_{1:k-1})\\
+\log p(c_{k}\mid c_{1:k-1},x_{1:k},u_{1:k})+\log p(\delta_{k}\mid c_{1:k},x_{1:k},u_{1:k})
$$

[Блок 20 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex29)

$$
\mathcal{L}_{k,h}=\mathcal{L}_{k-1,h}+\log p(\delta_{k}\mid z_{k},c_{k})+\log p(c_{k}\mid c_{1:k-1},x_{1:k},u_{1:k}).
$$

[Блок 21 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex32)

$$
p(\delta_{k}^{j}\mid z_{k},c_{k})=\int p(\delta_{k}^{j}\mid\theta^{j},z_{k})\,p(\theta^{j}\mid c_{k})\,d\theta^{j}
$$

[Блок 22 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex33)

$$
p(\delta_{k}^{j}\mid z_{k},c_{k})=\mathcal{N}\left(\delta_{k}^{j}\mid z_{k}^{\top}\mu^{j}_{k-1,h},\ \frac{1}{\gamma_{k}}z_{k}^{\top}\Sigma^{j}_{k-1,h}z_{k}+\sigma_{j}^{2}\right)
$$

[Блок 23 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.SS3.p8.2)

$$
\log p(\delta_{k}^{j}\mid z_{k},c_{k})=-\frac{1}{2}\log\left(2\pi\left(\tfrac{1}{\gamma_{k}}z_{k}^{\top}\Sigma^{j}_{k-1,h}z_{k}+\sigma_{j}^{2}\right)\right)\\
-\frac{1}{2}\frac{\left(\delta_{k}^{j}-z_{k}^{\top}\mu^{j}_{k-1,h}\right)^{2}}{\tfrac{1}{\gamma_{k}}z_{k}^{\top}\Sigma^{j}_{k-1,h}z_{k}+\sigma_{j}^{2}}
$$

[Блок 24 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.SS3.p9.2)

$$
\log p(\delta_{k}\mid z_{k},c_{k})=-\frac{1}{2}\sum_{j=1}^{d}\Bigg[\log(2\pi(\tfrac{1}{\gamma_{k}}z_{k}^{\top}\Sigma^{j}_{k-1,h}z_{k}+\sigma_{j}^{2}))\\
+\frac{\left(\delta_{k}^{j}-z_{k}^{\top}\mu^{j}_{k-1,h}\right)^{2}}{\tfrac{1}{\gamma_{k}}z_{k}^{\top}\Sigma^{j}_{k-1,h}z_{k}+\sigma_{j}^{2}}\Bigg]
$$

**A-D Proof of Theorem II.4**

[Блок 25 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.SS4.p1.2)

$$
\underbrace{\sum_{k=1}^{T}\left(\mathbb{E}\left[\|\delta_{k}-\hat{\delta}_{k}\|^{2}\right]-\mathbb{E}\left[\|\delta_{k}-\hat{\delta}_{k}^{(h^{\star})}\|^{2}\right]\right)}_{\text{(A) Beam approximation error}}\\
+\underbrace{\sum_{k=1}^{T}\left(\mathbb{E}\left[\|\delta_{k}-\hat{\delta}_{k}^{(h^{\star})}\|^{2}\right]-\|\delta_{k}-\theta_{[k]}^{\star}z_{k}\|^{2}\right)}_{\text{(B) Estimation error within segments}}.
$$

[Блок 26 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex34)

$$
\sum_{j=1}^{\kappa+1}\mathcal{O}(\ell\log T_{j})\leq\mathcal{O}(\kappa\ell\log T),
$$

[Блок 27 в первоисточнике](https://arxiv.org/html/2512.14331v1#A1.Ex35)

$$
\mathcal{O}(\log K)+\mathcal{O}(\kappa\ell\log T)=\mathcal{O}(\log T+\kappa\ell\log T),
$$

**B-A Latent Representations and Posterior Conditioning**

[Блок 28 в первоисточнике](https://arxiv.org/html/2512.14331v1#A2.SS1.p1.2)

$$
\mathcal{L}_{\text{MAP}}(\phi,\theta_{0})=\sum_{k=1}^{N}\left(x_{k+1}-\left(f_{\rm nom}(x_{k},u_{k})+\theta_{0}\phi(x_{k},u_{k})\right)\right)^{2}\\
+\lambda_{\theta}\left\lVert\theta_{0}\right\rVert^{2}+\lambda_{\phi}\left\lVert\phi\right\rVert^{2},
$$

**B-B Statistical Interpretation of Changepoint Detection as a Likelihood Ratio Test**

[Блок 29 в первоисточнике](https://arxiv.org/html/2512.14331v1#A2.Ex36)

$$
p(c_{k}=1\mid\cdot)=\frac{\pi\cdot p(\delta_{k}\mid z_{k},\mathcal{H}_{1})}{\pi\cdot p(\delta_{k}\mid z_{k},\mathcal{H}_{1})+(1-\pi)\cdot p(\delta_{k}\mid z_{k},\mathcal{H}_{0})},
$$

[Блок 30 в первоисточнике](https://arxiv.org/html/2512.14331v1#A2.Ex37)

$$
p(\delta_{k}\mid z_{k})=\pi\cdot p(\delta_{k}\mid z_{k},\mathcal{H}_{1})+(1-\pi)\cdot p(\delta_{k}\mid z_{k},\mathcal{H}_{0}).
$$

[Блок 31 в первоисточнике](https://arxiv.org/html/2512.14331v1#A2.Ex38)

$$
\Lambda_{k}=\frac{p(\delta_{k}\mid z_{k},\mathcal{H}_{1})}{p(\delta_{k}\mid z_{k},\mathcal{H}_{0})}.
$$

[Блок 32 в первоисточнике](https://arxiv.org/html/2512.14331v1#A2.Ex39)

$$
p(c_{k}=1\mid\cdot)=\frac{\pi\cdot\Lambda_{k}}{\pi\cdot\Lambda_{k}+(1-\pi)}.
$$

[Блок 33 в первоисточнике](https://arxiv.org/html/2512.14331v1#A2.Ex40)

$$
\log\frac{p(c_{k}=1\mid\cdot)}{p(c_{k}=0\mid\cdot)}=\log\Lambda_{k}+\log\frac{\pi}{1-\pi}.
$$

[Блок 34 в первоисточнике](https://arxiv.org/html/2512.14331v1#A2.Ex41)

$$
\tilde{p}_{\beta}(\theta)=\frac{p(\theta\mid\mathcal{D}_{1:k-1})^{\beta}}{Z_{\beta}},
$$

</details>

Нажмите на строку, чтобы увидеть страницу с подписями, шкалами и обозначениями. Ссылка над изображением открывает соответствующее место в PDF.

<details><summary>С. 1 · рис. 1</summary>

[С. 1 · рис. 1](../articles/028.pdf#page=1)

![С. 1 · рис. 1](source/028-001.jpg)

</details>

<details><summary>С. 3 · формулы</summary>

[С. 3 · формулы](../articles/028.pdf#page=3)

![С. 3 · формулы](source/028-003.jpg)

</details>

<details><summary>С. 4 · формулы</summary>

[С. 4 · формулы](../articles/028.pdf#page=4)

![С. 4 · формулы](source/028-004.jpg)

</details>

<details><summary>С. 5 · формулы</summary>

[С. 5 · формулы](../articles/028.pdf#page=5)

![С. 5 · формулы](source/028-005.jpg)

</details>

<details><summary>С. 6 · формулы</summary>

[С. 6 · формулы](../articles/028.pdf#page=6)

![С. 6 · формулы](source/028-006.jpg)

</details>

<details><summary>С. 7 · рис. 3 · формулы</summary>

[С. 7 · рис. 3 · формулы](../articles/028.pdf#page=7)

![С. 7 · рис. 3 · формулы](source/028-007.jpg)

</details>

<details><summary>С. 8 · рис. 4 · табл. I, II · обозначения</summary>

[С. 8 · рис. 4 · табл. I, II · обозначения](../articles/028.pdf#page=8)

![С. 8 · рис. 4 · табл. I, II · обозначения](source/028-008.jpg)

</details>

<details><summary>С. 9 · табл. III · обозначения</summary>

[С. 9 · табл. III · обозначения](../articles/028.pdf#page=9)

![С. 9 · табл. III · обозначения](source/028-009.jpg)

</details>

<details><summary>С. 10 · рис. 5</summary>

[С. 10 · рис. 5](../articles/028.pdf#page=10)

![С. 10 · рис. 5](source/028-010.jpg)

</details>

<details><summary>С. 11 · обозначения</summary>

[С. 11 · обозначения](../articles/028.pdf#page=11)

![С. 11 · обозначения](source/028-011.jpg)

</details>

<details><summary>С. 12 · обозначения</summary>

[С. 12 · обозначения](../articles/028.pdf#page=12)

![С. 12 · обозначения](source/028-012.jpg)

</details>

<details><summary>С. 13 · рис. 6 · обозначения</summary>

[С. 13 · рис. 6 · обозначения](../articles/028.pdf#page=13)

![С. 13 · рис. 6 · обозначения](source/028-013.jpg)

</details>

<details><summary>С. 14 · табл. IV · формулы</summary>

[С. 14 · табл. IV · формулы](../articles/028.pdf#page=14)

![С. 14 · табл. IV · формулы](source/028-014.jpg)

</details>

<details><summary>С. 15 · табл. V, VI · обозначения</summary>

[С. 15 · табл. V, VI · обозначения](../articles/028.pdf#page=15)

![С. 15 · табл. V, VI · обозначения](source/028-015.jpg)

</details>

<details><summary>С. 16 · табл. VII</summary>

[С. 16 · табл. VII](../articles/028.pdf#page=16)

![С. 16 · табл. VII](source/028-016.jpg)

</details>
