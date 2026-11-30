# Ch02 PTI与ETI协同网络

> *长期以来，细胞表面模式触发免疫（PTI）与胞内效应子触发免疫（ETI）常被视为相对独立运作的两套防御通路；直至化学遗传学解耦与高阶表面受体缺失突变体研究问世，才从分子层面确立二者构成相互依赖、双向增效的协同免疫网络。*

!!! abstract "本章学习导引"
    **本章围绕植物双层免疫受体系统的功能耦合展开深入剖析：**

    - **理论框架的演进与历史局限**：回顾 2006 年经典 Zigzag 模型的提出背景，分析早期研究为何容易默认“PTI 与 ETI 为两条彼此独立的平行信号通道”。
    - **解耦混杂变量的实验设计逻辑**：理解为何常规活菌接种难以分离 PTI 与 ETI 的各自贡献，掌握雌二醇（`E2`）化学诱导效应子表达系统（Ngou et al., 2020, 2021）与高阶表面受体/共受体缺失突变体（Yuan et al., 2021）的正反向互补证据链。
    - **双向增效的核心分子枢纽**：阐明质膜 NADPH 氧化酶 **`RBOHD` 的双重调控机制**（细胞表面 `BIK1` 介导的 N 端磷酸化激活 ＋ 胞内 ETI 介导的转录与蛋白丰度上调），以及 **`EDS1–PAD4–ADR1`** 节点如何连接细胞表面与胞内免疫通路。
    - **模式互作体系的全流程解析**：以**拟南芥—丁香假单胞菌（*Pst* DC3000）**互作体系为例，系统梳理宿主生态型背景、工具菌株遗传特征以及从早期信号测定到 `0 dpi / 3 dpi` 活菌定量的标准实验规范。

    **阅读建议：**本章前半部分梳理双层免疫模型从建立到修正的实验逻辑，后半部分介绍植物细菌免疫学中最核心的模式实验体系。基础概念可参阅 [Ch00](ch00-细胞分子与侵染基础.md) 与 [Ch01 植物免疫全景](ch01-植物免疫全景.md)。

---

## 2.1 双层免疫框架的形成：从平行研究传统到 Zigzag 模型

要准确理解 2021 年关于 **PTI（模式触发免疫）**与 **ETI（效应子触发免疫）**双向协同的理论突破，首先需要回顾这两个核心概念在植物病理学与分子遗传学史上的形成脉络。

在 20 世纪相当长时期内，植物抗病机制研究沿着两条相对平行的主线推进：

- **品种特异抗性与抗病基因（*R* 基因）研究主线**：承接 [Ch01](ch01-植物免疫全景.md) 所述的 H. H. Flor 亚麻锈病双边遗传学分析，当寄主携带显性 ***R* 基因**且病原菌携带配对显性 ***Avr* 无毒基因**时，侵染位点迅速启动超敏细胞死亡（HR）并强烈抑制病原定殖（Flor, 1971）。20 世纪 90 年代分子克隆表明，此类 *R* 基因主要编码定位于细胞质或细胞核内的 **NLR 受体**。
- **广谱基础抗性与外源激发子（elicitors）研究主线**：另一批学者关注的问题是，当寄主缺乏匹配的 *R* 基因时，植株是否仍具备基础防御能力？实验表明，若敲除丁香假单胞菌的 III 型分泌系统核心结构基因（构建无法向宿主胞内转运效应子的 ***hrcC⁻* 突变菌**），或以热灭活菌体提取物预处理感病叶片，植物仍能激活显著的转录重编程并限制后续病原菌繁殖——传统病理学将这一防御层次称为**基础抗性（basal resistance）**。2000 至 2006 年间，随着拟南芥识别细菌鞭毛肽 `flg22` 的受体激酶 **FLS2**（Gómez-Gómez & Boller, 2000）与识别延伸因子 `elf18` 的受体激酶 **EFR**（Zipfel et al., 2006）相继阐明，学界确认基础抗性的核心驱动力正是**细胞表面模式识别受体（PRRs）**介导的 **PTI**。

2006 年，Jonathan Jones 与 Jeffery Dangl 在 *Nature* 发表经典综述，提出高度凝练的 **Zigzag 四阶段协同演化模型**，首次将上述两条研究主线整合至统一框架之中（Jones & Dangl, 2006）：

1. **阶段一（`PTI` 基础防御）**：质膜 PRR 识别微生物高度保守的分子模式（PAMPs），激活 PTI 以阻断绝大多数非适应性微生物的定殖；
2. **阶段二（`ETS` 毒力抑制）**：适应性病原物向宿主胞内递送效应子（effectors）干扰 PTI 信号传递，将宿主防御输出压低至有效抗病阈值以下，形成**效应子触发的感病性（ETS）**；
3. **阶段三（`ETI` 胞内识别重建抗性）**：宿主通过特定胞内 NLR 受体直接或间接识别某一效应子，启动幅度更高且常突破超敏细胞死亡（HR）阈值的 **ETI**，重新遏制病原体增殖；
4. **阶段四（协同进化循环）**：自然选择促使病原群体丢失被识别的效应子或获得新型抑制性效应子，进而驱动宿主群体选出新的 NLR 等位基因。

### 2.1.1 Zigzag 模型的理论贡献与潜在简化假设

Zigzag 模型的核心贡献在于阐明了病原效应子的双重属性——既是介导 ETS 的毒力因子，也是触发 ETI 的无毒信号。然而，在随后十余年的传播与教学中，基于该示意图的简化解读使学界在潜移默化中形成了**两项未经严密检验的默认假设**：

- **独立信号通道假设**：模型折线将 PTI 描绘为先被效应子抑制至低谷、随后 ETI 重新独立跃升至高峰，容易使人误认为当细胞表面 PTI 受阻后，胞内 NLR 可通过一条完全独立于细胞表面受体的并行通路单独完成活性氧爆发、激素合成与细胞死亡输出；
- **防御层级强弱刻板印象**：容易将 PTI 简化视为微弱的初级反应，而忽略了自然环境中绝大多数潜在微生物侵袭在细胞表面 PTI 阶段即被彻底终止的生态事实（Zipfel, 2014）。

事实上，早期组学与生化研究已提示两层通路之间存在广泛交集：全基因组转录组比较显示，ETI 激活的防御基因集合与纯化 `flg22` 诱导的 PTI 基因集合高度重叠，主要差异体现在动力学持久度与响应幅度（Tao et al., 2003; Navarro et al., 2004）；同时，受体样胞质激酶 `BIK1` 等组分既参与细胞表面 PRR 转导，又作为病原效应子靶标与胞内 NLR 识别密切关联（Zhang et al., 2010）。**那么，为何在长达十五年的时间里，学界始终未能直接厘清 PTI 与 ETI 在活体内的相互依赖关系？**

---

## 2.2 实验解耦策略：分离天然侵染中耦合的 PTI 与 ETI 信号

要理解这一研究瓶颈，可审视一项直接的实验设计问题：

> **核心实验设计问题**：若要在活体拟南芥叶片中检验“在完全不激活细胞表面 PTI 的条件下，单独激活胞内 NLR 介导的 ETI 能否独立诱导活性氧爆发、超敏细胞死亡及细菌生长限制”，采用常规无针头注射器向叶片渗透接种携带无毒基因的活体细菌 *Pst* DC3000 (*avrRps4*)——**该实验能否回答上述问题？**

答案是不能。活体病原细菌并非单一无毒效应蛋白的纯净载体，其外膜、细胞壁与鞭毛上同时携带鞭毛蛋白 `flg22`、延伸因子 `elf18`、肽聚糖及脂质代谢物等多种保守分子模式。当菌悬液进入叶肉质外体的最初数秒内，质膜上的 `FLS2`、`EFR` 与 `CERK1` 等表面受体即已被激活并启动 **PTI**；待数十分钟至数小时后细菌完成 T3SS 组装并将 `AvrRps4` 注入宿主胞内激活 **ETI** 时，宿主细胞早已处于活跃的 PTI 信号背景之中。换言之，在天然活菌侵染条件下，PTI 与 ETI 属于时空上紧密耦合的混杂变量。

**因此，要在活体植物中严格检验两者的独立性与互作关系，必须建立一种无需接种活菌、不引入任何外源 PAMP，即可在植物细胞内部特异诱导单一效应子表达的方法。**

### 2.2.1 雌二醇化学诱导效应子表达系统的建立与验证（Ngou et al., 2020）

Jonathan D. G. Jones 团队的 Bruno Pok Man Ngou 等构建了一套精细的化学遗传学诱导系统（Ngou et al., 2020）：研究者将细菌无毒效应子基因 ***AvrRps4***（在拟南芥细胞核内由成对 TNL 受体 `RRS1-S / RPS4` 特异识别）整合至拟南芥基因组中，置于稳态下转录严密沉默的**β-雌二醇（β-estradiol, `E2`）诱导型启动子**调控之下，命名为 **`SETI_WT`（Surface-receptor-independent ETI）**转基因株系。

在未施用诱导剂时，植株体内不表达 `AvrRps4` 蛋白，营养与生殖生长完全正常；当在叶片表面喷施植物内源不合成的动物甾体激素雌二醇（`E2`）后，数小时内宿主细胞即可在胞内自行转录翻译出 `AvrRps4` 蛋白，从而在**无活菌、无外源 PAMP 刺激**的洁净背景下单独激活 `RRS1-S / RPS4` 介导的胞内免疫。

在利用该系统解析下游机制之前，必须首先通过严格的对照实验验证：**喷施雌二醇单独诱导的胞内 ETI 是否具有真实的抗细菌生理功能，同时排除诱导剂本身的抑菌毒性或转基因启动子的本底渗漏表达。** Ngou 等（2020）发表于 *Journal of Experimental Botany* 的实验原图（图 2.1）展示了这一方法学验证的标准设计：

![Ngou et al. 2020 图6：雌二醇化学诱导单独表达AvrRps4在0 dpi与3 dpi对细菌增殖的限制验证](../assets/images/papers/ngou2020-jxb-avrrps4-fig6.jpg){: .paper-figure }

*图 2.1 雌二醇（`E2`）化学诱导系统单独预激活胞内 `RPS4/RRS1` 免疫后限制亲和细菌增殖的对照验证实验。原图出自 Ngou BPM, Ahn HK, Ding P, Redkar A, Brown H, ..., Jones JDG (2020) Journal of Experimental Botany 71: 2186–2197, Fig. 6（DOI: 10.1093/jxb/erz571，CC BY 4.0）。**读图要点**：纵轴为叶片组织内活菌数的常用对数值 `Bacteria[log(CFU/cm²)]`（相邻整数刻度相差 10 倍），蓝色数据点代表溶剂假处理对照（`Mock`），珊瑚红色数据点代表雌二醇诱导处理（`E2`），横轴并列展示野生型 `Col-0` 与诱导型转基因株 `SETI_WT` 共四组处理。① 左面板 **`0dpi`（接种当天初始菌量基线对照）**：四组样品的初始叶内细菌负荷均稳定在约 `3.3 log~10~(CFU/cm^2^)`，单因素方差分析多重比较字母均为 **`a`**（组间无显著差异），排除了初始渗透接种量不均一造成的偏差。② 右面板 **`3dpi`（接种后第 3 天细菌增殖定量）**：野生型无论是否喷施雌二醇（`Col-0 Mock` 与 `Col-0 E2`），以及转基因株系仅喷施溶剂（`SETI_WT Mock`），叶内亲和菌均增殖近三个数量级至约 `6.0 log~10~(CFU/cm^2^)`，显著性分组字母同为 **`a`**——这两组阴性对照分别排除了“雌二醇试剂直接抑制细菌生长”与“诱导型启动子在无诱导剂时发生渗漏激活”的可能性。唯独预先经雌二醇诱导胞内表达 `AvrRps4` 的 **`SETI_WT E2`** 组，细菌定殖量被显著限制在约 `4.7 log~10~(CFU/cm^2^)`（较对照组降低逾 10 倍，显著性字母为 **`b`**），证实该化学诱导系统可在活体内有效重构具有生理抗病功能的胞内 ETI。*

---

## 2.3 PTI 与 ETI 的双向增效机制：`RBOHD` 双重调控与组分补给闭环

依托化学遗传学解耦工具与高阶受体突变体材料，2021 年 3 月，英国塞恩斯伯里实验室 Jonathan Jones 团队（Ngou et al., 2021）与中国科学院分子植物科学卓越创新中心辛秀芳团队联合何胜阳等合作者（Yuan et al., 2021），在同期 *Nature* 发表背靠背研究论文，分别从**“化学诱导充分性重构”**与**“遗传缺失必要性检验”**两个互补方向揭示了 PTI 与 ETI 的相互增效机制。

### 2.3.1 化学遗传学解耦证据：单独激活 ETI 不足以触发完整活性氧爆发（Ngou et al., 2021）

Ngou 等在拟南芥叶片中系统比较了四组处理条件下的免疫动力学响应：① **溶剂对照（`Mock`）**；② **单独激活细胞表面 `PTI alone`**（仅施加合成多肽 `flg22` 或 `elf18`）；③ **单独激活胞内 `ETI alone`**（仅施加雌二醇 `E2` 在胞内诱导表达 `AvrRps4` 或 `AvrRpt2`）；④ **联合激活 `PTI + ETI`**（同时施加 `E2 + flg22`）。

定量生理与生化测定揭示了显著的非加性协同特征：

- **单独激活 `PTI alone`**：在刺激后 10–20 分钟内诱发典型的快速单相质外体活性氧（ROS）脉冲，约 30 分钟后回落至基线，不引发宏观细胞死亡；
- **单独激活 `ETI alone`**：按照早期独立通道模型的预期，单独激活胞内 NLR 应足以引发高强度活性氧爆发与典型的超敏细胞死亡（HR）。**然而实测结果显示，在缺乏任何外源 PAMP 输入的条件下，单独激活 `ETI alone`（尤其是激活核内成对 TNL `RPS4/RRS1` 时）几乎检测不到显著的质外体活性氧爆发，宏观超敏细胞死亡亦大幅减弱；**
- **联合激活 `PTI + ETI`**：当在诱导胞内 ETI 的同时补充微量细胞表面配体 `flg22` 时，叶片不仅产生早期第一相 ROS 脉冲，随后更在数小时内形成振幅远高于单独 PTI、持续长达十余小时的**高强度第二相 ROS 峰值**，伴随显著增强的胼胝质沉积与典型的宏观 HR。

为阐明“单独 ETI 难以激发 ROS，而联合 PTI 后产生超加性爆发”的分子基础，作者结合蛋白质印迹与位点特异磷酸化抗体分析，揭示了质膜氧化酶 **`RBOHD`** 所受的双层协同门控机制：

1. **胞内 ETI 驱动表面信号组分的转录与翻译补给**：单独激活 `ETI alone` 虽不直接触发 ROS 产生，但可在数小时内显著上调细胞表面免疫核心组分——**`FLS2`、`BAK1`、`BIK1`、`RBOHD` 与 `MPK3`** 的 mRNA 水平及蛋白质总丰度。然而，这些新合成并转运至质膜的 `RBOHD` 氧化酶仍处于**未磷酸化的静息待命状态**。
2. **细胞表面 PTI 提供必需的磷酸化激活信号**：质膜上的 `RBOHD` 要启动跨膜电子传递生成超氧阴离子，依赖细胞表面受体复合体 `PRR–BAK1` 激活胞质激酶 **`BIK1`**，由 `BIK1` 直接磷酸化 `RBOHD` N 端调控区的特定丝氨酸残基（Ser39、Ser343、Ser347）（详见 [Ch04](../part2-组织边界与表面感知/ch04-表面模式识别与早期信号.md)）。
3. **生理侵染中的双向正反馈闭环**：在真实病原细菌侵染过程中，细菌经 T3SS 注入的多种毒力效应子会靶向切割 `BIK1` 或促进 `FLS2` 降解，使细胞原有的表面信号组分迅速耗竭。此时胞内 ETI 启动的大规模从头转录与翻译不断向质膜补充新合成的 `BIK1` 与 `RBOHD` 蛋白，而持续存在的细胞表面 PAMP 识别则通过 `PRR–BAK1–BIK1` 不断将新补充的 `RBOHD` 磷酸化激活——**细胞表面通路提供翻译后激活开关，胞内通路提供信号组分丰度补给**，二者由此形成稳固的双向增效回路。

### 2.3.2 高阶受体缺失遗传学证据：细胞表面 PRR 是 ETI 抗病性所必需的（Yuan et al., 2021）

针对人工化学诱导体系可能存在的生理相关性疑问——即“在携带完整效应子组合的活菌自然侵染条件下，胞内 ETI 是否同样依赖细胞表面受体？”——辛秀芳与何胜阳等合作团队在同期 *Nature* 上通过高阶遗传缺失实验给出了直接验证（Yuan et al., 2021）。

该研究采用携带不同无毒基因（*avrRpt2*、*avrRpm1* 或 *avrRps4*）的活体丁香假单胞菌 *Pst* DC3000 接种拟南芥，但预先通过遗传杂交去除了主要的细胞表面模式识别受体或共享共受体——分别构建了**表面主受体三重缺失突变体 *fls2 efr cerk1*（简称 *fec*）**，以及**核心共受体条件性三重缺失突变体 *bak1 bkk1 cerk1*（简称 *bbc*）**。

这一遗传设计的关键在于：在 *fec* 与 *bbc* 突变体细胞内部，负责识别上述无毒效应子的胞内 NLR 受体（包括质膜关联的 CNL `RPS2`、`RPM1` 以及核内的成对 TNL `RPS4/RRS1`）**均保持野生型序列与正常本底表达**。若胞内 ETI 为完全独立于表面受体的信号通道，这些突变体对无毒菌株仍应维持完整抗性。

**定量表型测定推翻了独立通道预期**：向 *fec* 或 *bbc* 叶片接种无毒细菌后，尽管胞内 NLR 仍能识别对应效应子，但持久的第二相质外体 ROS 爆发显著丧失，无毒细菌在叶内的增殖量较野生型升高一至两个数量级，原本稳固的 ETI 抗病性严重受损。进一步对下游 *bik1 pbl1* 与 *rbohd* 突变体的测定重现了相同的 ETI 缺陷表型，从而使化学诱导重构与高阶遗传缺失两条证据链在 **`PRR/共受体 → BIK1 → RBOHD`** 核心轴线上完全汇合。

---

## 2.4 信号交汇枢纽 `EDS1–PAD4–ADR1` 与整合免疫网络

继 `BIK1–RBOHD` 协同轴确立半年后，2021 年 10 月 *Nature* 再次背靠背发表德国图宾根大学 Thorsten Nürnberger / Rory Pruitt 团队（Pruitt et al., 2021）与加拿大英属哥伦比亚大学李昕（Xin Li）/ 华中农业大学田大成等合作团队（Tian et al., 2021）的研究论文，鉴定出连接细胞表面与胞内免疫系统的**第二处核心分子交汇枢纽**。

在此之前，脂肪酶样蛋白异源二聚体 **`EDS1–PAD4`** 及其下游辅助型成孔受体 **`ADR1`** 一直被视为胞内 TNL 受体专用的下游信号转导模块（详见 [Ch05](../part3-胞内识别与全株协调/ch05-NLR受体与抗病小体.md)）。然而当研究者系统检测细胞表面受体样蛋白 **`RLP23`**（与共受体 `SOBIR1–BAK1` 组装识别跨界坏死诱导蛋白二十肽 `nlp20`）及受体激酶 `FLS2` 介导的免疫反应时发现：**敲除 *EDS1*、*PAD4* 或辅助受体基因家族 *ADR1* 后，细胞表面受体触发的乙烯合成、水杨酸积累、胼胝质沉积及抗细菌免疫能力均显著下降。** 生化互作分析表明，质膜内侧的 `RLP23–SOBIR1` 复合体可通过受体样胞质激酶 `PBL30/PBL31` 与 `EDS1–PAD4–ADR1` 模块发生物理与功能偶联，调用辅助 NLR 钙通道放大器强化细胞表面 PTI 输出。

至此，细胞表面免疫与胞内免疫被统一为高度交织的整体信号网络。Ngou, Ding & Jones（2022）发表于 *The Plant Cell* 的总结图谱（图 2.2）系统呈现了这一整合模型的定量输出特征与拓扑连接关系：

![Ngou, Ding & Jones 2022 图5：单独激活PTI、单独激活ETI与联合激活矩阵及植物免疫统一全网线路图](../assets/images/papers/ngou-jones-2022-plcell-fig5.jpg){: .paper-figure }

*图 2.2 单独激活 PTI、单独激活 ETI 与两者联合激活（`PTI+ETI`）的免疫输出对比矩阵及整合信号网络图。原图出自 Ngou BPM, Ding P, Jones JDG (2022) The Plant Cell 34: 1447–1478, Fig. 5（DOI: 10.1093/plcell/koac041，CC BY 4.0）。**读图要点**：① **左面板（免疫模块激活强度矩阵）**：依据下方图例，浅绿色表示经实验证实的**弱激活（`Weak activation`）**，深绿色表示**强激活（`Strong activation`）**，白色表示经证实**不激活（`No activation`）**，紫色表示尚待明确，灰色表示推测激活，星号提示单体型成孔 CNL（如 `ZAR1`）无需下游辅助 NLR。纵向观察第 4 列 **`TNLs`（无表面信号输入时单独激活胞内 TNL）**可见，`RLCKs`、`NADPH oxidases`、质膜钙通道、`CPKs`、`MAPKs`、钙内流、ROS 积累以及宏观 `HR` 均呈**白色（未激活）**；而对照右侧第 5 列 **`Both (PTI+ETI)`**，上述全部输出模块均转为**深绿色（协同强激活）**，直观概括了双层受体协同增效的实验结论。② **右面板（整合免疫信号网络拓扑图）**：顶排并列四类识别受体——粉色细胞表面受体 **`RLKs / RLPs`** 与蓝色胞内受体 **`CNLs / TNLs`**（实线箭头代表直接生化激活，虚线箭头代表转录翻译补给或间接激活）；四类受体在中游共同汇聚至四大核心转导节点——**`PRR co-receptors`、`RLCKs`（如 `BIK1`）、`Helper NLRs`（`ADR1/NRG1/NRCs`）与 `EP proteins`（即 `EDS1–PAD4` 与 `EDS1–SAG101`）**；进而协同驱动下游执行模块（`NADPH oxidases`、`MAP kinases`、`Ca²⁺ channels` → `ROS`、`Ca²⁺ influx`、`CPKs`、`Defense-related TFs`），整合输出胼胝质沉积、气孔关闭、乙烯与 `SA & NHP` 生物合成及 `HR`，最终确立局部病原限制（`Pathogen restriction`）与全株系统获得性抗性（`SAR`）。*

??? note "专题拓展 2.1：PTI 与 ETI 网络鲁棒性的系统遗传学解析（Tsuda et al., 2009 四扇区组合突变体矩阵）"
    既然图 2.2 显示 PTI 与 ETI 在下游共享相同的激素与转录调控模块，一个关键的系统生物学问题随之产生：**为何病原菌分泌少数效应子干扰水杨酸或 MAPK 通路即可有效抑制 PTI，而在 ETI 激活条件下即便同类效应子依然存在，宿主抗病输出却表现出显著更高的网络鲁棒性（robustness）？**

    2009 年，Kenichi Tsuda 与 Fumiaki Katagiri 团队开展了系统的定量组合遗传学研究（Tsuda et al., 2009, *PLoS Genetics*）：研究者选取免疫下游四个核心信号扇区——水杨酸（*sid2*）、茉莉酸（*dde2*）、乙烯（*ein2*）与 `PAD4`（*pad4*），在同一拟南芥 `Col-0` 遗传背景下构建出涵盖野生型、单突变体、双突变体、三突变体直至四重突变体（*dde2 ein2 pad4 sid2*）的**全部 16 种（`2^4^`）基因型组合**，定量测定各基因型在 PTI 与 ETI 条件下的细菌增殖表型并进行统计交互项分解。

    数学建模揭示了两套截然不同的网络交互逻辑：① 在信号输入短暂温和的 **PTI** 条件下，四个信号扇区主要表现为**加性或正向协同（synergistic）关系**——病原效应子只需抑制其中任一扇区，整体抗病输出即发生显著衰减；② 在信号输入高强持久的 **ETI** 条件下，四个扇区切换为**补偿性冗余缓冲（compensatory buffering）模式**——当主力水杨酸扇区受阻时，原本受水杨酸抑制的茉莉酸与 `PAD4` 扇区迅速上调代偿，仍可将整体防御输出维持在饱和水平；唯有同时敲除全部四个扇区（四重突变体），ETI 抗病性才会大部丧失。这一研究从网络拓扑动力学角度阐明了 ETI 抵御效应子干扰的内在机制。

??? note "专题拓展 2.2：细胞表面受体识别小种特异效应子的归类：入侵模型与基于受体定位的界定"
    早期若严格按照“识别保守 PAMP 引发温和防御归为 PTI，识别小种特异效应子引发剧烈 HR 归为 ETI”的标准划分，番茄抗叶霉病蛋白 **`Cf-9`** 便难以归类：其识别配体 `Avr9` 是叶霉菌（*Cladosporium fulvum*）特定生理小种分泌的**小种特异无毒效应蛋白**，且识别后诱发典型的**超敏细胞死亡（HR）**，在经典遗传学上属于标准“基因对基因”抗性；但分子结构上 `Cf-9` 并非胞内 NLR，而是锚定于**质膜外表面的富亮氨酸重复受体样蛋白（LRR-RLP）**，依赖招募细胞表面共受体 `SOBIR1` 与 `BAK1` 启动信号转导，其分子架构与感知保守 `nlp20` 的 `RLP23` 完全一致。

    针对此类跨界案例，Bart Thomma、Thorsten Nürnberger 与 Matthieu Joosten（2011, *Plant Cell*）系统探讨了二元划分的模糊地带，Cook、Mesarich 与 Thomma（2015）进而提出**入侵模型（Invasion Model）**，主张将所有外源或内源危险信号统称为“入侵模式（Invasion Patterns, IPs）”。随着 2021–2022 年双层受体协同机制的阐明，当前学界形成了兼顾历史传承与分子准确性的共识（Pruitt et al., 2021; Ngou et al., 2022；参见 [Ch01 图 1.1](ch01-植物免疫全景.md)）：沿用广泛通行的 **PTI / ETI** 术语，但在机制分类上**严格依据受体的亚细胞定位与结构家族界定**——凡由**细胞表面 PRR（RLK/RLP）**介导的免疫应答（包括识别胞外效应子 `Avr9` 的 `Cf-9`）统一归入细胞表面免疫（PTI / ExTI），凡由**胞内 NLR** 介导的免疫应答统一归入胞内免疫（ETI / InTI），二者共同组成双层协同识别网络。

??? note "专题拓展 2.3：CNL 与 TNL 对细胞表面通路依赖程度的差异及禾本科作物的谱系特征"
    在解读双层免疫协同模型时，还需注意不同 NLR 亚类之间的生化机制差异（对比图 2.2 左面板第 3 列 `CNLs` 与第 4 列 `TNLs`）：
    - 拟南芥 `RPS4/RRS1` 等**胞内 TNL** 本身属于催化合成核苷酸信使的 NADase 全酶，需经 `EDS1` 二聚体与辅助 RNL 间接传递信号，在单独诱导表达时对细胞表面 PRR 通路的依赖尤为显著；
    - 而 `ZAR1`、`RPS2` 或小麦 `Sr35` 等**成孔型 CNL** 在激活后可直接插入质膜形成五聚体钙离子通透性孔道（Wang et al., 2019），因此在高水平异源或化学诱导表达时可独立诱发一定程度的钙内流与局部细胞死亡（矩阵中标为浅绿色弱激活），但在生理活菌侵染剂量下，仍需细胞表面 `PRR–BIK1–RBOHD` 通路协同方可实现完整的病原增殖限制（Yuan et al., 2021）。
    - 从演化谱系来看，**水稻、玉米与小麦等禾本科单子叶作物在演化过程中整体丢失了典型 TNL 受体家族以及下游 `SAG101` 与 `NRG1` 基因**，仅保留 `EDS1–PAD4–ADR1` 模块与高度扩张的 CNL 家族及串联激酶蛋白。阐明禾本科主粮作物中细胞表面 PRR 与胞内 CNL 协同调控的具体 RLCK 节点，是当前抗病分子生物学的重要前沿方向。

---

## 2.5 模式互作体系解析：拟南芥与丁香假单胞菌

在现代植物分子免疫学研究中，应用最为深入的模式实验体系是**拟南芥（*Arabidopsis thaliana*）与丁香假单胞菌番茄致病变种 DC3000（*Pseudomonas syringae* pv. *tomato* DC3000，简称 *Pst* DC3000）**互作系统（Katagiri et al., 2002; Xin & He, 2013）。该体系之所以成为解析免疫通路的标准参照，在于研究者可通过精确更换菌株携带的单个无毒效应子质粒、敲除特定分泌装置或变换接种方式，在统一遗传背景下定量拆分每一层免疫防线的生理贡献。

### 2.5.1 宿主生态型背景与工具菌株遗传特征

开展实验或审读文献时，首先必须核实宿主自然生态型与等位突变体的遗传特性。例如，拟南芥经典生态型 `Ws-0` 天然携带含有提前终止密码子的无功能 *fls2* 等位基因，若误将其作为野生型对照测定 `flg22` 诱导的活性氧爆发，将导致实验对照失效。常用宿主遗传材料与标准工具菌株的特征归纳如下：

| 常用实验材料 | 遗传背景与分子特征 | 实验应用定位与对照注意事项 |
|---|---|---|
| **拟南芥 `Col-0` vs `Ws-0`** | 不同地理起源的自然生态型（Accessions） | 国际通用标准参考野生型为 **`Col-0`**（具备完整功能的 `FLS2`、`RPS2`、`RPM1`、`RPS4` 等基因）；而 **`Ws-0` 生态型的内源 *FLS2* 基因携带天然无义突变**，对 `flg22` 完全不敏感（早期 Boller 团队正是利用 `Ws-0 × Col-0` 分离群体图位克隆了 *FLS2*） |
| **`bak1-4`（敲除）vs `bak1-5`（点突变）** | 同一共受体基因的不同等位突变体（Alleles） | 完全缺失等位基因 *bak1-4* 在叠加同源基因 *bkk1* 敲除时，因同时破坏油菜素内酯生长信号并激活自身免疫而导致幼苗致死；而激酶域错义点突变 **`bak1-5`** **选择性削弱免疫转导功能却保留正常的油菜素内酯生长表型**（Schwessinger et al., 2011），是构建高阶免疫突变体的关键遗传工具 |
| **`Pst` DC3000（野生型亲和菌株）** | 编码完整 T3SS、约 36 个效应子及聚酮毒素冠菌素的致病菌株 | 在 `Col-0` 宿主中，其内源效应子均不被宿主 NLR 有效识别，因此可诱导气孔重开、抑制 PTI 并在 `3 dpi` 引起典型的叶片水渍化与黄化症状（标准 **ETS 亲和感病对照**） |
| **`Pst` DC3000 `hrcC⁻`（T3SS 缺陷菌株）** | 敲除 III 型分泌系统外膜环核心结构基因的突变菌株 | 保留完整的鞭毛蛋白 `flg22` 与 `elf18` 等表面分子模式，但**丧失向宿主细胞内递送任何效应蛋白的能力**；接种野生型叶片后增殖严重受阻，专门用于在活体内定量评估**细胞表面 PTI 的独立抗菌效能** |
| **`Pst` DC3000 (`avrRpt2` / `avrRpm1` / `avrRps4`)** | 在野生型 DC3000 中导入特定外源无毒效应子质粒的同基因系菌株 | 接种 `Col-0` 后，所递送的无毒效应子分别激活宿主质膜关联 CNL **`RPS2`**、**`RPM1`** 或核内成对 TNL **`RRS1/RPS4`**，用于定量测定标准的 **`PTI + ETI` 协同不亲和抗性** |
| **化学合成纯多肽 `flg22` / `elf18`** | 高纯度人工合成的 22 肽或 18 肽最小活性表位 | 排除活菌繁殖与效应子干扰，在精确时间零点施加于过夜静置的叶圆片，用于定量测定第 2 分钟钙内流、第 10 分钟 ROS 爆发及第 15 分钟 MAPK 磷酸化动力学 |

### 2.5.2 侵染时间进程与分阶段免疫响应

将上述分子模块置于一片接种 *Pst* DC3000 的 `Col-0` 叶片中，可按时间顺序串联起完整的生理互作链条：

1. **第 0–4 小时（表皮气孔侵入与关闭调控 —— 决定接种方式选择）**：叶表水膜中的细菌接近气孔时，保卫细胞质膜上的 `FLS2–BAK1–BIK1` 模块迅速感知鞭毛信号，在 1 小时内激活离子通道诱导气孔关闭；而野生型 DC3000 随后分泌模拟活性茉莉酸的毒素**冠菌素**，在 3–4 小时诱导气孔重开并进入叶肉质外体（Melotto et al., 2006；详见 [Ch03](../part2-组织边界与表面感知/ch03-物理与化学防线.md)）。**实验设计准则**：评估表皮气孔免疫须采用**叶面喷雾或浸蘸接种**；若需绕过气孔防线直接评估叶肉质外体免疫，则采用**无针头注射器渗透接种**。
2. **第 5 分钟–2 小时（质外体模式识别与效应子毒力干扰）**：叶肉细胞质膜上的 `FLS2 / EFR` 结合配体后经 `BIK1` 启动第一相 `Ca²⁺` 内流、质外体 `RBOHD` 活性氧爆发与 `MPK3/6` 磷酸化级联（[Ch04](../part2-组织边界与表面感知/ch04-表面模式识别与早期信号.md)）；与此同时，定殖于质外体的亲和细菌经 T3SS 向胞质注入 `AvrPto`、`AvrPtoB`、`HopAI1`、`HopM1` 等效应子，抑制受体与激酶活性并诱导质外体水渍化微环境（[Ch09](../part4-攻防博弈与多元对手/ch09-效应子的攻击策略.md)）。
3. **第 2–24 小时（胞内 NLR 激活、双向增效与激素网络重编程）**：若侵入菌株携带无毒基因 *avrRpt2*，效应子 `AvrRpt2` 切割宿主蛋白 `RIN4` 激活质膜内侧关联的 CNL `RPS2`（[Ch05](../part3-胞内识别与全株协调/ch05-NLR受体与抗病小体.md)）；胞内 ETI 大量上调并补充新合成的 `BIK1` 与 `RBOHD` 蛋白，与持续激活的表面受体协同驱动长达十余小时的第二相活性氧积累，同时经 `CBP60g/SARD1` 激活水杨酸生物合成及 `NPR1` 介导的病灶封锁与旁观细胞保护（[Ch06](../part3-胞内识别与全株协调/ch06-免疫激素网络.md)、[Ch07](../part3-胞内识别与全株协调/ch07-细胞空间协作与死亡控制.md)），并经韧皮部向上位叶输出 `NHP` 等系统免疫信号（[Ch08](../part3-胞内识别与全株协调/ch08-系统免疫与防御预激.md)）。
4. **第 0 天与第 3 天（活体细菌定殖负荷的定量评估）**：最终判定宿主抗感表型，需在 **`0 dpi`（渗透接种叶面水迹消退后 1–2 小时取样，确认各组初始菌量均处于约 `10^3^–10^4^ CFU/cm^2^`，即对数坐标 `3–4`）**与 **`3 dpi`（接种后第 3 天）**钻取标准面积叶圆片匀浆稀释涂板计数：野生型亲和菌株通常增殖约四个数量级至 `10^7^–10^8^ CFU/cm^2^`（对数坐标 `7–8`），而触发完整 `PTI + ETI` 的无毒菌株或丧失 T3SS 的 `hrcC⁻` 菌株定殖量则较亲和对照显著降低 10 至 1,000 倍。

---

## 2.6 核心实验设计与方法学对照标准

| 核心实验策略 | 解决的关键科学问题 | 严密的实验对照要求 | 代表性原始文献 |
|---|---|---|---|
| **雌二醇（`E2`）化学诱导效应子系统** | 在无活菌、无外源 PAMP 背景下单独激活特定胞内 NLR 通路（`ETI alone`） | ① 必须同步设置野生型喷施 `E2` 与转基因株喷施溶剂 `Mock` 双重阴性对照（如图 2.1）；<br>② 进阶验证宜增设诱导催化失活点突变效应子（如 `AvrRpt2^C122A^`）对照，以排除异源蛋白高表达引发的非特异细胞应激 | Ngou et al., 2020;<br>Ngou et al., 2021 |
| **高阶表面受体/共受体缺失突变体（*fec* / *bbc*）** | 在保留天然活菌 T3SS 递送的条件下检验胞内 ETI 对细胞表面 PRR 的依赖性 | 共受体基因 *bak1 bkk1* 完全双敲除会诱发致死性自身免疫，须采用选择性削弱免疫转导而不影响发育的亚效等位点突变 **`bak1-5`** 或条件性诱导基因沉默策略规避发育致死干扰 | Yuan et al., 2021;<br>Schwessinger et al., 2011 |
| **双相活性氧动力学监测 ＋ 位点特异磷酸化印迹** | 同步解析 0–30 分钟第一相 PTI 活性氧脉冲与 2–12 小时第二相 `PTI+ETI` 协同峰 | 免疫印迹分析需平行展示 **`anti-pRBOHD (Ser39/Ser343)` 位点磷酸化条带**与 **`anti-RBOHD` 总蛋白条带**，从而严格区分“蛋白质丰度积累”与“翻译后磷酸化激活” | Ngou et al., 2021;<br>Yuan et al., 2021 |
| **`2^k^` 全组合突变体矩阵与统计建模** | 定量区分多条并行免疫信号分支之间的“加性协同”与“补偿性冗余缓冲”效应 | 全部 16 种突变体组合须处于严格均一的 `Col-0` 遗传背景，并在对数转化菌量标尺上基于多独立批次实验数据进行混合线性模型拟合 | Tsuda et al., 2009 |

---

## 2.7 进阶推荐阅读

### 必读里程碑原始文献
- **Jones JDG, Dangl JL.** The plant immune system. *Nature*, 2006, 444: 323–329. —— *提出 Zigzag 模型并建立 PTI、ETS 与 ETI 概念体系的奠基性文献。*
- **Ngou BPM, Ahn HK, Ding P, Jones JDG.** Mutual potentiation of plant immunity by cell-surface and intracellular receptors. *Nature*, 2021, 592: 110–115. —— *建议与前期方法学论文 Ngou et al. (2020, J Exp Bot) 对照精读，体会利用化学遗传学开关解耦生理混杂变量的实验设计。*
- **Yuan M, Jiang Z, Bi G, et al.** Pattern-recognition receptors are required for NLR-mediated plant immunity. *Nature*, 2021, 592: 105–109. —— *利用高阶表面受体缺失突变体与 Ngou 等的研究相互印证，确立 `PRR → BIK1 → RBOHD` 为双层免疫共享的核心转导轴。*
- **Pruitt RN, Locci F, Wanke A, et al.** The EDS1–PAD4–ADR1 node mediates *Arabidopsis* pattern-triggered immunity. *Nature*, 2021, 598: 495–499. —— *与同期 Tian et al. (2021, Nature 598: 500–503) 共同证明经典胞内免疫枢纽 `EDS1–PAD4–ADR1` 直接参与细胞表面受体介导的免疫信号放大。*

### 深度综述与理论拓展
- **Tsuda K, Sato M, Stoddard T, Glazebrook J, Katagiri F.** Network properties of robust immunity in plants. *PLoS Genet*, 2009, 5: e1000772. —— *运用 16 基因型组合矩阵定量解析 ETI 网络补偿性缓冲特性的系统生物学经典研究。*
- **Cook DE, Mesarich CH, Thomma BPHJ.** Understanding plant immunity as a surveillance system to detect invasion. *Annu Rev Phytopathol*, 2015, 53: 541–563. —— *反思保守模式与特异效应子二元划分局限、推动免疫受体分类体系演进的代表性理论综述。*
- **Ngou BPM, Ding P, Jones JDG.** Thirty years of resistance: Zig-zag through the plant immune system. *Plant Cell*, 2022, 34: 1447–1478. —— *系统整合三十年抗病基因研究史、抗病小体结构机制与 PTI–ETI 协同网络的权威综述（本章图 2.2 出处）。*

---

## 本章自测与思考

??? question "1. 在 Ngou 等（2021）的雌二醇化学诱导实验中，单独诱导胞内 `AvrRps4` 表达（`ETI alone`）已使叶片内 `RBOHD` 氧化酶总蛋白水平升高数倍，为何鲁米诺发光检测仍未观察到显著的质外体活性氧（ROS）爆发？"
    **参考答案与解析：**质膜 NADPH 氧化酶 `RBOHD` 的催化激活受**蛋白质丰度与翻译后修饰的双重调控**。单独激活胞内 `ETI alone` 虽然通过转录与翻译重编程显著提高了质膜上 `RBOHD` 的蛋白质储备量，但 `RBOHD` 启动跨膜电子传递还必须依赖细胞表面 `PRR–BAK1` 复合体激活胞质激酶 **`BIK1`**，由 `BIK1` 对其 N 端特定丝氨酸位点（如 Ser39、Ser343）实施磷酸化修饰（并协同胞质 `Ca²⁺` 结合 EF-hand 结构域）。在无外源 PAMP 刺激时，细胞表面受体处于静息态，新合成的大量 `RBOHD` 蛋白因缺乏 N 端激活磷酸化而保持催化沉默；一旦补充微量 `flg22` 激活表面 `FLS2–BAK1–BIK1` 轴，高丰度储备的 `RBOHD` 即被同步磷酸化激活，从而产生远超单独 PTI 的持久第二相 ROS 高峰。

??? question "2. 在 *fls2 efr cerk1*（*fec*）三重细胞表面受体缺失突变体中，注射接种无毒菌株 *Pst* DC3000 (*avrRpt2*) 后第二相活性氧显著减弱且细菌大量增殖。能否据此得出结论：“缺失细胞表面受体导致胞内 NLR 受体 `RPS2` 无法感知 `AvrRpt2` 对 `RIN4` 的切割”？"
    **参考答案与解析：**不能得出这一结论。分析免疫信号网络时，必须严格区分**“上游受体的效应子识别与构象激活”**和**“下游抗菌生理输出的执行与放大”**。在 *fec* 三重突变体细胞内部，细菌注入的蛋白酶效应子 `AvrRpt2` 仍能正常切割降解宿主靶蛋白 `RIN4`，胞内 CNL 受体 `RPS2` 亦可感知该变化并启动部分早期转录响应；抗病表型受损的根本原因在于下游协同执行环节——由于缺失三大主力表面模式识别受体，细胞缺乏充足的 `BIK1 → RBOHD` 磷酸化激活输入与 `RPS2` 形成双向正反馈放大，从而导致持久活性氧爆发受损、无法有效遏制细菌增殖。

??? question "3. 拟南芥 *fls2* 单基因敲除突变体在施加纯化合成肽 `flg22` 时活性氧爆发完全丧失；但向 *fls2* 叶片注射接种活体 T3SS 缺陷菌株 `Pst` DC3000 `hrcC⁻` 时，植株仍表现出显著的基础抗细菌能力。这两项实验结果为何并不矛盾？"
    **参考答案与解析：**这一差异源于“单一纯化化学配体”与“携带多重分子模式的完整活微生物”之间的本质区别。化学合成的纯品 `flg22` 多肽在拟南芥中专一由 `FLS2` 受体识别，敲除 *FLS2* 后植株对纯 `flg22` 的响应自然完全消失；然而活体革兰氏阴性细菌同时携带多种独立的保守分子模式——除鞭毛蛋白外，还包含延伸因子 `elf18`（由 `EFR` 识别）、细胞壁肽聚糖（由 `LYM1/LYM3–CERK1` 识别）、中链 3-羟基脂肪酸（由 `LORE` 识别），同时侵染过程还会诱导宿主释放内源损伤小肽 `Pep1`（由 `PEPR1/2` 识别）。在 *fls2* 单突变体中，其余细胞表面 PRR 仍可正常识别各自配体并激活 PTI。这也正是 Yuan 等（2021）必须构建 *fls2 efr cerk1* 或 *bak1 bkk1 cerk1* 多重突变体方能充分揭示表面受体整体贡献的原因。

??? question "4. 番茄质膜受体样蛋白 `Cf-9` 能够特异识别叶霉菌特定生理小种分泌至质外体的无毒蛋白 `Avr9`，并诱发典型的超敏细胞死亡（HR）。为何这一经典互作体系曾给早期依据“保守 PAMP vs 特异效应子”划分 PTI 与 ETI 的标准带来分类困难？当前学术共识如何对其进行归类？"
    **参考答案与解析：**若按早期二元特征对照，`Cf-9–Avr9` 兼具两类属性：从**配体专化性与表型输出**看，`Avr9` 为小种特异的无毒效应蛋白且诱发剧烈 HR，符合经典“基因对基因”ETI 的遗传学特征；但从**受体分子结构与亚细胞定位**看，`Cf-9` 是定位于细胞质膜外侧、缺乏胞内激酶结构域的富亮氨酸重复受体样蛋白（`LRR-RLP`），需招募表面共受体 `SOBIR1` 与 `BAK1` 激活胞质激酶（并偶联 `EDS1–PAD4–ADR1` 枢纽），其转导硬件与识别保守 `nlp20` 的 `RLP23` 完全同源。此类案例推动了入侵模型的讨论（Cook et al., 2015），并促成当前**以受体空间定位与结构家族为准**的现代分类共识：将 `Cf-9` 归入**细胞表面 PRR（LRR-RLP）介导的表面免疫（PTI / ExTI）**，同时表明当细胞表面识别信号达到足够强度时亦可触发超敏细胞死亡。

??? question "5. 对照图 2.1（Ngou et al., 2020 原图）：若某研究在开展雌二醇诱导抗病实验时，仅测定了 `3dpi` 时间点的 `SETI_WT Mock` 与 `SETI_WT E2` 两组样品，而省略了 `0dpi` 基线取样及野生型 `Col-0 + E2` 对照组，该实验在因果推断上将留下哪两处关键漏洞？"
    **参考答案与解析：**这两组对照是确立实验因果有效性的必要前提：① **缺失 `0dpi` 初始菌量基线对照**：无法排除雌二醇预处理可能改变叶片表面角质层性质或细胞间隙渗透阻力，从而导致注射渗透时进入 `SETI_WT E2` 叶片的初始细菌数量原本就低于 `Mock` 对照组；唯有证实四组样品在 `0dpi` 处于同一统计水平（均为 `a`），方可将 `3dpi` 的菌量差异归因于叶内细菌增殖受抑。② **缺失野生型 `Col-0 + E2` 阴性对照**：无法排除雌二醇分子本身或其配制溶剂（如乙醇或 DMSO）对丁香假单胞菌具有直接抑菌活性，或非特异诱导拟南芥产生基础抗性；唯有证实 `Col-0 + E2` 在 `3dpi` 仍增殖至与 `Mock` 相当的约 `6.0 log~10~(CFU/cm^2^)`，方可严格确证抗病效应完全源于雌二醇诱导表达的 `AvrRps4` 激活了胞内免疫。

---

## 参考文献

1. Chinchilla D, Bauer Z, Regenass M, Boller T, Felix G. The *Arabidopsis* receptor kinase FLS2 binds flg22 and determines the specificity of flagellin perception. *Plant Cell*, 2006, 18: 465–476.
2. Chinchilla D, Zipfel C, Robatzek S, et al. A flagellin-induced complex of the receptor FLS2 and BAK1 initiates plant defence. *Nature*, 2007, 448: 497–500.
3. Cook DE, Mesarich CH, Thomma BPHJ. Understanding plant immunity as a surveillance system to detect invasion. *Annu Rev Phytopathol*, 2015, 53: 541–563.
4. DeFalco TA, Zipfel C. Molecular mechanisms of early plant pattern-triggered immune signaling. *Mol Cell*, 2021, 81: 3449–3467.
5. Duxbury Z, Wu CH, Ding P. A comparative overview of the intracellular guardians of plants and animals. *Annu Rev Plant Biol*, 2021, 72: 751–783.
6. Flor HH. Current status of the gene-for-gene concept. *Annu Rev Phytopathol*, 1971, 9: 275–296.
7. Gómez-Gómez L, Boller T. FLS2: an LRR receptor-like kinase involved in the perception of the bacterial elicitor flagellin in *Arabidopsis*. *Mol Cell*, 2000, 5: 1003–1011.
8. Jones JDG, Dangl JL. The plant immune system. *Nature*, 2006, 444: 323–329.
9. Katagiri F, Thilmony R, He SY. The *Arabidopsis thaliana*–*Pseudomonas syringae* interaction. *The Arabidopsis Book*, 2002, 1: e0039.
10. Lu D, Wu S, Gao X, et al. A receptor-like cytoplasmic kinase, BIK1, associates with a flagellin receptor complex to initiate plant innate immunity. *Proc Natl Acad Sci USA*, 2010, 107: 496–501.
11. Melotto M, Underwood W, Koczan J, et al. Plant stomata function in innate immunity against bacterial invasion. *Cell*, 2006, 126: 969–980.
12. Navarro L, Zipfel C, Rowland O, et al. The transcriptional innate immune response to flg22. Interplay and overlap with *Avr* gene-dependent defense responses and bacterial pathogenesis. *Plant Physiol*, 2004, 135: 1113–1128.
13. Ngou BPM, Ahn HK, Ding P, Redkar A, Brown H, Ma Y, Youles M, Tomlinson L, Jones JDG. Estradiol-inducible AvrRps4 expression reveals distinct properties of TIR-NLR-mediated effector-triggered immunity. *J Exp Bot*, 2020, 71: 2186–2197. DOI: 10.1093/jxb/erz571.
14. Ngou BPM, Ahn HK, Ding P, Jones JDG. Mutual potentiation of plant immunity by cell-surface and intracellular receptors. *Nature*, 2021, 592: 110–115. DOI: 10.1038/s41586-021-03315-7.
15. Ngou BPM, Ding P, Jones JDG. Thirty years of resistance: Zig-zag through the plant immune system. *Plant Cell*, 2022, 34: 1447–1478. DOI: 10.1093/plcell/koac041.
16. Pruitt RN, Gust AA, Nürnberger T. Plant immunity unified. *Nat Plants*, 2021, 7: 382–383.
17. Pruitt RN, Locci F, Wanke A, et al. The EDS1–PAD4–ADR1 node mediates *Arabidopsis* pattern-triggered immunity. *Nature*, 2021, 598: 495–499. DOI: 10.1038/s41586-021-03829-0.
18. Schwessinger B, Roux M, Kadota Y, et al. Phosphorylation-dependent differential regulation of plant growth, cell death, and innate immunity by the regulatory receptor-like kinase BAK1. *PLoS Genet*, 2011, 7: e1002046.
19. Tao Y, Xie Z, Chen W, et al. Quantitative nature of *Arabidopsis* responses during compatible and incompatible interactions with the bacterial pathogen *Pseudomonas syringae*. *Plant Cell*, 2003, 15: 317–330.
20. Thomma BPHJ, Nürnberger T, Joosten MHAJ. Of PAMPs and effectors: the blurred PTI-ETI dichotomy. *Plant Cell*, 2011, 23: 4–15.
21. Tian H, Wu Z, Chen S, Ao K, Huang W, Yaghmaiean H, Sun T, Zhang Y, Xu F, Zhang Y, Li X. Activation of TIR signaling boosts pattern-triggered immunity. *Nature*, 2021, 598: 500–503. DOI: 10.1038/s41586-021-03987-1.
22. Tsuda K, Katagiri F. Comparing signaling mechanisms engaged in pattern-triggered and effector-triggered immunity. *Curr Opin Plant Biol*, 2010, 13: 459–465.
23. Tsuda K, Sato M, Stoddard T, Glazebrook J, Katagiri F. Network properties of robust immunity in plants. *PLoS Genet*, 2009, 5: e1000772.
24. Wang J, Hu M, Wang J, et al. Reconstitution and structure of a plant NLR resistosome conferring immunity. *Science*, 2019, 364: eaav5870.
25. Xin XF, He SY. *Pseudomonas syringae* pv. *tomato* DC3000: a model pathogen for probing disease susceptibility and hormone signaling in plants. *Annu Rev Phytopathol*, 2013, 51: 473–498.
26. Yuan M, Jiang Z, Bi G, Nomura K, Liu M, Wang Y, Cai B, Zhou JM, He SY, Xin XF. Pattern-recognition receptors are required for NLR-mediated plant immunity. *Nature*, 2021, 592: 105–109. DOI: 10.1038/s41586-021-03316-6.
27. Zhang J, Li W, Xiang T, et al. Receptor-like cytoplasmic kinases integrate signaling from multiple plant immune receptors and are targeted by a *Pseudomonas syringae* effector. *Cell Host Microbe*, 2010, 7: 290–301.
28. Zipfel C. Plant pattern-recognition receptors. *Trends Immunol*, 2014, 35: 345–351.
29. Zipfel C, Kunze G, Chinchilla D, et al. Perception of the bacterial PAMP EF-Tu by the receptor EFR restricts *Agrobacterium*-mediated transformation. *Cell*, 2006, 125: 749–760.

---

**上一章**：[Ch01 植物免疫全景](ch01-植物免疫全景.md) · **下一章**：[Ch03 物理与化学防线](../part2-组织边界与表面感知/ch03-物理与化学防线.md)
