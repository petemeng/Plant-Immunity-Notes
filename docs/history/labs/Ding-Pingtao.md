# 丁平涛课题组研究脉络：从系统免疫代谢、双层受体协同到免疫调控网络解码

## 身份与研究主线

丁平涛（Pingtao Ding）长期围绕植物先天免疫信号整合、染色质与转录调控网络及系统获得性抗性（SAR）开展研究。荷兰莱顿大学生物研究所（Institute of Biology Leiden, Leiden University）[官方主页](https://www.universiteitleiden.nl/en/staffmembers/pingtao-ding)与[课题组主页（The Ding Lab）](https://thedinglab.com/)（[ORCID: 0000-0002-3535-6053](https://orcid.org/0000-0002-3535-6053)）列其为分子植物生物学终身轨助理教授及植物免疫系统生物学方向负责人，此前他曾于加拿大不列颠哥伦比亚大学（UBC）开展博士研究，并于英国塞恩斯伯里实验室（The Sainsbury Laboratory, TSL）从事博士后研究。

本篇沿 2010—2025 年的公开研究证据链，追踪一条贯穿代谢、受体与基因组调控的研究主线：**局部病原识别怎样合成系统抗性所需的代谢信使，细胞表面与胞内两套识别系统怎样协同放大防御输出，植物又如何在基因组调控网络层面拆分“抗病预激”与“生长代价”？**

阅读并检索相关文献时需严格区分研究阶段与作者署名边界：① 2010—2016 年围绕 `SARD1/CBP60g`、异源三聚体 G 蛋白与哌啶酸合成酶 `SARD4` 的工作完成于 UBC 求学阶段（与张跃林、李昕及德国哥廷根大学 Ivo Feussner 等团队合作）；② 2020—2022 年关于化学诱导胞内效应子系统、`PTI–ETI` 双向增效及染色质可及性景观的研究完成于英国塞恩斯伯里实验室 Jonathan D. G. Jones 团队（与 Bruno Pok Man Ngou、Hee-Kyung Ahn、Toshiyuki Sakai 等共同完成）；③ 2021 年起在莱顿大学建立独立课题组后，重点转向效应子触发免疫（ETI）的模块化调控机制与作物免疫基因调控网络。此外，植物免疫文献中常同时出现缩写相近的 **`Ding P`（丁平涛，Pingtao Ding）** 与 **`Ding Y`（丁瑜利，Yuli Ding）**——例如 2016 年 *SARD4* 论文由两人共同署名（丁平涛为第一作者）[3]，而 2018 年关于 `NPR1` 与 `NPR3/NPR4` 反向转录调控的 *Cell* 论文则由 Yuli Ding 担任第一作者，检索归属时须核对作者全名与 ORCID 标识。

!!! info "阅读前先分清：概念与证据坐标"
    **1. 代谢合成路径中的“遗传必需”与“酶促催化步骤”属于不同证据层次。** 发现某一突变体丧失系统获得性抗性（SAR）且缺乏某种代谢物，仅证明该基因对代谢物积累具有遗传必要性；唯有将重组蛋白体外酶促底物转化、体内中间体积累偏移以及外源化学回补实验相互印证，才能将该基因精确定位为生物合成途径中的特定催化酶（如 `SARD4`），而非上游转录调控因子或跨膜转运蛋白。

    **2. 天然病原接种与化学遗传学解耦回答不同的系统问题。** 活体细菌同时携带胞外分子模式（PAMPs）与经 III 型分泌系统注入的胞内效应子（effectors），天然侵染必然同时触发细胞表面模式触发免疫（PTI）与胞内效应子触发免疫（ETI）。利用雌二醇（`E2`）诱导植物细胞内单独表达单一效应子，是一种人为控制输入变量的还原论设计：其核心价值在于检验“无表面输入时单独激活胞内受体能做什么、不能做什么”，但所得结论仍需回到活体病原接种与受体缺失突变体中检验生理相关性。

    **3. 染色质可及性升高不自动等同于基因转录激活或抗病表型达成。** `ATAC-seq` 检测到的开放染色质区域（`ACR`）表明局部核小体排斥使顺式调控元件暴露，但这仅构成了转录因子结合的许可条件；下游究竟启动免疫预激还是引发持续生长抑制，还取决于转录因子组合、激素反馈回路与信号持续时间。

## 关键年表

| 年份 | 研究阶段与合作背景 | 核心认识推进 | 代表文献 |
|---|---|---|---|
| **2010–2013** | UBC 求学阶段（张跃林、李昕等合作） | 参与确立 `SARD1/CBP60g` 对水杨酸与 SAR 的转录控制，解析异源三聚体 G 蛋白在多类表面受体激酶下游的汇聚作用 | [Zhang 等, 2010](https://doi.org/10.1073/pnas.1005225107) [1]；[Liu 等, 2013](https://doi.org/10.1104/pp.112.212423) [2] |
| **2016** | UBC 与哥廷根大学跨团队合作 | 鉴定并生化表征脱水哌啶酸还原酶 **SARD4**，打通赖氨酸衍生系统免疫代谢物哌啶酸（`Pip`）的体内合成步骤 | [Ding 等, 2016](https://doi.org/10.1105/tpc.16.00486) [3] |
| **2020** | TSL 博士后阶段（Jones 团队） | 建立靶向捕获时间序列免疫转录组方法（`Cap-RNA-seq`），并验证无外源 PAMP 干扰的雌二醇诱导型胞内 `AvrRps4` 表达体系 | [Ding 等, 2020](https://doi.org/10.1111/pbi.13327) [4]；[Ngou 等, 2020](https://doi.org/10.1093/jxb/erz571) [5] |
| **2021** | TSL 博士后阶段（Ngou, Ahn, Ding & Jones） | 揭示细胞表面受体与胞内受体通过“翻译后磷酸化激活 ＋ 信号组分转录翻译补给”实现**双向增效（Mutual potentiation）** | [Ngou 等, 2021](https://doi.org/10.1038/s41586-021-03315-7) [7] |
| **2021** | TSL 与跨机构合作（Ding & Jones 共同通讯） | 联合 `FANS-ATAC-seq` 与 `RNA-seq` 证明表面与胞内免疫受体重塑高度重叠的防御基因开放染色质景观 | [Ding 等, 2021](https://doi.org/10.1093/jxb/erab373) [6] |
| **2022–2025** | 莱顿大学独立课题组及跨机构合作 | 系统梳理抗病基因研究三十年整合网络；拆解 ETI 介导**免疫预激与生长抑制**的可分离分子模块及作物基因调控网络 | [Ngou, Ding & Jones, 2022](https://doi.org/10.1093/plcell/koac041) [8]；[Chhillar 等, 2025](https://doi.org/10.1016/j.celrep.2025.115394) [9]；[Leong 等, 2025](https://doi.org/10.1038/s41587-025-02727-4) [10] |

---

## 第一阶段：从表面激酶汇聚节点到系统抗性代谢物合成（2010—2016）

在 UBC 求学期间，丁平涛早期参与了两类连接上游识别与下游输出的研究：一方面参与解析植物特异转录因子 `SARD1` 与 `CBP60g` 如何调控水杨酸生物合成与系统获得性抗性[1]；另一方面参与揭示异源三聚体 G 蛋白亚基（`AGB1`、`AGG1/AGG2`）作为 `FLS2`、`EFR` 与 `CERK1` 等多个质膜类受体激酶共享的下游信号汇聚点，证实在缺乏单一激酶失活的条件下，外周膜关联信号模块可协调多源微生物模式输入[2]。

随后，研究焦点集中到系统获得性抗性（SAR）中一个长期悬而未决的生物化学缺口。当时学界已知氨基转移酶 `ALD1` 对非水杨酸分支的系统免疫信号和环状亚氨酸**哌啶酸（Pipecolic acid, `Pip`）**积累必不可少，但从 L-赖氨酸经 `ALD1` 转氨生成的环状亚胺中间体究竟由哪一个酶还原生成 `Pip`，在植物体内尚未得到完整界定。2016 年，丁平涛与哥廷根大学 Dmitrij Rekhter、Ivo Feussner 团队及 UBC 张跃林、李昕、Reinhard Jetter 团队合作，通过反向遗传筛选与代谢轮廓分析锁定了叶绿体定位的还原酶基因 ***SARD4***（*SYSTEMIC ACQUIRED RESISTANCE DEFICIENT 4*）[3]。该阶段训练了将“突变体抗病表型—体内代谢中间体定性定量—体外重组酶促动力学”三者严密咬合的求证范式，也为两年后学界进一步发现 `FMO1` 将 `Pip` 羟化生成活性移动信使 `NHP` 奠定了前体通路基础（参见 [ALD1与FMO1 研究史](../genes/ALD1-FMO1.md) 与教材 [Ch08](../../part3-胞内识别与全株协调/ch08-系统免疫与防御预激.md)）。

## 第二阶段：时间分辨率升级与双层免疫受体的化学遗传学解耦（2017—2021）

进入英国塞恩斯伯里实验室 Jonathan D. G. Jones 课题组后，核心科学问题转向：**既然植物同时拥有细胞表面 PRR 与胞内 NLR 两套识别受体，二者在分子网络层面究竟各自独立执行防御，还是彼此依赖？**

要严谨回答这一问题，首先面临两项方法学障碍：其一，全基因组常规转录组测序成本限制了密集时间点与多突变体组合采样；其二，活菌接种必然混杂表面 PAMP 刺激与胞内效应子输入。2020 年发表的两项方法学与机制工作分别针对这两处瓶颈建立了工具：
- **高分辨率靶向免疫转录捕获（`Cap-RNA-seq`）**：Ding 等设计针对核心免疫与激素调控基因集的序列捕获探针面板，在大幅降低测序深度的前提下实现了密集时间序列的精确表达谱追踪，揭示不同免疫输入在动力学斜率与峰值窗口上的精细分化[4]。
- **无外源 PAMP 背景的胞内效应子诱导表达体系**：Ngou、Ahn、Ding 等将细菌效应子 *AvrRps4* 置于雌二醇（`E2`）诱导型启动子控制下整合入拟南芥（`SETI_WT`），证实单独在植物细胞内部诱导 `AvrRps4` 表达即可激活核内成对受体 `RRS1-S/RPS4` 介导的转录重编程并限制细菌增殖，同时发现单独激活该 TNL 通路并不引发传统认为必然伴随的快速强超敏坏死[5]。

这一看似“反常”的观察直接催生了 2021 年发表于 *Nature* 的代表性突破（Ngou, Ahn, Ding & Jones, 2021）[7]：当把单独表面刺激（`PTI alone`）、单独胞内诱导（`ETI alone`）与两者联合输入（`PTI + ETI`）置于同一实验矩阵下定量比较时，发现单独激活胞内 ETI 虽能大量上调 `BIK1`、`RBOHD`、`BAK1` 等表面免疫组分的转录本与稳态蛋白丰度，却因缺乏细胞表面受体启动的磷酸化开关而无法驱动质外体活性氧爆发；唯有两套受体同时在场，才能闭合“表面通路提供翻译后激活、胞内通路提供信号蛋白补给”的双向增效回路（详见教材 [Ch02](../../part1-病理舞台与免疫骨架/ch02-PTI与ETI协同网络.md)）。

## 第三阶段：从双层受体转录汇合深入染色质开放景观（2021）

既然单独激活表面 PTI、单独激活胞内 ETI 以及二者协同激活均能诱导高度重叠的免疫基因集，紧接而来的基因组学追问是：**两类空间位置截然不同的受体，是通过各自独立的增强子元件调控同一批基因，还是在细胞核染色质层面汇聚于相同的顺式调控开关？**

2021 年底，Ding、Sakai、Shrestha 等与 Jones 合作在 *Journal of Experimental Botany* 发表了结合流式荧光激活细胞核分选染色质可及性测序（`FANS-ATAC-seq`）与 `RNA-seq` 的系统研究[6]。通过纯化叶片细胞核排除叶绿体裸露基因组干扰，该工作绘制了表面受体激活与不同胞内 NLR（`RPS4/RRS1` 及 `RPS2`）激活下的全基因组可及染色质区域（`ACRs`）图谱，证实两层免疫系统在防御基因近端启动子与远端调控区诱导高度一致的染色质开放事件，且开放峰内集中富集 `WRKY`、`CAMTA` 与 `SARD1/CBP60g` 家族识别基序（方法学原理见教材 [Ch22 22.6 节](../../part7-实验逻辑与研究技术/ch22-表达定位与转录调控研究技术.md)）。2022 年，Ngou、Ding 与 Jones 进一步将过去三十年抗病受体结构与信号网络成果系统整合，提出了涵盖四类识别受体与核心汇聚节点的统一免疫网络模型[8]。

## 第四阶段：独立课题组对“免疫预激 vs 生长抑制”模块化拆解与调控网络重构（2021—2025）

2021 年在荷兰莱顿大学生物研究所建立独立实验室后，丁平涛团队承接前期化学遗传学与系统基因组学积累，切入抗病育种转化中最核心的生理权衡难题：**持续或高强度的胞内 ETI 激活固然能赋予植物强效抗性与防御预激，却往往伴随严重的植株矮化与生物量损失；“抗病增效”与“生长抑制”究竟是同一线性通路不可分割的一体两面，还是由下游可解耦的不同基因调控模块分别执行？**

2025 年，莱顿大学团队与合作者（Chhillar, Nguyen, Yeh, Jones & Ding, 2025）在 *Cell Reports* 利用可调控剂量的胞内效应子诱导体系结合转录组与遗传学分析，证明 ETI 介导的免疫预激（immune priming）与生长发育抑制具有**模块化可分离特征（modular mechanisms）**[9]：低剂量或脉冲式胞内受体激活足以建立核心防御模块的预激戒备状态，而持续高强度激活则额外调动特定的激素失衡与细胞周期/光合抑制子模块导致生长受阻。同年，课题组在 *Nature Biotechnology* 发表系统评述（Leong 等, 2025），提出结合单细胞与空间多组学、顺式调控元件高精度绘谱（如 `DAP-seq` 与 `snATAC-seq`）以及计算动态建模解码植物免疫基因调控网络（GRNs），以顺式元件精准编辑替代粗放的组成型过表达，从而在不牺牲作物产量的前提下提升广谱抗逆韧性[10]。

---

## 关键论文精读：竞争假说、对照设计与推论边界

### 深读一：2016 年 *SARD4* 研究如何确立哌啶酸合成酶功能并界定旁路活性？

在 Ding 等（2016）开展研究时，已知赖氨酸转氨酶突变体 `*ald1*` 完全丧失感染诱导的哌啶酸（`Pip`）积累与全株 SAR。当筛选获得同样表现 SAR 缺陷的 `*sard4*` 突变体时，存在两种竞争性解释：① `SARD4` 是调控 `*ALD1*` 表达或水杨酸信号转导的上游调节蛋白；② `SARD4` 直接在 `ALD1` 下游催化中间体化学还原生成 `Pip`。

研究通过三层互补证据排除了第一种解释并锁定了生化反应位置[3]：
1. **转录独立性与中间体堆积检测**：在 `*sard4*` 突变体中，病原诱导的 `*ALD1*` 转录水平并未下调；利用气相色谱—质谱联用（GC-MS）检测代谢中间体发现，突变体大量堆积 `ALD1` 催化的脱水哌啶酸环状亚胺中间体（`Δ¹-piperideine-2-carboxylic acid` 及其异构体），而终产物 `Pip` 显著降低。
2. **大肠杆菌异源共表达与体外重组酶催化**：单独在大肠杆菌中表达拟南芥 `ALD1` 仅积累脱水哌啶酸中间体；唯有将 `ALD1` 与 `SARD4` 共表达，或在体外向纯化 `SARD4` 提供中间体与还原型辅酶 `NAD(P)H`，才能高效生成 `Pip`。
3. **保留残余表型的严谨边界解读**：尤为值得注意的是，作者并未将实验结果夸大为“敲除 `*SARD4*` 完全清零植物体内所有 `Pip`”。数据显示，与完全检测不到 `Pip` 的 `*ald1*` 不同，局部接种叶片中的 `*sard4*` 突变体仍保留少量残余 `Pip` 积累（而在远端系统叶中 `Pip` 缺失更为显著）。作者据此严谨指出：植物体内除主力还原酶 `SARD4` 外，还存在微弱的非特异还原旁路活性，但 `SARD4` 对维持建立远端系统抗性所需的生理阈值浓度至关重要。这种对“主要贡献酶”与“绝对唯一酶”的诚实区分，是代谢遗传学论文研读的典范。

### 深读二：2020—2021 年化学诱导体系为何必须先排除诱导剂伪影，才能论证 PTI–ETI 双向增效？

在 Ngou 等（2020, 2021）使用雌二醇（`E2`）诱导胞内表达 `AvrRps4` 时，审稿与读者首先会质疑两类实验伪影：① 外源喷施的化学溶剂或雌二醇甾体分子本身是否直接毒害丁香假单胞菌，或像损伤信号那样非特异激活植物表面免疫？② 转基因启动子在未喷施诱导剂（`Mock`）时是否存在本底渗漏表达，从而使植株预先处于慢性免疫激活状态？

两篇论文通过完整的 **`2 × 2` 基因型—处理对照矩阵**（野生型 `Col-0` vs 转基因株 `SETI_WT` × `Mock` 溶剂 vs `E2` 诱导）逐一排除了上述干扰[5, 7]：在 `Col-0 + E2` 组中，既无免疫基因诱导，也无 `3 dpi` 细菌增殖受抑，证明雌二醇对拟南芥与病原菌均呈生理惰性；在 `SETI_WT + Mock` 组中，植株莲座叶生长与细菌感病水平同野生型完全一致，排除了启动子渗漏导致的预激活伪影。唯有在此洁净基线之上，进一步观察到“`SETI_WT + E2` 单独处理产生大量未磷酸化 `RBOHD` 蛋白却无活性氧爆发，补加微量 `flg22` 后触发超加性双相活性氧爆发与强超敏反应”，才能合乎逻辑地确立**细胞表面受体激活态激酶（`BIK1`）与胞内受体驱动的组分补给之间存在直接生化耦合**[7]。

同时在推论边界上，该体系主要聚焦拟南芥叶片中依赖辅助受体的核内 TNL（`RPS4/RRS1`）及部分膜关联 CNL（`RPS2`）；对于可直接在质膜独立寡聚形成钙离子通道的典型单体型 CNL（如 `ZAR1`），其对细胞表面受体的依赖程度在不同输出指标上存在差异，后续研究与 2022 年综述专门对此作了分类矩阵界定（见教材 [Ch02 图 2.2](../../part1-病理舞台与免疫骨架/ch02-PTI与ETI协同网络.md)）[8]。

### 深读三：2021 年染色质可及性图谱与 2025 年模块化拆解如何推进转录调控认知？

在 Ding 等（2021）获得免疫激活前后的 `FANS-ATAC-seq` 与 `RNA-seq` 配对数据后，一个容易犯的过度解读是认为“所有表达上调的免疫基因都源于染色质从完全封闭转为开放”。论文通过定量关联分析给出了更为精细的分类图景[6]：一部分快速响应早期基因在未刺激静息态下启动子即已处于较高的开放染色质基线（poised open chromatin），受体激活主要解除转录抑制或招募激活复合物；而另一批中晚期放大基因（含水杨酸与 `NHP` 合成及次级转录因子基因）则伴随显著的诱导型新开放峰（induced `ACRs`）形成。

这一染色质层面的时间与模块分层，直接启发了 2025 年 Chhillar 等对 ETI 下游基因调控模块的拆分[9]：既然不同功能基因集具有不同的激活阈值与顺式元件组合，那么“有益的免疫预激模块”与“有害的生长抑制模块”就不必绑定在同一个全或无开关上。通过精细调节胞内免疫信号的强度、脉冲持续时间或特定下游转录节点，可以在保留抗病预激能力的同时显著减轻对营养生长的抑制——这为作物抗病工程从“全株持续开启抗病基因”转向“顺式调控元件与动态回路精准设计”提供了理论支点[9, 10]。

---

## 研究问题与模型如何递进

| 阶段性起点或待解矛盾 | 关键实验或方法突破 | 更新后的科学认识与保留边界 |
|---|---|---|
| 已知 `ALD1` 对系统免疫必需，但赖氨酸通向哌啶酸（`Pip`）的还原步骤不明 | `sard4` 突变体中间体 GC-MS 定量 ＋ 原核共表达与体外重组酶催化 [3] | `SARD4` 编码脱水哌啶酸还原酶直接生成 `Pip`；同时保留叶片中微弱旁路还原活性的客观记录 |
| 天然活菌同时携带 PAMP 与效应子，无法判断胞内 ETI 能否脱离表面受体独立完成全部防御输出 | 建立无外源 PAMP 的雌二醇诱导胞内效应子表达株系（`SETI_WT`）并与 `flg22` 组合比较 [5, 7] | 确立 `PTI` 与 `ETI` 双向增效模型：胞内免疫补给信号蛋白丰度，表面免疫提供必需磷酸化激活开关 |
| 表面与胞内免疫诱导高度相似的转录组，不清楚二者在染色质顺式调控层如何汇合 | 流式分选纯净叶片细胞核开展 `FANS-ATAC-seq` 与时间序列 `RNA-seq` 整合分析 [4, 6] | 两层受体共同重塑高度重叠的开放染色质区域（`ACRs`），富集 `WRKY`、`CAMTA` 与 `SARD1/CBP60g` 基序 |
| 强效胞内 ETI 常伴随严重植株矮化，传统观念视抗病输出与生长代价为不可分割的单一结果 | 剂量与脉冲可控的 ETI 动力学分析及下游基因调控网络（GRN）模块化拆解 [9, 10] | 免疫预激与生长抑制由可分离的下游调控模块介导，支持通过顺式调控网络工程解耦抗病与稳产 |

---

## 自测与复习

??? question "1. 在 2016 年 SARD4 研究中，若仅观察到 sard4 突变体接种病原后体内哌啶酸（Pip）含量下降且丧失系统获得性抗性，能否直接断言 SARD4 就是催化生成 Pip 的还原酶？还需要哪些证据排除上游转录调控假说？"
    **参考答案：**不能直接断言。单纯终产物减少同样可能是因为突变破坏了上游基因 `*ALD1*` 的转录激活或底物赖氨酸供应。必须补充三项关键证据：① 证实 `*sard4*` 中 `*ALD1*` 转录表达未受抑制；② 体内代谢物检测显示 `ALD1` 催化的上游脱水哌啶酸中间体非但没有减少反而显著堆积（锁定阻断点位于两步反应之间）；③ 纯化重组 `SARD4` 蛋白在体外依赖 `NAD(P)H` 直接将该中间体化学还原转化为 `Pip`。

??? question "2. 在利用雌二醇（E2）诱导系统证明 PTI 与 ETI 双向增效的实验中，为何必须同时设置‘野生型 Col-0 + E2’与‘SETI_WT 转基因株 + Mock 溶剂’两组阴性对照？"
    **参考答案：**这两组对照分别排除两类关键混杂变量：`Col-0 + E2` 组用于证明外源喷施的雌二醇及其助剂既不会直接抑制病原细菌生长，也不会对植物产生化学毒性或非特异激发子效应；`SETI_WT + Mock` 组则用于证明诱导型启动子在未加诱导剂时处于严密沉默状态，不存在慢性的效应子本底渗漏表达。唯有这两组对照均与空白野生型表现一致，诱导组观察到的表型才能严格归因于胞内效应子的特异诱导表达。

??? question "3. 2021 年 Ding 等利用 FANS-ATAC-seq 发现某防御基因启动子区在免疫激活后染色质可及性显著升高，且峰内含有典型 W-box 序列。这一结果能否单独证明转录因子 WRKY33 直接结合并激活了该基因？"
    **参考答案：**不能单独证明。`ATAC-seq` 开放峰与基序富集仅说明该顺式调控区域核小体松散暴露、具备结合 `WRKY` 家族蛋白的序列特征；但拟南芥拥有数十个识别相似 `W-box` 核心序列的 `WRKY` 旁系同源成员，且结合后既可能激活也可能抑制转录。要锁定具体成员（如 `WRKY33`）及其调控方向，还须结合该蛋白特异的体内 `ChIP-seq / CUT&Tag`、体外 `DAP-seq / EMSA` 以及遗传突变体与 `Dual-LUC` 功能验证。

??? question "4. 在检索水杨酸信号与哌啶酸代谢相关文献时，为什么不能仅凭英文缩写‘Ding et al.’将不同年份的 UBC 植物免疫论文归入同一位研究者名下？"
    **参考答案：**因为同期在不列颠哥伦比亚大学（UBC）植物免疫研究群体中，至少有 Pingtao Ding（丁平涛，常缩写为 `Ding P`）与 Yuli Ding（丁瑜利，常缩写为 `Ding Y`）两位姓名拼音首字母相近的研究者发表了重要工作（甚至在 2016 年 *SARD4* 论文中共同署名）。规范的科学史与文献引用必须核对论文署名全名、当时所在机构及 ORCID 唯一标识符，避免将不同第一作者或不同独立课题组的成果张冠李戴。

---

## 参考文献

1. Zhang Yaxi, Xu S, Ding P, Wang D, Cheng YT, He J, Gao M, Xu F, Li Y, Zhu Z, Li X, Zhang Yuelin. 2010. **Control of salicylic acid synthesis and systemic acquired resistance by two members of a plant-specific family of transcription factors.** *PNAS* 107: 18220–18225. [DOI: 10.1073/pnas.1005225107](https://doi.org/10.1073/pnas.1005225107).
2. Liu J, Ding P, Sun T, Nitta Y, Dong O, Huang X, Yang W, Li X, Botella JR, Zhang Yuelin. 2013. **Heterotrimeric G proteins serve as a converging point in plant defense signaling activated by multiple receptor-like kinases.** *Plant Physiology* 161: 2146–2158. [DOI: 10.1104/pp.112.212423](https://doi.org/10.1104/pp.112.212423).
3. Ding P, Rekhter D, Ding Y, Feussner K, Busta L, Haroth S, Xu S, Li X, Jetter R, Feussner I, Zhang Yuelin. 2016. **Characterization of a Pipecolic Acid Biosynthesis Pathway Required for Systemic Acquired Resistance.** *The Plant Cell* 28: 2603–2615. [DOI: 10.1105/tpc.16.00486](https://doi.org/10.1105/tpc.16.00486).
4. Ding P, Sakai T, Shrestha RK, Manosalva Perez N, Guo W, Ngou BPM, He S, Liu C, Feng X, Zhang R, Vandepoele K, MacLean D, Jones JDG. 2020. **High-resolution expression profiling of selected gene sets during plant immune activation.** *Plant Biotechnology Journal* 18: 1610–1619. [DOI: 10.1111/pbi.13327](https://doi.org/10.1111/pbi.13327).
5. Ngou BPM, Ahn H-K, Ding P, Redkar A, Brown H, Ma Y, Youles M, Tomlinson L, Jones JDG. 2020. **Estradiol-inducible AvrRps4 expression reveals distinct properties of TIR-NLR-mediated effector-triggered immunity.** *Journal of Experimental Botany* 71: 2186–2197. [DOI: 10.1093/jxb/erz571](https://doi.org/10.1093/jxb/erz571).
6. Ding P, Sakai T, Shrestha RK, Manosalva Perez N, Guo W, Ngou BPM, He S, Liu C, Feng X, Zhang R, Vandepoele K, MacLean D, Jones JDG. 2021. **Chromatin accessibility landscapes activated by cell-surface and intracellular immune receptors.** *Journal of Experimental Botany* 72: 7927–7941. [DOI: 10.1093/jxb/erab373](https://doi.org/10.1093/jxb/erab373).
7. Ngou BPM, Ahn H-K, Ding P, Jones JDG. 2021. **Mutual potentiation of plant immunity by cell-surface and intracellular receptors.** *Nature* 592: 110–115. [DOI: 10.1038/s41586-021-03315-7](https://doi.org/10.1038/s41586-021-03315-7).
8. Ngou BPM, Ding P, Jones JDG. 2022. **Thirty years of resistance: Zig-zag through the plant immune system.** *The Plant Cell* 34: 1447–1478. [DOI: 10.1093/plcell/koac041](https://doi.org/10.1093/plcell/koac041).
9. Chhillar H, Nguyen HH, Yeh P-M, Jones JDG, Ding P. 2025. **Modular mechanisms of immune priming and growth inhibition mediated by plant effector-triggered immunity.** *Cell Reports* 44: 115394. [DOI: 10.1016/j.celrep.2025.115394](https://doi.org/10.1016/j.celrep.2025.115394).
10. Leong R, He X, Beijen BS, Sakai T, Goncalves J, Ding P. 2025. **Unlocking gene regulatory networks for crop resilience and sustainable agriculture.** *Nature Biotechnology* 43: 1074–1088. [DOI: 10.1038/s41587-025-02727-4](https://doi.org/10.1038/s41587-025-02727-4).

官方身份与团队研究方向：[荷兰莱顿大学生物研究所 Pingtao Ding 官方主页](https://www.universiteitleiden.nl/en/staffmembers/pingtao-ding) · [The Ding Lab 课题组主页](https://thedinglab.com/)。

继续阅读：[Jonathan D. G. Jones 团队](Jones.md) · [张跃林团队](Zhang-Yuelin.md) · [李昕团队](Li-Xin.md) · [研究史总导览](../index.md)

<!-- HISTORY READING LINKS -->
## 配套阅读

以下按相关科学问题连接；具体发现归属以正文原始文献为准。

[ALD1与FMO1](../genes/ALD1-FMO1.md) · [SARD1与CBP60g](../genes/SARD1-CBP60g.md) · [RPS4与RRS1](../genes/RPS4-RRS1.md) · [BIK1](../genes/BIK1.md) · [RBOHD](../genes/RBOHD.md) · [全部基因研究史](../genes/index.md) · [课题组目录](index.md)
