# Поиск комбинаций CRL

21 декабря 2026 года. В [подборке](combinations.md) сохранены методы, в которых разные механизмы действуют в одном алгоритме. Отдельные базовые методы из одной таблицы не образуют комбинацию.

## Поиск и проверка

Локальные карточки, первичные PDF, веб-поиск и arXiv. Основные запросы — “continual reinforcement learning masking distillation replay”, “OWL EWC bandits output heads”, “compositional modular replay Mendez”, “continual deep reinforcement learning task-agnostic policy distillation”, “world model generative replay policy distillation”. Проверены фрагменты методов и результатов. Работы только по классификации исключены. Поиск не систематический.

## Первые шесть работ, перенесённые в каталог

- [He et al., Continual Policy Consolidation for Lifelong Robot Learning](https://arxiv.org/abs/2601.22475v2), препринт 2026. Две фазы маскирования, табл. 2.
- [Kessler et al., Same State, Different Task](https://arxiv.org/abs/2106.02940), AAAI 2022. OWL, табл. 1.
- [Mendez et al., Modular Lifelong Reinforcement Learning via Neural Composition](https://arxiv.org/abs/2207.00429), ICLR 2022. BCQ, рис. 3.
- [Hafez и Erekmen, Continual Deep Reinforcement Learning with Task-Agnostic Policy Distillation](https://arxiv.org/abs/2411.16532), версия arXiv 2024. Фазы TAPD, табл. 2.
- [Ketz et al., Continual Learning Using World Models for Pseudo-Rehearsal](https://arxiv.org/abs/1903.02647), версия arXiv 2019. Рис. 2 и 4.
- [Sun et al., Knowledge Retention for Continual Model-Based Reinforcement Learning](https://arxiv.org/abs/2503.04256), версия arXiv 2025. Рис. 2, табл. 1.

## Углублённый поиск, 21 декабря 2026 года

Три линии проверки — распределение параметров, вывод контекста и воспроизведение прошлого. Включались алгоритмы, где второй механизм меняет доступ к прежнему знанию или его сохранение. Базовые варианты, упомянутые лишь как независимые сравнения, не считались гибридами. Для смежной работы ZeUS отдельно отмечено отсутствие проверки возврата. Варианты препринта и конференционная статья учитывались один раз. Шесть прежних внешних ссылок и семь новых работ получили карточки и локальные PDF.

| Строка и версия | Карточка | Проверенный фрагмент |
|---|---|---|
| 269 · [arXiv:2601.22475v2](https://arxiv.org/abs/2601.22475v2) | [CPC](../../reviews/269-cpc.md) | [С. 10](../../articles/269.pdf#page=10). После пяти этапов успех 69,4% против 57,2% у ER. Отключение фиксации маршрутизатора снижает успех до 64,5%. |
| 270 · [arXiv:2106.02940v2](https://arxiv.org/abs/2106.02940v2) | [OWL](../../reviews/270-owl.md) | [С. 7](../../articles/270.pdf#page=7). На SimpleCrossing с адаптивным выбором добавление EWC повышает успех с 0,49 до 0,59, с известной головой с 0,45 до 0,85. |
| 271 · [arXiv:2207.00429v1](https://arxiv.org/abs/2207.00429v1) | [Modular Lifelong RL](../../reviews/271-modular-lifelong-rl.md) | [С. 9](../../articles/271.pdf#page=9). Наблюдается прямой перенос, хотя после офлайн-фазы в манипуляциях возможен временный спад. |
| 272 · [arXiv:2411.16532v1](https://arxiv.org/abs/2411.16532v1) | [TAPD](../../reviews/272-tapd.md) | [С. 21](../../articles/272.pdf#page=21). На первом посещении Pong активная колонка получила 14,86 против −4,25 у Progress & Compress. |
| 273 · [arXiv:1903.02647v2](https://arxiv.org/abs/1903.02647v2) | [World Models for Pseudo-Rehearsal](../../reviews/273-world-models-for-pseudo-rehearsal.md) | [С. 8](../../articles/273.pdf#page=8). Улучшение прогноза на трёх играх сопровождается явным выигрышем контроллера только в River Raid. |
| 274 · [arXiv:2503.04256v4](https://arxiv.org/abs/2503.04256v4) | [DRAGO](../../reviews/274-drago.md) | [С. 9](../../articles/274.pdf#page=9). На Walker walk2run получено 332,38 против 287,02 у EWC, на back2run преимущество меняет знак. |
| 275 · [ICML 2023](https://proceedings.mlr.press/v202/yang23t.html) | [CoTASP](../../reviews/275-cotasp.md) | [С. 7](../../articles/275.pdf#page=7). Обучение обоих компонентов дало 0,88 против 0,62 при фиксации обоих. |
| 276 · [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/77e59fafe99e94f822e79bf9308ec377-Abstract-Conference.html) | [L2M](../../reviews/276-l2m.md) | [С. 32](../../articles/276.pdf#page=32). На CW10 успех 0,65 против 0,09 у дообучения. Вариант с известной задачей даёт 0,77 при изменённом пуле. |
| 277 · [arXiv:2007.14196v2](https://arxiv.org/abs/2007.14196v2) | [LLIRL](../../reviews/277-llirl.md) | [С. 10](../../articles/277.pdf#page=10). При смене цели и динамики пять кластеров дали −15,63 против −32,07 у одного. |
| 278 · [arXiv:2006.10701v1](https://arxiv.org/abs/2006.10701v1) | [LILAC](../../reviews/278-lilac.md) | [С. 7](../../articles/278.pdf#page=7). В исследованных меняющихся средах отдача устойчивее относительно вариантов без межэпизодного прогноза. |
| 279 · [arXiv:2110.06972v1](https://arxiv.org/abs/2110.06972v1) | [ZeUS](../../reviews/279-zeus.md) | [С. 8](../../articles/279.pdf#page=8). Исключение потери контекста ухудшает экстраполяцию. Удержание после возврата отдельно не установлено. |
| 280 · [arXiv:1812.02464v6](https://arxiv.org/abs/1812.02464v6) | [RePR](../../reviews/280-repr.md) | [С. 22](../../articles/280.pdf#page=22). Долговременная память 0,023 против 7,063 ГБ у повтора реальных кадров. На Road Runner средний счёт ниже. |
| 281 · [CoLLAs 2022](https://proceedings.mlr.press/v199/daniels22a.html) | [Hidden Replay](../../reviews/281-hidden-replay.md) | [С. 22](../../articles/281.pdf#page=22). StarCraft II Condensed. При генерации признаков добавление реальных наблюдений улучшило PM с −9,17 до −3,05. |

Дополнительные поисковые сочетания для воспроизведения подбора — “continual policy consolidation lifelong robot learning”, “sparse prompting continual reinforcement learning”, “offline continual RL LoRA CW10”, “lifelong online Bayesian inference reinforcement learning”, “latent context lifelong non-stationarity”, “model-free generative replay Starcraft”, “pseudo-rehearsal DQN memory”. Проверены тексты и выбранные таблицы, без запуска исходного кода. Полный поиск всех баз и всех цитирующих работ не проводился.
