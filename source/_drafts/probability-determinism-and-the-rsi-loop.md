---
title: 概率、确定、再概率：这条弧线是什么
tags:
  - AI
  - LLM
  - RSI
  - Evolution
---

你的问题是连着的三句：“物理世界的概率性 -> 计算机/软件工程的确定性 -> LLM 又回到了概率世界”，这个过程为什么会这样？看起来是把物理世界彻底在数字世界给模拟了，为什么会走到这一步？人类的存在，是不是造物主构建的一个 RSI loop，通过 RSI 帮造物主完成某个算法？

三句话共用一个词：概率。第一句成不成立，取决于三个阶段里的“概率”是不是同一个意思，后两句又都建在第一句上。所以先定词，再往下走。

两点读法。第一，下文每个论断前后带一个标记：【已确立】是有定理、实验或主流共识支撑的结果；【严肃假说】是有人认真论证、但尚无定论的主张；【推测】是目前没有证据能区分的想法；【立场】是证据决定不了、只能选择的态度；【我的判断】是我从前面的材料推出来的，不是引来的。【类比】后面都写明它在哪里断掉。第二，一个假设：RSI 取你在《Agentic 工程的苦涩教训》里的用法，“把每次执行经验作为样本收集起来，反馈给 agent，让它迭代自身。这就是 RSI，recursive self-improvement 的雏形”，再类比到进化和文明。它比这个词在 AI 文献里的严格含义弱，第三节会把两者分开。

## 一、三段里的“概率”不是同一个词

### 先把四个词定下来

后面只用这四个词，不再混用。

**本体随机**：即使掌握关于系统的全部信息，结果仍然不确定。随机性在世界里，不在观察者的脑子里。

**认识上的不确定**：演化规则是确定的，但观察者的信息或算力有限，只能给出统计性的预测。

**工程确定性**：在某一个抽象层上，同样的输入必得到同样的输出。它是一份契约，靠付出代价把出错概率压到可以忽略，不是零。

**被计算的概率**：概率分布是计算的对象和产物，计算过程本身是确定的。

还有一个工程师日常说的“概率性”，四个词都不是它，我把它叫**行为不可保证**：没有一份规格能事先保证这次输出是对的，只能说对的比例有多高。

### 物理世界是哪一种

量子力学的标准表述里，概率是内建的：量子态给出的是测量结果的概率【已确立】。但这是不是本体随机，取决于诠释。[Myrvold 在 SEP 的综述](https://plato.stanford.edu/entries/qt-issues/)里写，有前途的坍缩理论都是随机的；de Broglie–Bohm 理论里粒子有确定的轨迹；Everett 一派保留确定的幺正演化、不要坍缩。[Hoefer 的《Causal Determinism》](https://plato.stanford.edu/entries/determinism-causal/)说得更直接：量子力学反而是现代“真正确定性理论”的最佳候选之一，“一切取决于采取什么诠释和哲学决定”，并且整个条目的结论是，目前没有共识说决定论对我们的世界是真是假。Bell 定理排除的是满足定域性（可因子化）条件的那一类理论，2015 年三组实验堵上了主要漏洞；它没有排除决定论本身，因为 de Broglie–Bohm 理论就是一个能用的隐变量理论，代价是违反参数独立性这一条定域性条件，但不允许超光速通信（[SEP, Bell's Theorem](https://plato.stanford.edu/entries/bell-theorem/)）【已确立】。

所以“物理世界的概率性”如果指本体随机，这句话的真假目前不可知，原因是几种诠释给出同样的实验预言。

宏观世界里我们碰到的不可预测，大多是另一种。混沌系统对初值极端敏感，但[SEP 的 Chaos 条目](https://plato.stanford.edu/entries/chaos/)强调，“混沌行为总是确定性的”，把决定论等同于可预测性，是把一个本体性质和一个认识性质混在了一起，由此得到的只是“认识形式的非决定论”【已确立】。再往上，[Wolpert](https://arxiv.org/abs/0708.1362) 为“推断装置”证明了一组不可能性结果，它们与具体物理定律无关，性质上类似停机定理；按他的说法，在有限的意义上，Laplace 认为即使在经典、非混沌的宇宙里未来也能被无误预测，是错的【已确立，在他的形式定义下】。

【我的判断】对“物理世界是概率的”这句话，经得起各种诠释的版本是：**对任何身处其中、资源有限的观察者，世界只能被统计地预测。** 这是认识上的不确定，它对大脑和对 LLM 是同一个处境，后面两节用的都是这个版本。

顺带一处要改。你在《自主进化的悖论：谁来做突变？》结尾写：“就像宇宙不能被观测，一旦观测，宇宙就开始坍塌。”【类比】它在物理上断在这里：坍缩是标准表述里的一条公设，Myrvold 指出各种标准表述都没有精确说明它何时适用；把坍缩系于观察者意识的（London–Bauer、Wigner）只是其中一支，Bohm 和 Everett 的方案里根本没有坍缩。这句话当修辞可以，不能替“选择会困住进化”这个判断作证。

### 计算机的确定性是造出来的

数字电路的确定性不是物理世界给的，是从噪声里抢出来的。做法是用连续的电压表示有限的几个值，在输入和输出阈值之间留出噪声容限，让每一级器件“在误差有机会累积之前恢复出正确的值”；模拟系统则是误差逐级累积（[MIT 6.004, The Digital Abstraction](https://computationstructures.org/lectures/digital/digital.html)）【已确立】。它也从来不是零错误：Google 的研究者对一个大规模商用服务器机群做了 2.5 年的实测，每年有超过 8% 的内存条出过错（[Schroeder 等, 2009](https://research.google/pubs/dram-errors-in-the-wild-a-large-scale-field-study/)）【已确立】。

这背后的理论是 [Shannon 1948](https://archive.org/stream/bstj27-3-379/bstj27-3-379_djvu.txt) 的有噪信道编码定理：信源的熵率低于信道容量时，存在一种编码，使传输的错误频率任意小【已确立】。也就是说，工程确定性是一项统计成就：用冗余换来出错概率的下降，降到上层可以假装它不存在。

到了系统层面，软件工程也没有确定过。Google 的 SRE 手册开宗明义：“100% 大概从来不是正确的可靠性目标”，可用性按几个 9 来谈，用 error budget 管理（[SRE Book, Embracing Risk](https://sre.google/sre-book/embracing-risk/)）【已确立，作为行业做法】。

【我的判断】第二阶段的“确定性”是某一层上的局部契约。往下看是被压住的噪声，往上看是按概率管理的系统。你在《Harness Engineering：在混沌中建立秩序》里写“传统软件工程追求确定性——给定输入，输出确定”，这句话对函数和编译器成立，对整个系统一直不成立。

### LLM 是确定的计算，概率的内容

语言模型的定义就是学一个概率函数。[Bengio 等 2003](https://www.jmlr.org/papers/v3/bengio03a.html) 的第一句：统计语言建模的目标，是学习一种语言中词序列的联合概率函数【已确立】。你自己在《LLM 的本质——函数》里已经把话说完了：“LLM 就是一个函数。”紧接着的一段是：“不是比喻，不是类比，是数学意义上的函数。输入一组 Token，输出一个概率分布。”

这就是第四个词：被计算的概率。从 token 到分布的那一步是确定的，随机性是在采样时人为加进去的，通常还是可以用种子重放的伪随机数。实际部署里即使配置成“确定”也会有波动，[Atil 等 2024](https://arxiv.org/abs/2408.04667) 在这种配置下测到各次运行之间准确率最多相差 15%；摘要没有给出原因，我不替它补。

但工程师头疼的并不是采样。把温度调到 0，模型照样会漏读需求、找错入口。你那句“Prompt 只能让模型更可能正确，不能让系统必须正确”里的“更可能”，说的是任务上的正确率，是行为不可保证：模型是从样本里归纳出来的近似，没有规格可以对着它证明这次输出是对的。它既不是本体随机，也不是采样噪声。

### 所以这不是一次回归

【我的判断】把三段读成“概率 → 确定 → 概率”，是同一个词换了三次意思。按上面的定义重写，三段是：

1. 对有限观察者只能统计预测的世界（认识上的不确定；是否还有本体随机，不可知）；
2. 在这个世界里用冗余造出来的可靠比特（工程确定性）；
3. 在可靠比特之上，把概率分布当作内容来算的模型（被计算的概率），以及由此带来的行为不可保证。

这三样今天同时存在，是一叠，不是先后替代。而且第三层是第二层的产物：一次前向计算是海量的精确运算，任何一级的误差如果像模拟电路那样累积，什么也学不出来。LLM 没有离开确定性，它站在确定性上面。

你的直觉里成立的部分，要换个说法：**回去的是问题域，不是底层。** 写得出精确规则的任务，是软件工程几十年来的主场；剩下的语言、感知、判断，规则写不出来，只能从样本里归纳，而归纳的结果只能带着错误率交付。

这一步其实从一开始就在计划里。[Turing 1950](https://academic.oup.com/mind/article/LIX/236/433/986238) 一边说离散状态机的未来状态总可以预测，“让人想起 Laplace 的观点”，一边在“学习机器”一节提出先造一个儿童机器再教育它，把这个过程逐项对应到进化（儿童机器的结构对应遗传物质，改动对应突变，实验者的判断对应自然选择），还写了一句：“在学习机器里包含一个随机元素，大概是明智的。”【已确立】Shannon 1948 更巧：同一篇论文，后半讲怎样在噪声里得到可靠，前半先把英文文本当作随机过程，用逐阶的统计近似去生成它，二阶词近似的样例是“THE HEAD AND IN FRONTAL ATTACK ON AN ENGLISH WRITER…”【已确立】。工程确定性和统计语言模型是同一年、同一个人、同一篇文章里出生的。

先后顺序由成本决定。[Sutton 的 The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)把原因归到 Moore 定律：研究者习惯把可用算力当成常数，于是往系统里写人的知识，而长期看只有能吃下更多算力的搜索和学习在起作用。【我的判断】统计那条路在 1950 年就有了蓝图，缺的是足够便宜的精确计算；确定性先行，是因为它是统计学习的原料。

### 同样的层序，生命里出现过一次

【类比】嘈杂的化学之上，先出现的是高保真的离散记忆：染色体复制的错误率低到每碱基每轮约 10⁻¹⁰，由碱基选择（约 10⁻⁵）、校对（约 10⁻²）、错配修复（约 10⁻³）三级串联得到（[Fijalkowska 等 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3391330/)）【已确立】。[Eigen](https://pmc.ncbi.nlm.nih.gov/articles/PMC129678/) 的误差阈值说明了为什么必须如此：错误率超过某个界限，“关于原先野生型的记忆荡然无存”，这个界限由序列长度和选择优势决定【已确立，准种模型内】。保真度不够，信息攒不下来；错误率为零，又没有变异可选。然后，在这层记忆造出来的身体里，才长出神经系统这种统计学习者。

所以两处真正共有的模式是：**先有压住噪声的记忆层，才有在它上面做累积式统计搜索的学习层。** 保真是累积的前提，这句话在生物和计算里都有独立证据。

它断在两处。基因组规定的是怎样长出一个大脑，大脑并不运行在 DNA 的逻辑上；数字电路则直接执行模型。进化里也没有谁在安排先后。这个类比只支持“保真层在先、学习层在后”，不支持“两者是同一个设计”。

## 二、被搬进数字世界的是什么

### 模型学的是人留下的痕迹

训练目标已经说明了对象：词序列的联合概率。被建模的是人类写下来的文本（以及图像、代码、传感器记录），是世界被人遇到之后留下的压缩痕迹，连同人的错误和虚构，不是物理本身。

压缩痕迹，能不能得到痕迹背后那个世界的模型？这是真有分歧的地方。

预测和压缩等价，这一点早已确立；[Delétang 等](https://arxiv.org/abs/2309.10668)的实验是，主要在文本上训练的 Chinchilla 70B 把 ImageNet 图块压到原大小的 43.4%（PNG 是 58.5%），把 LibriSpeech 音频压到 16.4%（FLAC 是 30.3%）【已确立】。学到的东西不限于语言表面。

一边的立场是 [Bender 与 Koller](https://aclanthology.org/2020.acl-main.463/)：只在形式上训练的系统，先验地没有办法学到意义【立场，带论证】。反方的实验证据是：只看棋谱、不知道规则的 Othello-GPT 内部出现了棋盘状态的非线性表征，干预这个表征会改变输出（[Li 等](https://arxiv.org/abs/2210.13382)）；LLM 内部有空间和时间的线性表征（[Gurnee 与 Tegmark](https://arxiv.org/abs/2310.02207)）【已确立，作为实验发现】。

但表征存在，不等于抓住了生成规律。[Vafa 等 2024](https://arxiv.org/abs/2406.03689) 用新的度量发现，生成模型隐含的世界模型“远不如看上去连贯”，换一个略有不同的任务就会失败。[Vafa 等 2025](https://arxiv.org/abs/2507.06952) 更尖锐：基础模型可以在训练任务上表现出色，但在行星轨道数据上训练的模型，改去做新的物理任务时“始终无法应用牛顿力学”，表现得像是学了一堆“不能泛化的任务专用启发式”。视频生成模型也一样：分布内完美，分布外失败，泛化是“按案例”的，作者的结论是光靠放大规模不足以发现基本物理定律（[Kang 等](https://arxiv.org/abs/2411.02385)）【以上均已确立，在各自的实验设置内】。

【我的判断】目前证据支持的说法是：模型学到的比表面统计多，比定律少。它能预测痕迹，对痕迹背后的生成者只做到了局部、不稳定的恢复。“各种模型的表征正在收敛到同一个关于现实的统计模型”（[Huh 等, Platonic Representation Hypothesis](https://arxiv.org/abs/2405.07987)）是【严肃假说】，上面的反例是它必须面对的。

### 学出来的物理仿真器，仿的是哪一层

物理领域确实出现了学习型仿真器超过数值仿真的例子。[GraphCast](https://arxiv.org/abs/2212.12794) 直接从再分析数据训练，一分钟内给出全球 0.25° 分辨率的 10 天预报，在 1380 个验证目标的 90% 上显著优于最准确的业务确定性预报系统【已确立】。[AlphaFold](https://pmc.ncbi.nlm.nih.gov/articles/PMC8371605/) 在没有相似已知结构的情况下也能达到原子级精度，训练用的是 PDB 里已有的结构【已确立】。

你 2020 年在《是什么阻碍了人类的进化》里写过后一件事的意义：“粗略的估算一下，一个典型的蛋白质就有 10^300 种可能的结构，如果通过暴力计算进行穷举，所花的时间比已知的宇宙的时间还要长。”AlphaFold 没有去模拟折叠的物理过程，它从已有的答案里学到了一条捷径。

【我的判断】这两个例子说明的是：在某个粗粒度层面上存在规律，学习可以从结果的记录里把它找出来，并且比从第一性原理一步步算便宜得多。它们是 emulator，摊销的是此前的观测和计算，不是在数字世界里重建了物理。

### 四道上限

1. **混沌。** 确定性系统的可预测时间有上限，换更好的模型不能取消它（[SEP, Chaos](https://plato.stanford.edu/entries/chaos/)）【已确立】。
2. **计算不可约。** [Wolfram](https://www.wolframscience.com/nks/p739--computational-irreducibility/) 的主张是，对很多系统，除了几乎一步不少地把它的演化算一遍，没有办法预测它会怎样。在具体的计算系统里这有例证；它在自然界里有多普遍，是【严肃假说】。它如果成立，捷径只存在于可约的“口袋”里，蛋白质结构和中期天气恰好是这样的口袋。
3. **量子。** Feynman 的猜想是，经典计算机模拟量子系统只能是低效的，这也是量子计算的出发点（[SEP, Quantum Computing](https://plato.stanford.edu/entries/qt-quantcomp/) 的转述；原文我没有读到）【严肃假说，被广泛接受但未证明】。
4. **自包含。** [Lloyd 的估算](https://arxiv.org/abs/quant-ph/0110141)是，宇宙迄今最多在 10⁹⁰ 个比特上做过 10¹²⁰ 次运算【已确立，作为给定物理下的估算】。宇宙的一部分装不下整个宇宙的全分辨率模型，加上前面 Wolpert 的推断上限，“彻底模拟”在原则上就被封住了。

### 为什么会走到这一步

【我的判断】没有谁立项要把物理世界搬进数字世界。走到这里是三件事叠出来的：预测有用；能吃算力的方法只有搜索和学习（Sutton）；而人类尺度上的世界恰好可压缩，有规律可学。

所以第二句要重述。“把物理世界彻底在数字世界给模拟了”不成立：被建模的是痕迹，达到的是某些粗粒度层面上的 emulation，上面有四道原则性的上限。成立的说法是：**数字世界里长出了第二种观察者。** 它做的事和神经系统做的事属于同一类：从有限的痕迹里建立预测模型，在不确定里行动。

自由能原理把这一类说得最宽。[Friston 等](https://arxiv.org/abs/2201.06387)把它表述为对自组织的一种规范性解释，用最优贝叶斯设计和决策来描述【严肃假说；它更像一个描述框架，能否被证伪有争议，这是我的判断】。【类比】按这个框架，大脑和 LLM 都是在不确定下做预测的系统。它断在：LLM 是离线地在别人的痕迹上训练的，部署之后不因使用而改变，也没有“维持自身存在”这件事压在它身上。你在《时间不存在，进化不在乎》里已经点到这个断口：“LLM 缺的不是时间，是累积性。”

这一节不可知的部分是：从痕迹里恢复出来的结构，能在训练分布之外走多远。Othello 的结果和轨道力学的结果指向相反，现在没有理论能说清什么条件下得到的是生成规律、什么条件下只是启发式。这是经验问题，会有答案，只是还没有。

## 三、造物主的 RSI Loop

### RSI 的三个强度

这个词要分三档，否则后面每句话都会滑。

**优化**：变异加筛选，让解变好。

**改进改进者**：过程改变了自己变异、筛选或记忆的方式。

**严格的 RSI**：系统用当前的能力改写自己的机制，改完的机制再去做下一次改写。[Schmidhuber 的 Gödel machine](https://arxiv.org/abs/cs/0309048)是它的理论形态：一旦找到证明说明改写有用，就改写自己代码的任何部分。[Darwin Gödel Machine](https://arxiv.org/abs/2505.22954)（2025）承认这种证明“在实践中不可能”，改成反复修改自己的代码、用编码 benchmark 做经验验证、并保留一个受进化启发的 agent 档案，SWE-bench 成绩从 20.0% 升到 50.0%【已确立，作为实验结果】。

你的 Autopilot 在第二档：SKILL、规则、工具随任务改进，lesson 经后续任务验证才晋升，模型权重不动。你自己用的词是“雏形”，是准确的。下面说的“RSI loop”都按第二档理解，除非另说。

### 从基因到 AI，确实是一叠越搜越快的搜索

你的直觉有一个扎实的事实底座，先把它摆出来。

进化可以被严格地当作一种学习来研究：[Valiant](https://eccc.weizmann.ac.il/report/2006/120/) 把进化接到计算学习理论上，给出可进化性的定量定义，并证明有些机制类可进化、有些不可【已确立，作为形式框架】。

生物内部就有第二档的东西。细菌在压力下由 SOS、RpoS 等应激反应调高突变率，“在时间上调节诱变”，可能加速适应；而突变本身仍是随机的，多数中性或有害，也不瞄准特定基因（[Galhardo, Hastings 与 Rosenberg 2007](https://pmc.ncbi.nlm.nih.gov/articles/PMC3319127/)）【机制已确立；它对长期进化的贡献是严肃假说】。这和你在《硅基进化的天花板》里的概括一致：“方向是盲的，但策略不是。”

再往上，[Szathmáry](https://pmc.ncbi.nlm.nih.gov/articles/PMC4547294/) 的重大进化转变清单从原始细胞一直排到“有自然语言的人类社会”，这些转变的共同点是“信息储存和传递的方式变了”【已确立，作为主流框架】。文化这一层有自己的判据：行为改变、社会传递、表现改进、三者反复发生形成棘轮（[Mesoudi 与 Thornton 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6015846/)）【已确立，作为定义】。科学可以读成一个筛选过程：Popper 的猜想与反驳是公认的选择论解释，它是否充分，SEP 说是个经验问题（[Bradie 与 Harms](https://plato.stanford.edu/entries/epistemology-evolutionary/)）。这条回路甚至被量过：[Kremer 1993](https://ideas.repec.org/a/oup/qjecon/v108y1993i3p681-716..html) 的模型预言历史上大部分时间里人口增长率与人口规模成正比，数据支持；彼此没有技术接触的社会里，初始人口多的技术进步更快【已确立】。人多，想法多，养活的人更多。

把这些接起来：每一层由前一层造出来，搜索得更快，并接管了下一层的一部分变异和筛选。这就是你在《造物者手记》里说的“一条跨越了几十亿年的 context chain 的最新一跳”。到这里为止，“人类历史表现得像一个改进改进者的回路”成立。

但有三处要收紧。

**没有固定的目标。** 这是你自己四月写的：“进化没有目的，没有方向，没有终点。”生物学的通行处理是 teleonomy：承认功能和目的的说法去不掉，但 Darwin 的理论解释适应时“无需诉诸一位仁慈的造物主”（[Allen 与 Neal, SEP](https://plato.stanford.edu/entries/teleology-biology/)）【已确立】。“自我改进”要问改进的是什么；能答的只有“还在”，而这不需要谁来定义。

**回路增益不保证大于 1。** [Bloom 等 2020](https://www.aeaweb.org/articles?id=10.1257/aer.20180338) 的结论是研究投入大幅上升，而研究生产率急剧下降；维持 Moore 定律所需的研究人员是 1970 年代初的 18 倍以上【已确立】。这条回路之所以还在加速，是因为往里倒的投入在指数增长，不是因为每一份投入越来越值钱。严格的 RSI 赌的正是这一点能被改变：让研究投入本身变成算力。它成不成，现在不知道。

**加速的时间表不能直接读成规律。** 你在《人类终将成为 Context Chain 上的三叶虫》里列过：“从无机物到单细胞：十几亿年。从单细胞到多细胞：又十几亿年。从鱼到陆地动物：几亿年。从猿到人：几百万年。从人到 AI：几十年。”【我的判断】这里有两层选择效应。一是里程碑是我们挑的，离现在越近挑得越细。二是观察者选择：[Snyder-Beattie 等 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7997718/) 的贝叶斯分析认为，这些关键转变的期望时间很可能超过地球的寿命，也许超出许多个数量级；我们只能看到恰好来得及发生的那一条历史【严肃假说，依赖模型假设】。只有一个样本，而且这个样本是以“我们在这里”为条件抽出来的。

### 这个假说最强的样子

弱的版本，你四月已经亲手驳掉了。《一个 Eval 函数的 38 亿年》里写：“有目的的复杂性是设计的签名。无目的的复杂性是进化的签名。”阑尾、智齿、转座子，都是后者。

但这个论证只排除了一种造物主：亲手设计产物的那种。最强的版本是另一种，我记作 H*：

> 造物主只选定规律和初始条件，也就是 eval 和 loop，然后完全不干预。因为它要的结果没有捷径可算，只能把过程跑一遍；也因为它要的东西无法写成目标函数，写了反而到不了。

两个“因为”都有来历。前一个是计算不可约。后一个是 Lehman 与 Stanley 的 [novelty search](https://gpbib.cs.ucl.ac.uk/gp-html/Lehman_2011_EC.html)：目标函数会通过欺骗性“实际上阻止目标被达到”，而完全忽略目标、只找新行为的搜索，在迷宫和双足行走任务上显著胜过基于目标的搜索【已确立，在这些任务上】。你 2024 年在《心之所向，道之所在》里读的[《为什么伟大不能被计划》](https://stars.library.ucf.edu/scopus2015/1281)就是这两位写的。

H* 正好是你在《进化的意义？》里提出的那个悖论的解：“怎么让一个有目的的系统，产生无目的的进化？”答案是有目的的那一方彻底退出系统。它也正好是你这一年做的事：不再替模型把每一步写死，只给工具和验收条件。你当过这样一个 loop 的造物主，所以这个假说对你来说是从里面想得通的。

同时也要看到，这一年的经验反过来限定了你四月那个论证的射程：一个只设计 loop 的设计者，产物上留下的正是“进化的签名”。Autopilot 的 playbook 里攒下来的规则和脚本，没有哪一条是你事先设计的。签名论证驳不倒 H*。

H* 所在的谱系，按出场顺序是这样的。Paley 的钟表论证；Hume 的三条反驳，即类比太弱、设计者自己还需要解释、而且“这个宇宙是我们唯一的样本”；Darwin 之后，生物学里的设计论证被削弱，设计论的支持者转而把设计推到更靠前的解释层（[Ratzsch 与 Koperski, SEP](https://plato.stanford.edu/entries/teleological-arguments/)）【已确立，作为思想史】。H* 就是这种后撤的一个现代工程版。

再往后是微调论证，对物理常数适合生命这件事，标准回应有三种：设计、多重宇宙加人择选择、不需要解释的原始巧合（[SEP, Fine-Tuning](https://plato.stanford.edu/entries/fine-tuning/)）。然后是 [Bostrom 的模拟论证](https://simulation-argument.com/simulation)，它的结论是一个三选一：人类很可能在到达“后人类”阶段前灭绝；或者后人类文明极不可能运行大量对自身进化史的模拟；或者我们几乎肯定活在模拟里。Bostrom 没有断言第三项，他认为在目前的无知下把信念大致平分给三项是合理的【已确立，作为论证结构】。它是 H* 的近亲，但不带“替造物主算某个算法”这一条。

把宇宙本身说成计算的，是数字物理：Zuse 和 Fredkin 的元胞自动机宇宙，Wheeler 的“it from bit”，Lloyd 的量子计算机宇宙。SEP 对它的评价是“几乎没有正面证据”，经典版本还与主流物理把连续性当真的做法相抵触（[SEP, Computation in Physical Systems](https://plato.stanford.edu/entries/computation-physicalsystems/)）；[Aaronson](https://arxiv.org/abs/quant-ph/0206089) 证明 Wolfram 那种用“长程线”连接纠缠粒子的确定性模型，不可能同时与狭义相对论和 Bell 不等式的违反相容【已确立】。更近的两篇把宇宙说成学习系统：[Vanchurin](https://arxiv.org/abs/2008.01540) 讨论“整个宇宙在最基本层面是一个神经网络”的可能性，[Alexander 等](https://arxiv.org/abs/2104.03902)提出“宇宙学习自己的物理定律”。这两篇都是【推测】，作者自己也这么措辞。

离你的想法最近的，是宇宙自然选择及其智能版本。[Smolin](https://ar5iv.labs.arxiv.org/html/hep-th/0612185) 假设黑洞内部反弹出新宇宙，每次参数有微小变化，于是参数会被选择到黑洞产量的局部极大附近。[Crane](https://ar5iv.labs.arxiv.org/html/hep-th/9402104) 在此之上加了一条猜想：成功的工业文明最终会制造黑洞，他把合起来的想法叫 meduso-anthropic principle；[Vidal](https://arxiv.org/abs/0803.1087) 称之为 cosmological artificial selection，认为对整个宇宙的模拟会是未来科学活动的结果【均为推测】。这是一个没有外部造物主的宇宙级 RSI loop：能产生智能的宇宙，由智能去生出更多宇宙，造物者都在链条内部。

Omega 点式的终末论（Teilhard de Chardin、Tipler）也属于这条谱系，但我没有取到能核对的权威文本，这里不转述它们的细节。它们共同依赖的前提，即信息处理可以无限累积到一个终点，可以单独检验：[Krauss 与 Starkman](https://arxiv.org/abs/astro-ph/9902189) 的结论是，在一个永远膨胀的宇宙里，任何文明在整个宇宙历史上能够回收的总信息量是有限的【已确立，在给定宇宙学下】。

### 它比对手多预测了什么

把 H* 和四个对手放在一起。

A. **无向进化加累积文化**：没有设计者，没有目标，上一小节的全部事实。
B. **人择选择**：Carter 的弱人择原理，我们在宇宙中的位置必然特殊到与我们作为观察者的存在相容（[SEP, Fine-Tuning](https://plato.stanford.edu/entries/fine-tuning/) 引 Carter 1974）。世界“像是为产生我们而设”这个印象，本身没有证据分量。
C. **热力学解释**：[England](https://arxiv.org/abs/1209.1179) 推出自复制过程产热的下界，自复制必然由熵的产生来驱动【已确立，作为推导】。结构在能量梯度下出现，不需要目的。你在《时间不存在，进化不在乎》里说的是同一件事：“进化不是对抗时间的方向，是借用时间的方向。”
D. **宇宙自然选择**：见上。

检验的办法是问：H* 说了什么，是这四个都不说、并且可以观察的？

**第一，如果造物主的机器和我们的计算机同类，物理应当有分辨率。** 这是可以查的。[Beane 等](https://arxiv.org/abs/1210.1847)推出，若宇宙是立方格点上的数值模拟，最高能宇宙线的分布可能带上反映格点结构的转动对称性破缺，现有能谱的截断把格距倒数限制在约 10¹¹ GeV 以上。[Fermi 对 GRB 090510 的观测](https://arxiv.org/abs/0908.1832)把光速随能量线性变化所对应的量子引力质量标度推到显著高于 Planck 质量【均已确立，结果为零】。到目前没有看到任何痕迹。但 H* 可以回答：模拟做得足够细，或者机器本来就是量子的，或者造物主只是选定规律、根本没在“运行”什么。零结果碰不到它。

**第二，如果这个 loop 是为产生 RSI 而设的，智能应当容易出现。** 现有的分析指向相反：Snyder-Beattie 等的结果支持 Carter 的论证，智能生命在宇宙中极为罕见。H* 可以回答：造物主不在乎效率，或者不可约性要求这么浪费。

**第三，替别人算的算法要有目标和读出。** 你的 loop 有这两样：ticket 和验收条件写在文件里，outer agent 读结果。在我们的世界里，没有人找到那份目标文件；唯一起作用的 eval 是“还在”，它不需要谁来写。H* 可以回答：目标是故意藏起来的。

**第四，回归。** 造物主的能力从哪来？如果来自它自己的 RSI loop，问题只是上移一层，这是 Hume 的老反驳。如果它不需要来历，那么“不需要来历的东西”就是被允许的，一个不需要造物主的 loop 同样可以。

对照一下 D。Smolin 2006 年把话说死了：宇宙自然选择预言中子星是 kaon 凝聚星，质量上限约 1.6 个太阳质量；他把超过这个值的观测称为“危险情形”。2010 年 [Demorest 等](https://arxiv.org/abs/1010.5788)测到 1.97 ± 0.04 个太阳质量，2019 年 [Cromartie 等](https://arxiv.org/abs/1904.06759)测到 2.14。【我的判断】按 2006 年的表述，这条预言被后来的测量否定了。这恰恰是它作为科学假说的资格：它说了什么不会发生。

H* 没有这样的句子。**【我的判断】强版本的造物主/RSI 假说不可检验。** 原因有一个结构性的：每一次为了贴合证据而加强它，都是在删掉它和 A 之间的可观察差别；强到极致，它在系统内部与 A 观测等价。这不是因为我们的仪器不够好，而是因为我们所有的观察都来自同一次运行的内部，而这个假说的构造方式就是让内部看起来一样。

那它是什么类型的主张？是【立场】：一种自然神论，换上了工程词汇。它不是无意义的，但证据推不动它；它多设了一个实体，没有多出一条预言。按照“解释要靠它禁止了什么”这个标准，它不做解释工作。

### 中国和佛教思想在这里说了什么

它们与这个问题相关的地方很窄，但正好落在上面那个结论上：都是对“要不要设一个造物主”明确表过态的立场。

《道德经》写的是一个生成万物却没有主人的秩序：“天地不仁，以萬物為芻狗”（第五章），“道法自然”（第二十五章），“生而不有，為而不恃，長而不宰。是謂玄德”（第五十一章）（[王弼本](https://zh.wikisource.org/wiki/道德經_%28王弼本%29)）。《庄子·齐物论》把你的问题几乎原样问了出来：“夫吹萬不同而使其自己也，咸其自取，怒者其誰邪？”（[齊物論](https://zh.wikisource.org/wiki/莊子/齊物論)）万窍各自作声，那个鼓动它们的是谁？郭象（卒于 312 年）的回答是没有谁：他否定“无”能生有，SEP 条目对他立场的概括是诉诸造物者应当被拒绝；万物是自发“自生”的，这就是他的“独化”说，对它们的“自然”不能再追问原因（[SEP, Neo-Daoism](https://plato.stanford.edu/entries/neo-daoism/)）。这就是下一小节那个弱版本，以形而上学的方式，在一千七百年前说过一遍。

佛教给的是另一种东西：一个判断这类问题的标准。《箭喻经》（[MN 63](https://www.accesstoinsight.org/tipitaka/mn/mn.063.than.html)）里，“世界是否永恒、是否有边”等问题被搁置，理由是它们“与目标无关”，中箭的人不该等查清射手是谁再拔箭。[AN 3.61](https://www.accesstoinsight.org/tipitaka/an/an03/an03.061.than.html) 直接批评“一切经验都由至上者的创造所致”这种见解，理由是它让人失去判断该做什么、不该做什么的依据。

【类比】这些文本与 H* 的关系断在：它们是立场和实践标准，不是证据，不能证明没有造物主。它们能提供的是一个问法：这个假说如果是真的，你周一做的事会有什么不同？如果答案是没有不同，除非有人声称自己知道那个算法是什么，那么它就属于被搁置的那一类问题。

### 不需要造物主的版本

【我的判断】有一个更弱的重述，可以辩护，而且比强版本有内容：

> 一个过程要表现得像 RSI loop，只需要三样东西：压得住噪声的记忆，带噪声的变异，以及独立于变异者的筛选。只要记忆里存得下“怎样搜索”本身，它就会开始改进改进者。没有谁需要想要这个结果，也没有哪个算法是替别人算的。

它每一条都可以对证。记忆要保真到什么程度，有 Eigen 的阈值。筛选必须独立，是你自己写的：“真正的自主进化，意味着系统有权修改自身，但由独立于系统的环境裁决修改的好坏。”改进改进者真的发生过，有应激诱变、重大转变、累积文化。回路的增益可以量，有 Kremer 和 Bloom 两个方向相反的数。

它也回答了“算法是什么”：没有一个预先存在的算法。目的和意义是在回路内部被造出来、被当作工具用的。你四月的话在这里原样成立：“‘为什么’是大脑的工具，不是宇宙的属性。”

它还修正了你四月的另一句。《进化的意义？》说进化“是特定条件下的数学必然”。对“有了复制子就有进化”这一步，可以这么说。对“进化必然长出智能、文化和 AI”这一步，目前没有依据，[Snyder-Beattie 等](https://pmc.ncbi.nlm.nih.gov/articles/PMC7997718/)对关键转变时间的分析反而指向侥幸。RSI loop 是这里发生了的事，没有被证明是必然发生的事。

### 你这一年是什么证据

**它显示了三件事。**

第一，确定性没有被丢掉，它换了位置。早期的 harness 把确定性放在步骤上：产物缺字段 parser 就拒绝，Case 没覆盖就不进下一阶段，十多万行。现在留下来的确定性都在裁决上：Test Case 作验收标准；“执行结果仍然要检查：另开一个 session，对照原始需求验收，没通过就回去修”；lesson 要在后续任务里证明管用才晋升。变异那一侧放开了，筛选这一侧一条没松。这正是你四月从碳基进化里读出来的结构，“设计和筛选，彻底解耦”，这一年你在工程里把它重新推导了一遍。它可以推广到 Sutton 举的那些例子，形状相同：写进系统的人类知识输给更强的通用方法。

第二，脚手架的价值是相对于内核的出错率而言的。你打的比方是三次交接各保留 90%，乘起来约 73%。链条越长、每步越不可靠，越值得在中间花钱纠错；每步可靠性上去了，脚手架自己的 bug 就成了主要的错误来源。这和数字电路逐级恢复信号是同一个算术【类比；断在：电路里每一级做什么是有规格的，agent 的每一步没有】。可以带走的规则是：harness 的厚度应当跟着“链长乘以每步出错率”走，每换一代模型就该重算一次。

第三，记忆层留下来了。“没有这一年积累下来的 SKILL 和工具，怎么可能仅用 2000 行代码就把端到端自动化测试跑起来？”被淘汰的是约束，没有被淘汰的是积累。

**它没有显示四件事。**

第一，这一年的跃迁来自 loop 外面。Opus 4.5、Astra 6、Fable 5.2 对 Autopilot 来说都是外生的。你的 RSI 回路本身还没有给出增益曲线：文章里有机制，有一条经过九个任务检验的 lesson（权限检查器那条规则），也有一个基线判断（“大概率还是 10 个小时左右”）。“RSI 才是未来”目前是一个有机制、有一个验证样本的赌注，不是量出来的结果。

第二，你的 loop 有造物主，是因为你造了它。从“我见过的 loop 都有人造”推到“这个 loop 也有人造”，是 Paley 从钟表到眼睛的那一步，Hume 的三条反驳原样适用。类比在这里把设计者偷带了进来。

第三，它只在一个验证很便宜的领域里成立。写代码有编译器、测试和设备上的实际结果做独立裁判。没有便宜的独立筛选的地方，这一年的经验不能给“放开约束”背书。

第四，你说的“螺旋上升”是真的，现在的 SKILL 不是年初的 SKILL。但它和“概率 → 确定 → 概率”不是同一条螺旋：后者按第一节的分析不是一条螺旋。你这一年重演的不是宇宙的弧线，而是一个更具体、也更可靠的东西：把约束从变异上拿走，留在筛选上。

## 推到这里还没有答案的问题

1. **回路增益怎么量。** 对 Autopilot，是同类任务第 n 次相对第 1 次的耗时和人工介入次数，现在只有基线。对文明，是 Kremer 和 Bloom 之间那个差：AI 能不能把研究投入变成算力，使增益重新大于 1。在这两个数出来之前，“RSI 让结果变得更好”是方向，不是事实。
2. **筛选能独立多久。** 进化里环境是冷的，不认识突变。当做变异的模型和做裁决的模型出自同一个谱系时，独立性靠什么保证？你在《为什么自然界从不复制最优》里把这叫“隐性同质化”，那里问的是 lineage，这里问的是裁判。
3. **从痕迹里能恢复出多少生成规律。** Othello 和轨道力学为什么结果相反？决定因素是数据的覆盖、任务的结构，还是模型的归纳偏置？这决定“第二种观察者”能走多远。
4. **智能是必然还是侥幸。** 只有一个以我们存在为条件的样本。能改变判断的观察是：独立起源的生命或技术痕迹，或者实验室里的开放式进化能可重复地长出学习者。
5. **H* 能不能被说得更具体。** 只要有人肯把“那个算法”写出来，写到它禁止某些观察的程度，它就从立场变成假说。在那之前，它是不可知的，原因在上面。
6. **“行为不可保证”能压到多低。** 第一节的结论是，痛点不是随机性，是没有规格。那么它该用更便宜的独立验证去压，而不是用更多的约束。验证能便宜到什么程度，是工程上最值得知道的数。

## 还可以往哪里走

以下只是建议，三个方向各自要守住一个论断。

**1. 确定性没有消失，它换了位置。** 要辩护的论断：从 harness 到 RSI，是确定性从约束步骤迁移到裁决结果，等价于把变异和筛选解耦。要拿你仓库里的东西来证：哪些检查被删了，哪些活了下来，活下来的是不是都在筛选一侧；有没有反例，即某条步骤约束至今删不掉。这篇离你的材料最近，也最容易被证伪。

**2. LLM 没有回到概率世界。** 要辩护的论断：三个阶段的“概率”是三个意思，LLM 是工程确定性的产物；变的是问题域，从写得出规格的任务到只能归纳的任务。要守住的难点是读者的反驳“管它哪种概率，反正不能保证”，回应是温度为 0 仍然会错，以及 Shannon 1948 和 Turing 1950 里两条路同时出生的事实。这篇会修正你《Harness Engineering：在混沌中建立秩序》和《从编译器到 LLM：软件分层的轮回》里“确定性/概率性”的用法，需要交代是什么让你改了说法。

**3. 怒者其谁：不需要造物主的 RSI。** 要辩护的论断：记忆、变异、独立筛选三样东西凑齐，过程自己就表现为 RSI loop；造物主版本在内部观测上与它等价，因此是立场。要守住两处：一是与你四月“进化没有目的”系列的关系，说明是这一年当了 loop 的设计者才让你重新问这个问题，以及签名论证为什么驳不倒只设计 loop 的造物主；二是老实处理增益证据，Bloom 那个数不利于“必然加速”，不能只引 Kremer。

## Sources

exploration.md 依赖的全部来源。每一条都是 2026-12-06 取回并读过的；“取自”一栏写的是我从它那里拿走的那一个论断。作者栏写“未取到”的，是页面截断处没有显示作者行，我没有凭记忆补。最后一节列出没能读到、因此没有引用的来源。

### 物理：概率与决定论

| # | 标题 | 作者 | 年份 | URL | 取自它的论断 |
|---|---|---|---|---|---|
| 1 | Causal Determinism (Stanford Encyclopedia of Philosophy) | Carl Hoefer | 2003，2023 修订 | https://plato.stanford.edu/entries/determinism-causal/ | 量子力学是否非决定论取决于诠释；对决定论在我们的世界是否为真没有共识 |
| 2 | Philosophical Issues in Quantum Theory (SEP) | Wayne Myrvold | 2016，2022 修订 | https://plato.stanford.edu/entries/qt-issues/ | 概率内建于标准表述；坍缩理论是随机的，Bohm 有确定轨迹，Everett 保留幺正演化；标准表述没有精确说明坍缩何时适用，系于意识的版本只是一支 |
| 3 | Bell's Theorem (SEP) | 未取到 | 2004，2024 修订 | https://plato.stanford.edu/entries/bell-theorem/ | Bell 定理排除满足定域（可因子化）条件的理论；2015 年三组实验堵上漏洞；de Broglie–Bohm 理论违反参数独立性但不允许超光速通信 |
| 4 | Chaos (SEP) | 未取到 | 2008，2024 修订 | https://plato.stanford.edu/entries/chaos/ | 混沌行为总是确定性的；把决定论等同于可预测性是混淆本体性质与认识性质 |
| 5 | Physical limits of inference | David H. Wolpert | 2008（Physica D 237） | https://arxiv.org/abs/0708.1362 | 推断装置的不可能性结果与具体物理定律无关；在有限意义上 Laplace 对经典非混沌宇宙的断言是错的 |

### 计算与信息

| # | 标题 | 作者 | 年份 | URL | 取自它的论断 |
|---|---|---|---|---|---|
| 6 | A Mathematical Theory of Communication（BSTJ 27，OCR 文本） | Claude E. Shannon | 1948 | https://archive.org/stream/bstj27-3-379/bstj27-3-379_djvu.txt | 同一篇论文里既有把英文当随机过程的逐阶近似（第 2、3 节），又有有噪信道编码定理（第 13 节定理 11） |
| 7 | Computing Machinery and Intelligence (Mind LIX 236) | A. M. Turing | 1950 | https://academic.oup.com/mind/article/LIX/236/433/986238 | 离散状态机可预测，“让人想起 Laplace”；儿童机器与进化的逐项对应；学习机器里宜含随机元素 |
| 8 | L02: The Digital Abstraction（MIT 6.004 Computation Structures 讲义） | Chris Terman | 2015–2017 | https://computationstructures.org/lectures/digital/digital.html | 数字抽象靠电压区间和噪声容限在误差累积之前恢复信号；模拟系统误差逐级累积 |
| 9 | DRAM Errors in the Wild: A Large-Scale Field Study (SIGMETRICS) | Bianca Schroeder, Eduardo Pinheiro, Wolf-Dietrich Weber | 2009 | https://research.google/pubs/dram-errors-in-the-wild-a-large-scale-field-study/ | 大规模服务器机群 2.5 年实测，每年超过 8% 的 DIMM 出错 |
| 10 | Site Reliability Engineering，第 3 章 Embracing Risk | Marc Alvidrez（Google SRE Book） | 2017 | https://sre.google/sre-book/embracing-risk/ | “100% 大概从来不是正确的可靠性目标”；可用性按 9 的个数和 error budget 管理 |
| 11 | The Bitter Lesson | Rich Sutton | 2019 | http://www.incompleteideas.net/IncIdeas/BitterLesson.html | 能利用算力的通用方法（搜索与学习）长期胜出，根本原因是算力成本持续下降 |
| 12 | Quantum Computing (SEP) | 未取到 | 2006，2024 修订 | https://plato.stanford.edu/entries/qt-quantcomp/ | Feynman 猜想经典计算机模拟量子系统只能是低效的（转述，原文未读到） |
| 13 | Computational capacity of the universe (PRL 88) | Seth Lloyd | 2002 | https://arxiv.org/abs/quant-ph/0110141 | 宇宙迄今最多在 10⁹⁰ 个比特上做过 10¹²⁰ 次运算 |
| 14 | A New Kind of Science，p. 739（Computational Irreducibility） | Stephen Wolfram | 2002 | https://www.wolframscience.com/nks/p739--computational-irreducibility/ | 计算不可约：除了几乎同样多步地算一遍，没有办法预测系统行为 |

### 机器学习：语言模型与世界模型

| # | 标题 | 作者 | 年份 | URL | 取自它的论断 |
|---|---|---|---|---|---|
| 15 | A Neural Probabilistic Language Model (JMLR 3) | Yoshua Bengio, Réjean Ducharme, Pascal Vincent, Christian Jauvin | 2003 | https://www.jmlr.org/papers/v3/bengio03a.html | 统计语言建模的目标是学习词序列的联合概率函数 |
| 16 | Non-Determinism of "Deterministic" LLM Settings | Berk Atil 等 | 2024 | https://arxiv.org/abs/2408.04667 | 配置为确定的 LLM，各次运行之间准确率最多相差 15% |
| 17 | Language Modeling Is Compression | Grégoire Delétang 等 | 2023 | https://arxiv.org/abs/2309.10668 | 预测与压缩等价；主要在文本上训练的 Chinchilla 70B 压缩图像和音频胜过 PNG、FLAC |
| 18 | Climbing towards NLU: On Meaning, Form, and Understanding in the Age of Data (ACL) | Emily M. Bender, Alexander Koller | 2020 | https://aclanthology.org/2020.acl-main.463/ | 只在形式上训练的系统先验地无法学到意义 |
| 19 | Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task (ICLR 2023) | Kenneth Li 等 | 2022 | https://arxiv.org/abs/2210.13382 | 只看棋谱的 Othello-GPT 内部出现棋盘状态的非线性表征，可干预 |
| 20 | Language Models Represent Space and Time | Wes Gurnee, Max Tegmark | 2023 | https://arxiv.org/abs/2310.02207 | LLM 学到空间和时间的线性表征 |
| 21 | Evaluating the World Model Implicit in a Generative Model | Keyon Vafa, Justin Y. Chen, Ashesh Rambachan, Jon Kleinberg, Sendhil Mullainathan | 2024 | https://arxiv.org/abs/2406.03689 | 生成模型隐含的世界模型远不如看上去连贯，稍有不同的任务会失败 |
| 22 | What Has a Foundation Model Found? Using Inductive Bias to Probe for World Models (ICML 2025) | Keyon Vafa, Peter G. Chang, Ashesh Rambachan, Sendhil Mullainathan | 2025 | https://arxiv.org/abs/2507.06952 | 在轨道数据上训练的模型改做新物理任务时无法应用牛顿力学，学到的是不能泛化的启发式 |
| 23 | How Far is Video Generation from World Model: A Physical Law Perspective | Bingyi Kang 等 | 2024 | https://arxiv.org/abs/2411.02385 | 视频生成模型分布内完美、分布外失败，泛化是按案例的，光靠规模不足以发现物理定律 |
| 24 | The Platonic Representation Hypothesis | Minyoung Huh, Brian Cheung, Tongzhou Wang, Phillip Isola | 2024 | https://arxiv.org/abs/2405.07987 | 假说：不同模型的表征正在收敛到同一个关于现实的统计模型 |
| 25 | GraphCast: Learning skillful medium-range global weather forecasting | Remi Lam 等 | 2022 | https://arxiv.org/abs/2212.12794 | 从再分析数据训练，一分钟内出 10 天预报，在 1380 个验证目标的 90% 上优于最准确的业务确定性系统 |
| 26 | Highly accurate protein structure prediction with AlphaFold (Nature 596) | John Jumper 等，末位作者 Demis Hassabis | 2021 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8371605/ | 无相似已知结构时也达到原子级精度；用 PDB 结构训练 |
| 27 | The free energy principle made simpler but not too simple | Karl Friston 等 | 2022（2023 修订） | https://arxiv.org/abs/2201.06387 | 自由能原理是对自组织的规范性解释，用最优贝叶斯设计和决策来表述 |

### 生物、文化与增长

| # | 标题 | 作者 | 年份 | URL | 取自它的论断 |
|---|---|---|---|---|---|
| 28 | DNA replication fidelity in Escherichia coli: a multi-DNA polymerase affair (FEMS Microbiol Rev 36) | Iwona J. Fijalkowska, Roel M. Schaaper, Piotr Jonczyk | 2012 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3391330/ | 复制错误率约 10⁻¹⁰/碱基/轮，由插入 10⁻⁵、校对 10⁻²、错配修复 10⁻³ 三级得到 |
| 29 | Error catastrophe and antiviral strategy (PNAS 99) | Manfred Eigen | 2002 | https://pmc.ncbi.nlm.nih.gov/articles/PMC129678/ | 误差阈值：超过它，对原野生型的记忆完全丧失；阈值由序列长度和选择优势决定 |
| 30 | Evolvability (ECCC TR06-120) | Leslie G. Valiant | 2006 | https://eccc.weizmann.ac.il/report/2006/120/ | 把进化接到计算学习理论，给出可进化性的定量定义；有些机制类可进化、有些不可 |
| 31 | Mutation as a Stress Response and the Regulation of Evolvability (Crit Rev Biochem Mol Biol 42) | Rodrigo S. Galhardo, P. J. Hastings, Susan M. Rosenberg | 2007 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3319127/ | 应激反应（SOS、RpoS）在时间上调节诱变；突变仍随机、不定向 |
| 32 | Toward major evolutionary transitions theory 2.0 (PNAS 112) | Eörs Szathmáry | 2015 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4547294/ | 重大转变涉及信息储存和传递方式的改变；清单止于有自然语言的人类社会 |
| 33 | What is cumulative cultural evolution? (Proc R Soc B 285) | Alex Mesoudi, Alex Thornton | 2018 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6015846/ | 累积文化进化的四条核心判据与棘轮效应 |
| 34 | Evolutionary Epistemology (SEP) | Michael Bradie, William Harms | 2001，2020 修订 | https://plato.stanford.edu/entries/epistemology-evolutionary/ | Popper 的猜想与反驳是选择论解释；这类模型是否成立是经验问题 |
| 35 | Population Growth and Technological Change: One Million B.C. to 1990 (QJE 108)，摘要页 | Michael Kremer | 1993 | https://ideas.repec.org/a/oup/qjecon/v108y1993i3p681-716..html | 历史上大部分时间人口增长率与人口规模成正比；无技术接触的社会中初始人口多者技术进步更快 |
| 36 | Are Ideas Getting Harder to Find? (AER 110) | Nicholas Bloom, Charles I. Jones, John Van Reenen, Michael Webb | 2020 | https://www.aeaweb.org/articles?id=10.1257/aer.20180338 | 研究投入大增而研究生产率急降；维持 Moore 定律所需研究人员是 1970 年代初的 18 倍以上 |
| 37 | The Timing of Evolutionary Transitions Suggests Intelligent Life Is Rare (Astrobiology 21) | Andrew E. Snyder-Beattie, Anders Sandberg, K. Eric Drexler, Michael B. Bonsall | 2021 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7997718/ | 关键转变的期望时间很可能超过地球寿命，支持 Carter 关于智能生命罕见的论证 |
| 38 | Statistical Physics of Self-Replication | Jeremy L. England | 2012 | https://arxiv.org/abs/1209.1179 | 自复制必然由熵产生驱动；推出产热下界 |
| 39 | Abandoning Objectives: Evolution through the Search for Novelty Alone (Evolutionary Computation 19)，书目摘要页 | Joel Lehman, Kenneth O. Stanley | 2011 | https://gpbib.cs.ucl.ac.uk/gp-html/Lehman_2011_EC.html | 目标函数可能因欺骗性阻止目标被达到；忽略目标的 novelty search 在迷宫和双足行走上显著胜出 |
| 40 | Why Greatness Cannot Be Planned: The Myth of the Objective，书目记录 | Kenneth O. Stanley, Joel Lehman | 2015 | https://stars.library.ucf.edu/scopus2015/1281 | 该书作者即 novelty search 的两位作者 |

### RSI

| # | 标题 | 作者 | 年份 | URL | 取自它的论断 |
|---|---|---|---|---|---|
| 41 | Goedel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements | Juergen Schmidhuber | 2003 | https://arxiv.org/abs/cs/0309048 | 严格 RSI 的理论形态：找到证明说明改写有用，就改写自己代码的任何部分 |
| 42 | Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents | Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, Jeff Clune | 2025 | https://arxiv.org/abs/2505.22954 | 证明在实践中不可能，改为自改代码加经验验证加档案；SWE-bench 20.0% 升到 50.0% |

### 造物主、目的论、模拟与宇宙学

| # | 标题 | 作者 | 年份 | URL | 取自它的论断 |
|---|---|---|---|---|---|
| 43 | Teleological Notions in Biology (SEP) | Colin Allen, Jacob Neal | 2026 修订 | https://plato.stanford.edu/entries/teleology-biology/ | teleonomy；Darwin 解释适应无需诉诸造物主 |
| 44 | Teleological Arguments for God's Existence (SEP) | Del Ratzsch, Jeffrey Koperski | 2005，2023 修订 | https://plato.stanford.edu/entries/teleological-arguments/ | Paley 的钟表论证；Hume 的反驳（类比弱、回归、唯一样本）；Darwin 之后设计论把设计推到更靠前的解释层 |
| 45 | Fine-Tuning (SEP) | 未取到 | 2017，2026 修订 | https://plato.stanford.edu/entries/fine-tuning/ | 对微调的三种回应（设计、多重宇宙、原始巧合）；Carter 的弱人择原理 |
| 46 | Are You Living in a Computer Simulation? (Philosophical Quarterly 53) | Nick Bostrom | 2003 | https://simulation-argument.com/simulation | 三选一的论证结构；Bostrom 没有断言我们在模拟里，主张把信念大致平分 |
| 47 | Computation in Physical Systems (SEP)，3.4 节 | 未取到 | 2025 修订 | https://plato.stanford.edu/entries/computation-physicalsystems/ | 数字物理的谱系（Zuse、Fredkin、Wheeler、Lloyd）；“几乎没有正面证据” |
| 48 | Book Review: 'A New Kind of Science' | Scott Aaronson | 2002 | https://arxiv.org/abs/quant-ph/0206089 | Wolfram 的确定性“长程线”模型不能同时与狭义相对论和 Bell 不等式违反相容 |
| 49 | The world as a neural network (Entropy 22) | Vitaly Vanchurin | 2020 | https://arxiv.org/abs/2008.01540 | 推测：整个宇宙在最基本层面是一个神经网络 |
| 50 | The Autodidactic Universe | Stephon Alexander, William J. Cunningham, Jaron Lanier, Lee Smolin, Stefan Stanojevic, Michael W. Toomey, Dave Wecker | 2021 | https://arxiv.org/abs/2104.03902 | 推测：宇宙学习自己的物理定律 |
| 51 | The status of cosmological natural selection（ar5iv 全文） | Lee Smolin | 2006 | https://ar5iv.labs.arxiv.org/html/hep-th/0612185 | 宇宙自然选择的定义；预言中子星质量上限约 1.6 个太阳质量，超出者为“危险情形” |
| 52 | Shapiro delay measurement of a two solar mass neutron star (Nature 467) | Paul Demorest, Tim Pennucci, Scott Ransom, Mallory Roberts, Jason Hessels | 2010 | https://arxiv.org/abs/1010.5788 | PSR J1614-2230 质量 1.97 ± 0.04 个太阳质量 |
| 53 | Relativistic Shapiro delay measurements of an extremely massive millisecond pulsar (Nature Astronomy) | H. Thankful Cromartie 等 | 2019 | https://arxiv.org/abs/1904.06759 | PSR J0740+6620 质量 2.14 个太阳质量 |
| 54 | Possible Implications of the Quantum Theory of Gravity（ar5iv 全文） | Louis Crane | 1994 | https://ar5iv.labs.arxiv.org/html/hep-th/9402104 | 猜想：成功的工业文明最终会制造黑洞；meduso-anthropic principle |
| 55 | The Future of Scientific Simulations: from Artificial Life to Artificial Cosmogenesis | Clement Vidal | 2008 | https://arxiv.org/abs/0803.1087 | 对整个宇宙的模拟会是未来科学活动的结果；cosmological artificial selection |
| 56 | Life, The Universe, and Nothing: Life and Death in an Ever-Expanding Universe (ApJ 531) | Lawrence M. Krauss, Glenn D. Starkman | 2000 | https://arxiv.org/abs/astro-ph/9902189 | 永远膨胀的宇宙里，任何文明能回收的总信息量有限 |
| 57 | Constraints on the Universe as a Numerical Simulation | Silas R. Beane, Zohreh Davoudi, Martin J. Savage | 2012 | https://arxiv.org/abs/1210.1847 | 格点模拟假说的可观测后果；宇宙线能谱截断给出格距倒数下限约 10¹¹ GeV |
| 58 | Testing Einstein's special relativity with Fermi's short hard gamma-ray burst GRB090510 (Nature 462) | Fermi GBM/LAT Collaborations | 2009 | https://arxiv.org/abs/0908.1832 | 光速随能量线性变化对应的量子引力质量标度被推到显著高于 Planck 质量 |

### 中国与佛教文本

| # | 标题 | 作者 | 年份 | URL | 取自它的论断 |
|---|---|---|---|---|---|
| 59 | 道德經（王弼本），维基文库 | 传为老子 | 先秦 | https://zh.wikisource.org/wiki/道德經_%28王弼本%29 | 第五、二十五、五十一章原文 |
| 60 | 莊子·齊物論，维基文库 | 传为庄周 | 先秦 | https://zh.wikisource.org/wiki/莊子/齊物論 | “夫吹萬不同而使其自己也，咸其自取，怒者其誰邪”原文 |
| 61 | Neo-Daoism (SEP) | 未取到 | 2009，2019 修订 | https://plato.stanford.edu/entries/neo-daoism/ | 郭象（卒于 312 年）否定“无”生有和造物者，主张万物自生、独化 |
| 62 | Cula-Malunkyovada Sutta（MN 63） | Thanissaro Bhikkhu 英译 | 1998 | https://www.accesstoinsight.org/tipitaka/mn/mn.063.than.html | 世界是否永恒、有边等问题被搁置，因为与目标无关；箭喻 |
| 63 | Tittha Sutta（AN 3.61） | Thanissaro Bhikkhu 英译 | 1997 | https://www.accesstoinsight.org/tipitaka/an/an03/an03.061.than.html | 批评“一切经验由至上者的创造所致”，因其使人失去行动依据 |

### Johnson 的文章（仓库内，只读）

引文均照录自 `source/_posts/` 下的中文原文：the-bitter-lesson-of-agentic-engineering、llm-is-a-function、harness-engineering-order-from-chaos、paradox-of-autonomous-evolution、ceiling-of-silicon-evolution、the-meaning-of-evolution、one-eval-function-3-8-billion-years、time-does-not-exist、humans-trilobites-on-context-chain、notes-of-a-creator、what-blocks-human-evolution、why-nature-never-clones-its-best、where-the-heart-leads-the-truth-follows。另读过但未引用原句的：the-middle-way-of-evolution、when-claude-starts-to-awaken、the-compounding-ai-thesis、from-compiler-to-llm。

### 没能读到、因此没有引用的

- von Neumann 1956, *Probabilistic Logics and the Synthesis of Reliable Organisms from Unreliable Components*：只取回 PDF 二进制，无法读出文字。memo 里“从不可靠部件得到可靠计算”只靠 Shannon 和 MIT 讲义支撑。
- Feynman 1982, *Simulating Physics with Computers*：原文同样只有 PDF；猜想取自 SEP 的转述，并在 memo 中注明。
- Lorenz 1963, *Deterministic Nonperiodic Flow*：AMS 页面 403；混沌部分只引 SEP。
- I. J. Good 1965, *Speculations Concerning the First Ultraintelligent Machine*：可读副本 404；严格 RSI 改用 Schmidhuber 和 DGM 说明。
- Teilhard de Chardin 与 Tipler 的 Omega 点：Britannica 403，Tipler 的 arXiv 摘要不含 Omega 点内容；memo 中只点名，不转述细节。
- Jumper 等 2021 与 Shanahan 等 2023 的 Nature 页面、Szathmáry 2015 的 PNAS 页面、Mesoudi 与 Thornton 2018 的 Royal Society 页面、Lehman 与 Stanley 2011 的 MIT Press 页面：均被登录或 403 挡住，改读 PMC、书目摘要页的副本（见上表）；Shanahan 一文最终未用。
- ctext.org、suttacentral.net：拒绝自动抓取或需要浏览器，改用维基文库和 Access to Insight 的同一文本。
