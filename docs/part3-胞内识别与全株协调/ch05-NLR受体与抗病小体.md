# Ch05 胞内 NLR 受体、抗病小体与免疫通道

> *一类既缺乏蛋白激酶结构域、亦不具备 DNA 直接结合能力的胞内三段式受体，如何在识别进入宿主胞质的病原效应子后迅速完成构象重组，并在数十分钟内启动高强度免疫应答与程序性细胞死亡？*

!!! abstract "本章学习导引"
    **本章系统解析植物胞内 NLR 免疫受体的分类体系、抗病小体组装机制与下游信号转导通路：**

    - **双重正交分类体系的厘清**：区分基于**N 端结构域谱系**划分的 `CNL / TNL / RNL` 与基于**信号网络功能角色**划分的单体型（Singleton）、感知型（Sensor）及辅助/执行型（Helper/Executor）NLR，阐明茄科核心辅助受体 `NRC` 家族归属于 CNL 谱系的结构与演化依据。
    - **CNL 抗病小体的两步变构激活与钙通道形成**：沿拟南芥 `ZAR1` 的三个连续冷冻电镜构象态，阐明“`ADP` 释放预激与 `ATP/dATP` 结合寡聚”双重校验如何抑制稳态下的自发激活，并在五聚化后外翻 5 根 N 端 `α1` 两亲性螺旋插入质膜，构建**钙通透性阳离子通道**。
    - **TNL 四聚体全酶组装与核苷酸第二信使分流**：解析缺乏跨膜成孔螺旋的 TNL 如何通过四聚化拼装复合 `NAD⁺` 水解/转移酶活性中心，催化生成两类核糖基化核苷酸信使，分别激活 `EDS1–PAD4–ADR1`（主导抗病转录重编程）与 `EDS1–SAG101–NRG1`（主导超敏细胞死亡）双分支通路，并阐明水稻、小麦等禾本科作物协同丢失 `TNL–SAG101–NRG1` 模块的共演化机制。
    - **抗病小体寡聚化学计量的多样性**：掌握染色体头对头成对 NLR（携带整合诱饵结构域）的协同调控机制，以及茄科辅助受体 `NbNRC2`“瞬时激活与解离（activation-and-release）”的**同源六聚体**组装模型。

    **阅读建议：**抗病小体研究融合了高分辨冷冻电镜结构生物学、平面脂双层电生理与受体亲和捕获质谱等关键技术方法。建议初读时沿“CNL 直接成孔引发钙内流”与“TNL 催化第二信使经 EDS1–RNL 介导钙内流”两条主干逻辑推进；单子叶小麦 `Sr35` 直接识别机制、TIR 结构域第二催化活性及抗病小体高阶簇等内容归入各节末的 **「专题拓展」** 模块供延伸研读。前序表面受体与激酶背景见 [Ch04](../part2-组织边界与表面感知/ch04-表面模式识别与早期信号.md)，非变性电泳与电导率实验原图判读见 [Ch23](../part7-实验逻辑与研究技术/ch23-遗传学与免疫表型研究技术.md#case-hr-assembly)。

---

## 5.1 胞内 NLR 受体的生化悖论与抗病小体范式的确立

1994 年，拟南芥 *RPS2*、烟草 *N* 与亚麻 *L6* 等首批植物抗病基因（*R* genes）相继完成分子克隆（Bent et al., 1994; Whitham et al., 1994）。然而，早期的氨基酸序列比对随即揭示了一个困扰植物免疫学界长达二十五年的生物化学难题。

对照细胞表面模式识别受体（如 `FLS2` 与 `BAK1`）或动物核激素受体的经典信号转导模式，跨膜或胞内受体通常依赖内源**蛋白激酶结构域**催化底物磷酸化，或依赖 **DNA 结合结构域**直接入核调控基因转录。然而，序列分析表明，绝大多数植物胞内抗病蛋白均属于**核苷酸结合—富亮氨酸重复受体（Nucleotide-binding Leucine-rich Repeat Receptors, NLRs）**，由高度保守的三段式结构域串联构成：中央为结合核苷酸的开关结构域（`NB-ARC`），C 端为弯月形螺线管状的富亮氨酸重复结构域（`LRR`），N 端则为卷曲螺旋结构域（`CC`）或 `TIR` 结构域。此类蛋白既无蛋白激酶催化基序，亦无核酸特异结合域。因此，在 1994 年后的二十余年间，尽管遗传学研究确立了大量上游效应子与下游防御基因之间的上位性关系，其最核心的生化转导步骤始终悬而未决：**当进入宿主细胞质的病原效应子被 NLR 识别后，这类缺乏经典催化与转录调控结构域的受体蛋白究竟通过何种分子机制启动效应子触发免疫（ETI）与超敏细胞死亡（HR）？**

2019 年至 2024 年间，单颗粒冷冻电镜（cryo-EM）、人工平面脂双层电生理记录与高分辨串联质谱技术的联合应用彻底阐明了这一核心机制：**植物 NLR 本身即是受严格自抑制调控的可诱导寡聚化分子机器。在识别病原效应子并发生核苷酸交换后，NLR 单体自组装形成轮盘状高阶复合体——“抗病小体（resistosome）”；其中成孔型受体直接外翻 N 端两亲性螺旋插入质膜构建钙通透性离子通道，而催化型受体则通过四聚化组装复合酶活性中心，合成核苷酸衍生第二信使以激活下游辅助通道蛋白**（Wang et al., 2019a, 2019b; Ma et al., 2020; Bi et al., 2021; Huang et al., 2022; Jia et al., 2022）。

在深入解析上述两类分子机器的三维构象与催化机制之前，需首先厘清文献中并行使用的两套分类体系。

---

## 5.2 NLR 超家族的双重正交分类：结构域谱系与功能角色

在近年植物 NLR 研究文献中，常同时出现两类表述：其一称 *“RNL（ADR1 与 NRG1）是典型的辅助 NLR（Helper NLR）”*，其二又称 *“茄科植物的辅助 NLR NRC2 属于典型的 CNL”*。准确理解这两类表述的关键在于认识学界并行采用的两套**相互正交的分类维度**：一套依据 **N 端效应结构域与系统发育谱系**划分，另一套依据受体在**免疫信号网络中的功能分工**划分（表 5.1）。

- **第一维度：按 N 端结构域与系统发育谱系划分**：
    1. **`CNL`（CC-NLR）**：N 端携带由四根 α-螺旋束组成的**卷曲螺旋结构域（Coiled-Coil, CC）**，广泛分布于双子叶与单子叶植物中；其单体型与辅助型成员最前端通常含有保守的两亲性 `α1` 螺旋（携带 `MADA` 基序），具备直接插入脂双层形成跨膜孔道的能力。
    2. **`TNL`（TIR-NLR）**：N 端携带与动物 Toll/IL-1 受体胞内域同源的 **TIR 结构域**，缺乏跨膜成孔螺旋，但具备寡聚化依赖的辅酶 `NAD⁺` 水解与核糖基转移催化活性；该谱系在拟南芥、烟草、大豆等双子叶植物中高度扩张，但在**水稻、小麦、玉米等禾本科单子叶植物基因组中整体丢失**。
    3. **`RNL`（CC~R~-NLR）**：N 端携带古老的 **RPW8 样四螺旋束结构域（CC~R~，亦称 HeLo 样结构域）**，在陆生植物基因组中拷贝数极少但序列高度保守，包含 **`ADR1`** 与 **`NRG1`** 两个亚家族，专职在下游承接上游信号并形成质膜钙离子通道。
- **第二维度：按免疫网络中的功能角色划分**：
    1. **单体型 NLR（Singleton NLR）**：如拟南芥 `ZAR1` 与小麦 `Sr35`，单一蛋白分子同时保留完整的 C 端效应子识别功能与 N 端 `MADA` 跨膜成孔活性，独立完成病原感知与通道执行。
    2. **感知型 NLR（Sensor NLR）**：C 端识别界面经历快速多样化选择以追踪病原效应子变异（部分成员还整合了外源宿主靶标结构域作为诱饵），但其 N 端成孔基序发生退化或原本不具备成孔能力，需依赖下游搭档输出信号（涵盖全部 `TNL`，以及茄科 `Rx`、水稻 `RGA5` 等部分 `CNL`）。
    3. **辅助/执行型 NLR（Helper / Executor NLR）**：不直接接触病原效应子，序列高度保守，专职接收上游感知型 NLR 传递的激活信号并在质膜上组装跨膜通道。除双子叶植物广泛保守的 `ADR1` 与 `NRG1`（谱系归属 RNL）外，番茄、马铃薯、本氏烟草等茄科植物还演化出庞大的 **`NRC2 / NRC3 / NRC4`** 辅助受体家族——它们在功能角色上属于典型的 **Helper NLR**，而在结构域谱系上则属于纯正的 **CNL**（Adachi et al., 2019；图 5.1 展示了三大类植物抗病小体的三维分子表面模型及其向跨膜 `Ca²⁺` 内流汇流的总体逻辑）。

![Locci & Parker 2024 图1：三大类植物抗病小体的三维表面模型与跨膜钙离子内流汇流框架](../assets/images/papers/locci-parker-2024-openbiol-fig1.jpg){: .paper-figure }

*图 5.1 三大类植物 NLR 抗病小体的三维分子表面模型与跨膜 Ca²⁺ 内流汇流框架。原图出自 Locci & Parker (2024) Open Biology Fig. 1（DOI: 10.1098/rsob.230387，CC BY 4.0）。**读图要点**：对比细胞质中的三类原子表面模型——① **左路（单体型 CNL，如 `ZAR1`）**：识别效应子修饰的诱饵蛋白后直接组装为五重对称轮盘状五聚体（深绿色为 NB-ARC/LRR，中央暗红色为聚拢形成跨膜孔道的 CC 结构域）；② **中路（网络型 CNL，如 `sensor CNL → helper NRC`）**：上游感知型 CNL 识别效应子后激活下游辅助型 `NRC` 寡聚成孔（注：该综述发表数月后，图中的化学计量问号已被冷冻电镜证实为同源六聚体，详见下文图 5.6）；③ **右路（催化型 TNL 全酶，如 `RPP1`）**：组装为四重对称四聚体（青色为马蹄形 LRR，深蓝色为顶部四个 TIR 催化结构域），合成核苷酸类小分子信使并经 `EDS1` 异源二聚体激活下游 `CC^HeLo^-NLR（即 RNL：ADR1/NRG1）`，最终共同汇聚于跨膜 `Ca²⁺` 内流。*

| 分类维度 | 子类名称 | 核心结构或演化特征 | 代表性成员 | 核心生理功能 |
| --- | --- | --- | --- | --- |
| **按结构域谱系**<br>（N 端结构域类型） | **CNL** | N 端四螺旋束 `CC` 结构域 | 拟南芥 `ZAR1`、`RPM1`；小麦 `Sr35`；茄科 `Rx`、`NRC2` | 单体型与辅助型亚类可外翻 N 端 `α1` 螺旋插入质膜形成钙通道 |
| **按结构域谱系** | **TNL** | N 端 `TIR` 催化域（C 端常含 `C-JID` 结构域） | 拟南芥 `RPP1`、`RPS4`；烟草 `ROQ1`、`N` | 组装为四聚体全酶催化生成核苷酸信使（**禾本科植物整体丢失**） |
| **按结构域谱系** | **RNL** | N 端 `CC~R~`（RPW8/HeLo 样）成孔结构域 | `ADR1` 家族（3 成员）、`NRG1` 家族（`NRG1.1/1.2`） | 低拷贝高保守的下游成孔通道，承接 `EDS1` 复合体传递的激活信号 |
| **按功能角色**<br>（网络分工定位） | **单体型（Singleton）** | 同时具备完整效应子识别界面与保守 `MADA` 成孔螺旋 | `ZAR1`、`Sr35` | 单一蛋白独立完成病原效应子识别与质膜孔道组装 |
| **按功能角色** | **感知型（Sensor）** | 识别面快速演化（常携带整合诱饵域 ID），成孔基序退化或缺失 | 成对型 `RRS1`、`RGA5`、`Pik-1`；网络型 `Rx`、`Prf`；全部 `TNL` | 特异感知多样化病原效应子，并将信号传递至配对或下游辅助 NLR |
| **按功能角色** | **辅助/执行型（Helper）** | 序列高度保守，不直接结合效应子，保留完整跨膜成孔能力 | RNL 谱系：`ADR1`、`NRG1`；<br>CNL 谱系：`NRC2/3/4`、成对执行蛋白 `RGA4` | 整合多路上游感知信号，在质膜形成钙离子通道启动免疫转录与 HR |

??? note "专题拓展 5.1：植物 NB-ARC 结构域与动物凋亡小体及炎性小体的跨界比较"
    三类植物 NLR 中央高度保守的 **`NB-ARC` 结构域**隶属于古老的 **STAND ATPase 超家族**，其命名源自早期跨界序列比对鉴定出的同源模块：**N**ucleotide-**B**inding domain shared with **A**PAF-1（人类线粒体凋亡小体核心支架蛋白）、**R** proteins（植物抗病蛋白）and **C**ED-4（秀丽隐杆线虫凋亡蛋白）（Jones et al., 2016）。该结构域内部由三个紧密偶联的亚结构域构成：结合核苷酸的 **NBD**、螺旋束亚域 **HD1** 与翼状螺旋亚域 **WHD**。在跨界比较时需注意一项重要差异：哺乳动物固有免疫中的炎性小体受体（如 `NLRC4`、`NLRP3`）虽同样发生核苷酸依赖的轮盘状寡聚，但其中央开关属于同超家族的 **`NACHT` 结构域**，且寡聚后需通过接头蛋白招募并激活下游半胱天冬酶 Caspase-1，再由后者蛋白酶解切割成孔蛋白 Gasdermin D 执行质膜穿孔；相比之下，植物成孔型 NLR（如 `ZAR1` 与 `Sr35`）则将“轮盘状寡聚支架”与“N 端跨膜成孔螺旋”直接整合于同一多肽链中，实现了受体激活与膜通道组装的直接偶联。

---

## 5.3 CNL 抗病小体的变构激活与钙通道机制：拟南芥 ZAR1 与小麦 Sr35

单体型 CNL 的代表成员——拟南芥 **ZAR1（HOPZ-ACTIVATED RESISTANCE 1）**是首个获得完整激活路径高分辨结构的植物抗病小体模型。

从细胞生理稳态角度审视，每个健康叶肉细胞质中均组成型表达数百至上千个 `ZAR1` 单体分子，每个分子均携带具备膜穿孔潜能的 N 端两亲性螺旋。若受体仅依赖单一构象锁维持静息态，生理温度下的分子热涨落或局部构象扰动便可能诱发自发成孔，导致健康细胞非特异裂解死亡；反之，若自抑制界面过于刚性而难以解离，又将延误对侵入效应子的快速响应。植物 NLR 通过精巧的**“配体触发核苷酸释放—三磷酸核苷酸结合寡聚”两步顺序变构校验机制**解决了这一稳态安全问题（图 5.1 左路）。

该识别通路直接承接 [Ch04](../part2-组织边界与表面感知/ch04-表面模式识别与早期信号.md) 所述的细胞质类受体激酶网络：十字花科黑腐病病原菌——**野油菜黄单胞菌（*Xanthomonas campestris* pv. *campestris*, *Xcc*）**通过 III 型分泌系统向拟南芥细胞注入效应子 **AvrAC**（一种尿苷 5'-单磷酸转移酶）。`AvrAC` 旨在尿苷酰化修饰免疫核心激酶 `BIK1` 以阻断其磷酸化转导；而拟南芥演化出与 `BIK1` 高度同源的假激酶诱饵蛋白 **PBL2**。当 `AvrAC` 同步修饰 `PBL2` 生成尿苷酰化产物 **`PBL2^UMP^`** 时，该修饰产物即成为激活 `ZAR1` 的特异内源危险信号（Feng et al., 2012; Wang et al., 2015）。

2019 年，柴继杰团队与周俭民团队合作利用单颗粒冷冻电镜解析了拟南芥 `ZAR1` 从静息态、预激中间态到五聚体激活态的三个连续高分辨结构（Wang et al., 2019a, 2019b）；2022 年，柴继杰团队与 Paul Schulze-Lefert 团队进一步在单子叶小麦抗秆锈病受体 `Sr35` 中解析出高度一致的五重对称抗病小体结构（Förderer et al., 2022；图 5.2 展示了冷冻电镜从单颗粒原始图像、二维分类平均到三维原子模型重构的完整结构证据）：

![Förderer, Chai & Schulze-Lefert 2022 图1：小麦Sr35-AvrSr35五聚体抗病小体的冷冻电镜单颗粒图像与三维原子结构](../assets/images/papers/forderer2022-nature-sr35-fig1.png){: .paper-figure }

*图 5.2 冷冻电镜解析五聚体抗病小体的流程与三维结构特征：以小麦 Sr35–AvrSr35 复合体为例。原图出自柴继杰与 Paul Schulze-Lefert 团队 Förderer et al. (2022) Nature Fig. 1（DOI: 10.1038/s41586-022-05231-w，CC BY 4.0）。**读图要点**：沿结构生物学单颗粒重构流程依次判读三个面板——① **面板 a**：玻璃态薄冰层中直接拍摄的抗病小体单颗粒原始冷冻电镜显微照片，可直接观察到大量呈五重辐射对称的轮盘状单分子颗粒；② **面板 b**：对数万个相同取向颗粒进行对齐叠加与信噪比增强后获得的 **二维分类平均图像（2D class averages）**，清晰呈现俯视图的五片轮辐与侧视图中央突出的漏斗状结构；③ **面板 c**：重构所得三维电子密度图（上排）与原子结构模型（下排，自左向右依次为底视图、顶视图与侧视图）：外周绿色结构域为直接结合于紫色 `LRR` 内凹面的 5 个秆锈菌效应子 `AvrSr35`，中圈粉色/青色/深紫色核心为 `NB-ARC（NBD-HD1-WHD）` 寡聚轮盘，中央米黄色圆柱束即为向外翻折并准备插入质膜脂双层的 **5 根 N 端 `CC` 结构域 `α1` 成孔螺旋**。*

综合三态高分辨结构，`ZAR1` 的变构激活按以下三步顺序推进：

1. **状态 ①（静息自抑制态）：结合 `ADP` 锁定构象，N 端 `α1` 螺旋包埋于内部**  
   无病原侵染时，`ZAR1` 通过 C 端弯月形 LRR 结构域与假激酶衔接蛋白 **RKS1** 形成组成型异源二聚体。此时中央 `NB-ARC` 结合口袋内紧密结合一分子 **`ADP`**，通过多结构域间的分子内相互作用维持紧凑折叠状态，并将具有膜活性的 N 端 **`α1` 两亲性螺旋**包埋于 `CC` 域与其他亚结构域之间的疏水腔内，隔绝其与质膜的接触。
2. **状态 ②（配体诱导预激中间态）：`PBL2^UMP^` 变构挤出 `ADP`，解除第一重自抑制**  
   当尿苷酰化诱饵 `PBL2^UMP^` 特异结合于 `RKS1` 时，其共价修饰的尿苷单磷酸基团诱导 `RKS1` 激活段构象稳定并顶推 `ZAR1` 的 **`NBD` 亚域**，驱动 `NBD` 相对 `HD1–WHD` 发生约 60° 的向外旋转，从而破坏核苷酸结合口袋并促使 **`ADP` 解离释放**。  
   **这一中间态体现了严格的变构安全设计**：释放 `ADP` 后的 `ZAR1–RKS1–PBL2^UMP^` 三元复合体仍处于无活性的单体状态，尚未暴露成孔螺旋。唯有同时满足“效应子修饰诱饵触发 `ADP` 释放”与“胞质高浓度 `ATP/dATP` 结合”两项条件，受体方可进入寡聚化阶段。
3. **状态 ③（核苷酸驱动五聚体激活态）：结合 `ATP / dATP` 组装轮盘并外翻 `α1` 螺旋成孔**  
   细胞质内毫摩尔级的 **`ATP` 或 `dATP`** 随即填入排空的核苷酸结合口袋，驱动 `WHD` 亚域相对 `HD1` 发生逾 180° 的大幅构象翻转，彻底暴露先前被遮蔽的寡聚化接触界面。**5 组 `ZAR1–RKS1–PBL2^UMP^` 异源三聚体**迅速横向组装为分子量约 **900 kDa** 的五重对称轮盘状抗病小体。在轮盘合拢过程中，各亚基的 `CC` 结构域发生折叠重排，5 根 N 端 **`α1` 两亲性螺旋**同步向外翻折并聚拢形成内壁富集酸性负电荷残基的**漏斗状跨膜孔道（funnel-shaped pore）**，直接插入细胞质膜脂双层。

在获得上述冷冻电镜结构后，紧随其后的关键科学求证在于：**冷冻电镜解析出的跨膜漏斗结构究竟是本身具备离子传导活性的功能性通道，还是仅作为膜锚定支架招募其他未知质膜蛋白诱发细胞死亡？**

2021 年，毕国志、周俭民与陈宇航合作团队通过体外重构电生理与精准点突变遗传学完成了这一因果闭环验证（Bi et al., 2021）：

- 研究团队将纯化的激活态 `ZAR1` 抗病小体直接重构入**不含任何其他植物内源蛋白的人工平面脂双层（planar lipid bilayer）**，并在非洲爪蟾卵母细胞异源体系中同步开展双电极电压钳记录，直接测得稳定的单通道阳离子跨膜电流，证实激活态 `ZAR1` 抗病小体本身即为功能完备的**钙通透性阳离子通道（Ca²⁺-permeable cation channel）**。
- 更具决定性意义的证据来自孔道内壁选择性过滤环的点突变对照：在五聚体漏斗状孔道最狭窄的胞质侧入口处，5 个亚基的 **第 11 位谷氨酸（`Glu11`）** 侧链羧基共同围成一圈负电荷环以吸引二价阳离子。将该位点突变为中性丙氨酸（**`ZAR1^E11A^`**）后，蓝色非变性电泳证实突变蛋白**仍能正常组装为约 900 kDa 的五聚体复合体**，活细胞显微成像亦证实其**仍能正常锚定于质膜**；然而平面脂双层记录显示其跨膜 `Ca²⁺` 电流完全消失，且转基因回补植株在接种携带 `AvrAC` 的黑腐病菌后，活性氧爆发、超敏细胞死亡与病原菌生长限制表型**同步彻底丧失**。

从原子分辨率的三态连续构象、无蛋白纯脂双层中的单通道电流，到孔道内壁单氨基酸替换引发的整株抗病表型丧失，上述证据链完整确立了 CNL 抗病小体作为自组装免疫钙通道的分子机制。

??? note "专题拓展 5.2：单子叶小麦 Sr35 对秆锈菌效应子的直接识别与受体工程改造"
    拟南芥 `ZAR1` 通过“假激酶 `RKS1` ＋ 诱饵激酶 `PBL2`”间接识别病原效应子的酶学修饰产物；那么禾本科主粮作物中的单体型 CNL 是否采用相同机制？2022 年，柴继杰、Paul Schulze-Lefert 团队与刘志杰、陈宇航团队同期独立解析了小麦抗秆锈病受体 **`Sr35`**（可赋予小麦对高毒力秆锈菌生理小种 Ug99 的完全抗性）与效应子 **`AvrSr35`** 复合体的冷冻电镜结构（Förderer et al., 2022; Zhao et al., 2022）（参见图 5.2）。结构表明：`Sr35` 无需任何宿主中间衔接蛋白，而是通过自身 C 端弯月形 **LRR 结构域高度多态化的内凹表面**直接结合 `AvrSr35`；效应子结合引发空间位阻碰撞，同样驱动 `ADP → ATP` 交换、**五聚体轮盘组装**及 N 端 `α1` 螺旋外翻形成质膜钙通道。在此结构指导下，研究者选取原本无法识别 `AvrSr35` 的大麦感病同源蛋白 `HvMLA10` 与 `HvMLA13`，仅针对其 LRR 配体结合界面替换少数关键氨基酸残基，即成功赋予这些受体识别 `AvrSr35` 并启动免疫应答的新功能。这一成果证实单子叶与双子叶植物历经逾一亿五千万年分化，仍共享高度保守的五聚体 CNL 钙通道执行底座，并为基于结构的抗病受体理性设计提供了直接范例。

---

## 5.4 TNL 四聚体全酶催化与 EDS1–RNL 双分支信号转导

与具备 N 端成孔螺旋的 CNL 相比，在双子叶植物基因组中占比极高的另一大类胞内受体——**TNL（如拟南芥 `RPP1`、`RPS4`，以及烟草 `ROQ1` 与抗烟草花叶病毒受体 `N`）**呈现出截然不同的结构特征：其 N 端不含 `CC` 结构域与两亲性跨膜螺旋，而是由球状的 **`TIR` 结构域**构成，因而无法直接在质膜上组装离子孔道。

与此同时，经典遗传学筛选早已确立一条严格规律：**几乎所有 TNL 受体的下游信号输出——无论是抗病基因转录还是超敏细胞死亡——均绝对依赖脂酶样蛋白 `EDS1`（ENHANCED DISEASE SUSCEPTIBILITY 1）**。然而序列与突变功能回补分析显示，尽管 `EDS1` 及其专一异源二聚化伴侣 **`PAD4`** 和 **`SAG101`** 具有 α/β 水解酶（脂肪酶）折叠骨架，将三者催化三联体中的丝氨酸等活性残基全部突变后，其在植物体内的免疫信号转导功能依然完全正常。这表明 `EDS1` 家族并非通过水解脂质底物发挥功能。

**缺乏成孔结构域的上游 TNL 受体，究竟通过何种分子机制激活下游非催化性的 `EDS1` 异源二聚体？**

### 5.4.1 寡聚化诱导的 TIR 结构域复合 NADase 活性中心组装

2019 年至 2020 年间，生物化学与结构生物学研究率先揭示了上半程机制：长期被视作单纯蛋白—蛋白相互作用支架的植物 TIR 结构域，在发生寡聚化后实则具备**水解辅酶 `NAD⁺` 的催化酶活性（NADase）**（Horsefield et al., 2019; Wan et al., 2019）。随后解析的拟南芥 **`RPP1–ATR1`** 与本氏烟草 **`ROQ1–XopQ`** 激活态抗病小体冷冻电镜结构（Ma et al., 2020; Martin et al., 2020），进一步阐明了四聚化构象重排如何精确控制 TIR 催化活性的开启（图 5.3 与图 5.4 阶段 ①）：

![Locci & Parker 2024 图2：TNL催化生成的两类核糖基化核苷酸化学结构与EDS1-RNL双分支信号通路](../assets/images/papers/locci-parker-2024-openbiol-fig2.jpg){: .paper-figure }

*图 5.3 TNL 四聚体全酶催化生成的两类核糖基化核苷酸信使化学结构及其与细胞表面免疫在 EDS1–RNL 节点的汇流。原图出自 Jane E. Parker 团队 Locci & Parker (2024) Open Biology Fig. 2（DOI: 10.1098/rsob.230387，CC BY 4.0）。**读图要点**：① **最右侧化学结构式**对比了两类核苷酸信使的分子骨架——粉色星标所示小分子量信使 `pRib-AMP / pRib-ADP` 由磷酸核糖基共价连接单分子腺苷磷酸构成，青色星标所示大分子量信使 `di-ADPR / ADPr-ATP` 则额外携带有完整的腺苷二磷酸/三磷酸基团；② **细胞中央与左右分支**展示了信号分流路径：四聚化的 TNL 全酶合成粉色 `pRib-AMP/ADP` 特异结合左支 `EDS1–PAD4` 异源二聚体并招募激活 `ADR1`，合成青色 `di-ADPR/ADPr-ATP` 特异结合右支 `EDS1–SAG101` 异源二聚体并招募激活 `NRG1`，进而由两类辅助 RNL 在质膜形成钙离子通道并驱动核内转录重编程；③ **左上角粉色跨膜受体（`RLP–SOBIR1–BAK1` 与 `RLK–BAK1`）**表明细胞表面模式识别不仅转录诱导 `TNL/TIR` 表达，还可通过特定胞质激酶汇入左支 `EDS1–PAD4–ADR1` 枢纽以放大免疫输出。*

![TNL四聚体全酶激活、核苷酸第二信使分流与EDS1-RNL辅助抗病小体信号通路示意图](../assets/images/textbook/ch05-tnl-eds1-rnl-pathway.svg)

*图 5.4 TNL–EDS1–RNL 双分支信号转导拓扑与禾本科谱系共丢失规律示意图。对照上方图 5.3 梳理三个连续功能阶段：“阶段 ① TNL 四聚体全酶组装与催化 → 阶段 ② EDS1 异源二聚体口袋对两类信使的空间选择性识别 → 阶段 ③ RNL 质膜钙通道分流及禾本科单子叶植物基因模块协同丢失”（基于 Huang et al., 2022、Jia et al., 2022 与 Locci & Parker, 2024 综合整理绘制）。*

- 在静息单体状态下，单个 TNL 蛋白的 TIR 结构域催化裂隙处于封闭构象，完全不表现 `NAD⁺` 切割活性，从而避免稳态下消耗胞内辅酶库；
- 当病原效应子被 C 端 LRR 结构域及特化的 **C 端果冻卷/Ig 样结构域（`C-JID`）**协同识别结合后，结合了 `ATP` 的 4 个 TNL 亚基通过中央 `NB-ARC` 轮盘组装成**四重对称的四聚体抗病小体（4×）**；
- 在四聚体轮盘上方，4 个 N 端 TIR 结构域并非维持四重旋转对称，而是发生构象扭转，两两配对形成**两对“头对尾（head-to-tail）”排布的非对称同源二聚体**。前一 TIR 亚基的 `BB-loop` 环嵌入相邻 TIR 亚基的催化裂隙边缘，变构稳定并开放 **2 个完整的复合酶活性中心**（将该活性中心保守催化谷氨酸突变为丙氨酸，可完全阻断下游 ETI 应答，尽管受体仍能组装四聚体）。

### 5.4.2 核糖基化核苷酸第二信使对 EDS1–RNL 双通路的特异激活与单子叶共演化

早期研究曾推测 TIR 结构域可能通过大量耗竭胞内 `NAD⁺` 直接引发代谢崩溃性死亡；但定量代谢测定显示，植物 TNL 激活期间叶片总 `NAD⁺` 水平并无显著枯竭即可触发强烈免疫应答，提示 TIR 全酶催化生成的是痕量高效的内源**化学第二信使**。

2022 年，柴继杰团队与 Jane E. Parker 团队合作在 *Science* 同期发表两篇研究论文，利用昆虫细胞共表达体系实现受体亲和捕获并结合高分辨冷冻电镜与质谱解析（实验设计详见 5.6 节），成功鉴定出隐藏在复杂代谢背景中的两类核糖基化核苷酸信使，完整阐明了 `EDS1–RNL` 双分支通路的特异激活机制（Huang et al., 2022; Jia et al., 2022）（图 5.3 与图 5.4 阶段 ②–③）：

1. **小分子量信使（`pRib-AMP / pRib-ADP`）→ 特异结合 `EDS1–PAD4` → 招募激活 `ADR1`（转录抗病主干支路）**：  
   激活态 TIR 全酶催化 `NAD⁺` 的磷酸核糖基团转移至 `ATP` 或 `ADP`（或经 `ADPr-ATP` 进一步水解），生成分子量较小的 **`pRib-AMP` 与 `pRib-ADP`**。该类小分子契合 **`EDS1–PAD4`** 异源二聚体界面处较为紧凑的碱性带正电结合口袋，结合后诱导 `PAD4` C 端 α-螺旋束向外发生变构位移，暴露出招募下游辅助 RNL **`ADR1` 家族（`ADR1 / ADR1-L1 / ADR1-L2`）**的对接表面。激活后的 `ADR1` 寡聚并在质膜形成通量适度的 **钙通透性阳离子通道**（Jacob et al., 2021），强力驱动核内转录因子 `SARD1 / CBP60g` 激活水杨酸生物合成并系统性增强表面 PTI 防御基因表达——**即使在不伴随宏观叶片坏死斑的条件下，该支路亦可有效抑制病原体增殖**。
2. **大分子量信使（`ADPr-ATP / di-ADPR`）→ 特异结合 `EDS1–SAG101` → 招募激活 `NRG1`（超敏细胞死亡支路）**：  
   TIR 全酶同时催化生成携带额外腺苷二磷酸基团的大分子量产物 **`ADPr-ATP`（及二腺苷二磷酸核糖 `di-ADPR`）**。由于体积较大，该分子因空间位阻无法进入 `EDS1–PAD4` 的狭窄口袋，却能精确适配 **`EDS1–SAG101`** 异源二聚体内部更为宽敞的结合腔，特异诱导 `SAG101` C 端构象重排并专一招募另一类辅助 RNL **`NRG1.1 / NRG1.2`**。激活的 `NRG1` 在质膜组装高通量 **`CC~R~` 钙离子孔道**（Jacob et al., 2021），引发剧烈胞质钙内流并迅速执行**超敏反应程序性细胞死亡（HR）**。

**上述生化机制还为植物比较基因组学中的一项长期演化规律提供了清晰的分子解释：**  
全基因组比较分析表明，在**水稻、小麦、玉米、大麦等所有禾本科单子叶作物**中，双子叶植物高度扩增的 **`TNL` 基因亚家族发生了整体丢失**；与此同时，**`SAG101`** 与 **`NRG1`** 基因亦在禾本科谱系中同步缺失，唯独 **`EDS1`、`PAD4` 与 `ADR1` 三个核心基因在所有被子植物（含全部禾本科主粮作物）中均得到严格保留**（Lapin et al., 2022）。

对照图 5.3 与图 5.4 的通路拓扑即可明确其共演化逻辑：`SAG101` 与 `NRG1` 的核心功能是专一感知全长 `TNL` 催化生成的 `ADPr-ATP / di-ADPR` 并执行 HR 细胞死亡——当禾本科祖先丢失上游 `TNL` 受体后，专司该分支的下游 `SAG101–NRG1` 模块失去选择压力而发生协同进化丢失；相反，禾本科基因组中仍保留有多个编码孤立截短 **TIR 结构域蛋白**的基因（在病原或逆境诱导下仍可寡聚合成 `pRib-AMP/ADP`），加之部分细胞表面受体（PRR）与部分 CNL 通路亦需汇入 **`EDS1–PAD4–ADR1`** 节点放大水杨酸与系统抗性，该核心转录防御支路因此在单、双子叶植物中均受到强烈的纯化选择保留。

??? note "专题拓展 5.3：TIR 结构域的 2',3'-cAMP/cGMP 合成酶活性与截短型负调控变体 NRG1.3"
    - **TIR 结构域的双重酶学活性**：2022 年柴继杰、于晓与 Jane E. Parker 等合作团队在 *Cell* 报道，无论是全长 TNL 还是禾本科植物保留的孤立 TIR 结构域蛋白（如二穗短柄草 `BdTIR`、拟南芥 `RBA1`），除组装为四聚体发挥 `NADase` 活性外，还可进一步排列形成原丝状（protofilament）高阶聚合体，直接结合并切割双链 **RNA 或 DNA** 链，催化生成非经典环核苷酸信使 **`2',3'-cAMP` 与 `2',3'-cGMP`**（Yu et al., 2022）。该类环核苷酸可促进细胞质应激颗粒（stress granules）组装，与 `NADase` 衍生的核糖基化核苷酸通路协同强化免疫细胞死亡应答。
    - **截短型变体 `NRG1.3` 的竞争性负调控机制**：由于全长 `NRG1.1/1.2` 成孔活性极强，微量信号渗漏即可能危及周围健康组织。拟南芥基因组在串联基因簇中保留了一个天然缺失 N 端成孔螺旋区的截短型变体 **`NRG1.3`**——该蛋白保留了与激活态 `EDS1–SAG101` 复合体结合的界面，却因缺乏 N 端 `CC~R~` 结构域而无法在质膜打孔，从而通过竞争性占据 `EDS1–SAG101` 结合位点提高细胞死亡激活阈值，防止免疫应答失控扩散（Wu et al., 2022）。

---

## 5.5 NLR 功能分工的演化：成对受体与 NRC 免疫受体网络

在理解单体型 CNL（`ZAR1`、`Sr35`）与催化型 TNL 的激活机制后，另一项核心演化问题随之浮现：**为何在众多植物物种中，自然选择倾向于将“效应子识别”与“跨膜孔道组装”两项功能拆分至两个独立的 NLR 蛋白中协同执行？**

从蛋白质演化的结构—功能权衡（trade-off）分析：若单一 NLR 蛋白既要在 C 端识别面承受高强度正选择以追踪快速变异的病原效应子，又必须严格维持中央 `NB-ARC` 寡聚界面与 N 端 `α1` 成孔螺旋的精细自抑制构象，则识别区的氨基酸突变或外源结构域插入极易破坏分子内自抑制锁，诱发致死性的组成型自激活（autoactivity）。将**感知型 NLR（Sensor）**与**辅助/执行型 NLR（Helper/Executor）**在物理上解耦后，感知型 NLR 退化丧失了 N 端成孔活性，得以在不引发自发穿孔的前提下自由演化识别界面甚至整合外源诱饵结构域；而辅助型 NLR 则退居下游，在强纯化选择下长期维持高度稳定的跨膜通道组装能力（Sophien Kamoun 团队提出的这一三阶段演化模型见图 5.5）。

![Adachi & Kamoun 2019 图12：植物CC-NLR从单体型经一对一成对型向多对多网络演化的模型与MADA基序分工](../assets/images/papers/adachi2019-elife49956-fig12.jpg){: .paper-figure }

*图 5.5 植物 CC-NLR 从单体型（Singleton）经一对一成对型（Pair）向多对多网络（Network）演化的功能特化模型。原图出自 Sophien Kamoun 团队 Adachi et al. (2019) eLife Fig. 12（DOI: 10.7554/eLife.49956，CC BY 4.0）。**读图要点**：沿底部演化时间轴（`Time: Specialization → Diversification`）审视功能解耦过程——最左侧祖先型 **Singleton NLR**（上蓝下红双色圆）由单一蛋白兼任效应子识别与质膜成孔；功能分化后，上排深蓝色 **Sensor NLR** 退化丧失了 N 端成孔 `MADA` 基序，并可灵活整合外源宿主诱饵结构域（`Degenerated MADA motif + domain integration`）以扩展病原效应子识别谱；下排深红色 **Helper NLR** 则严格保留最前端保守的 `MADA` 两亲性成孔螺旋，专职执行下游质膜孔道组装。*

在被子植物中，这种功能解耦主要呈现为两类组织形式：

### 5.5.1 头对头成对 NLR 基因簇与整合诱饵结构域（ID）

在水稻抗稻瘟病成对受体 **`RGA5 / RGA4`**、**`Pik-1 / Pik-2`** 以及拟南芥 **`RRS1 / RPS4`** 中，编码感知型受体与执行型受体的两个基因在染色体上常以“头对头（head-to-head）”反向串联方式紧密连锁，共享同一段双向启动子区以实现等化学计量协同转录（Cesari et al., 2014）：

- 以水稻 `RGA5 / RGA4` 为例，执行型蛋白 `RGA4` 单独表达时即表现出组成型自激活成孔活性，稳态下依赖感知型搭档 `RGA5` 与之形成异源复合体维持负调控抑制；与此同时，`RGA5` 在其 C 端直接融合了一个稻瘟菌效应子常靶向攻击的宿主蛋白模块——**重金属相关结构域（HMA，即整合结构域 Integrated Domain, ID）**。当稻瘟菌效应子 `AVR-Pia` 进入胞质并特异结合 `RGA5` 的 HMA 诱饵域时，异源复合体构象改变解除对 `RGA4` 的抑制，释放 `RGA4` 启动抗病与细胞死亡应答（Cesari et al., 2013）。类似地，拟南芥感知型受体 `RRS1` 在 C 端整合了 **WRKY 转录因子结构域**，专一监测青枯菌乙酰转移酶效应子 `PopP2` 或丁香假单胞菌效应子 `AvrRps4` 对 WRKY 转录因子的修饰攻击，进而激活配对的 `RPS4`（Le Roux et al., 2015; Sarris et al., 2015；整合诱饵的演化与攻防博弈详见 [Ch10 植物的识别智慧](../part4-攻防博弈与多元对手/ch10-植物的识别智慧.md)）。

### 5.5.2 瞬时激活与解离机制：茄科辅助受体 NbNRC2 的同源六聚体组装 {#nrc-hexamer}

在番茄、马铃薯、辣椒、本氏烟草等茄科植物中，一对一的成对受体进一步扩展为规模庞大的**“多对多”免疫受体网络——NRC（NLR-REQUIRED FOR CELL DEATH）网络**（Wu et al., 2017; Adachi et al., 2019）。马铃薯抗马铃薯 X 病毒受体 `Rx`、抗晚疫病受体 `Rpi-blb2`、番茄抗斑萎病毒受体 `Sw-5b` 及抗根结线虫受体 `Mi-1.2` 等数十种序列差异显著的感知型 CNL，均汇聚依赖下游 **`NRC2 / NRC3 / NRC4`** 少数几个核心辅助 CNL 执行成孔输出。

这一网络拓扑曾引发一项关键结构生物学疑问：**若参照 `ZAR1` 的五聚体轮盘组装模式，假设上游感知型受体 `Rx` 需与下游辅助受体 `NRC2` 共同嵌入同一异源寡聚轮盘中，序列高度保守的 `NRC2` 亚基侧向结合界面如何同时在几何与静电互补性上兼容数十种结构差异巨大的感知型 NLR？**

2024 年，本氏烟草 **`NbNRC2`** 静息态与激活态冷冻电镜结构的解析揭示了其内在组装逻辑——**“瞬时激活与解离（Activation-and-release）”同源六聚体机制**（Selvaraj et al., 2024; Madhuprakash et al., 2024）（图 5.6）：

1. **稳态自抑制同源二聚体**：无病原刺激时，两个结合 `ADP` 的 `NbNRC2` 单体通过特定界面相互锁定，形成稳定的自抑制**同源二聚体**，防止自发寡聚（马铃薯白线虫分泌的免疫抑制效应子 `SS15` 正是通过直接结合 `NRC2` 的 `NB-ARC` 铰链区阻止其构象重排，从而阻断下游免疫输出；Derevnina et al., 2021）；
2. **上游感知受体瞬时触发后解离，驱动纯同源六聚体组装**：当感知型受体 `Rx` 识别马铃薯 X 病毒外壳蛋白（CP）被激活后，瞬时作用于 `NbNRC2` 促使其自抑制二聚体解离并完成核苷酸交换，随后 **`Rx` 即行解离，并不整合进入最终的抗病小体复合体**。被激活的 `NbNRC2` 单体继而发生自组装，由 **6 个全同的 `NbNRC2` 亚基围合成纯同源六聚体轮盘（6×）**，外翻 6 根 N 端 `α1` 螺旋插入质膜构建钙离子通道。

![Madhuprakash, Chai & Kamoun 2024 图4：NbNRC2同源六聚体与ZAR1五聚体、Sr35五聚体的冷冻电镜原子结构及中央孔径对比](../assets/images/papers/madhuprakash-2024-sciadv-fig4.jpg){: .paper-figure }

*图 5.6 本氏烟草辅助受体 NbNRC2 同源六聚体与拟南芥 ZAR1 五聚体、小麦 Sr35 五聚体的冷冻电镜原子结构及中央孔径横向比较。原图出自柴继杰与 Sophien Kamoun 团队 Madhuprakash et al. (2024) Science Advances Fig. 4（DOI: 10.1126/sciadv.adr2594，CC BY 4.0）。**读图要点**：对比三尊激活态 CNL 抗病小体的真实原子模型——① **面板 A 上排（轮盘顶视图）**：数算外周紫蓝色 `LRR` 轮辐可见，`NRC2` 由 **6 个全同亚基** 组装为六重对称轮盘，而右侧 `ZAR1` 与 `Sr35` 均由 **5 个亚基** 组装为五重对称轮盘；对照 **面板 A 下排与面板 B**，单个激活态亚基内部 `CC（天蓝）—WHD（粉红）—HD1（深绿）—NB（黄绿）—LRR（浅紫）` 的空间折叠构象高度保守，仅亚基间排布夹角由 75° 微调至 85° 以容纳第 6 个亚基；② **面板 E（CC pore 与 NB pore 中央孔道截面）**：由 6 根 `α1` 螺旋围合的 `NRC2` 中央跨膜孔道内径扩展至 **19 Å**，显著大于 5 根螺旋围合的 `ZAR1`（**12 Å**）与 `Sr35`（**17 Å**）。*

这一“瞬时激活与解离”机制具有显著的网络演化优势：由于终末成孔复合体完全由 `NbNRC2` 同源亚基自组装而成，其寡聚界面无需迁就上游数十种感知型 NLR 的结构变异。同时，这一发现也修正了早期认识：**CNL 抗病小体的寡聚化学计量并非固定为五聚体——单体型 `ZAR1` 与 `Sr35` 形成五聚体，而同属 CNL 谱系的辅助型 `NbNRC2` 则形成同源六聚体**（相关的蓝色非变性电泳与叶片 HR 原图逐面板判读见 [Ch23](../part7-实验逻辑与研究技术/ch23-遗传学与免疫表型研究技术.md#case-hr-assembly)）。

??? note "专题拓展 5.4：辅助 NLR 抗病小体超分子簇（Ge et al., 2026）与蛋白酶可控抗病工程（Wang et al., 2025）"
    - **质膜上的高阶抗病小体簇（Resistosome Clusters）**：2026 年 Ge 等人在 *Nature* 报道，拟南芥监测 `MPK4` 级联完整性的 CNL 受体 `SUMM2` 激活后，可驱动 `EDS1–PAD4` 与辅助 RNL `ADR1-L1` 在质膜微区进一步聚集组装为高阶的**辅助 NLR 抗病小体超分子簇**（Ge et al., 2026）。质膜局部微区内通道复合体的聚集密度，可能是调控跨膜钙内流幅值、进而决定细胞仅启动温和防御转录还是跨越阈值执行超敏细胞死亡的关键生物物理机制。
    - **自激活 NLR 的蛋白酶可控化逆向工程改造**：传统 NLR 识别谱改造常受困于突变体易产生组成型自激活致死表型。2025 年 Wang 等人在 *Nature* 提出了一项逆向合成生物学策略：直接以强效自激活 NLR 变体作为信号输出底盘，通过融合分子内抑制结构域将其锁定于静息态，并在连接区段嵌入特定植物病毒或细菌效应蛋白酶特异识别的切割序列——无病原侵染时融合受体维持严格抑制而不影响植株生长，一旦携带对应蛋白酶的病原体侵入细胞切割连接肽，受体即解除抑制组装抗病小体，实现可编程的广谱抗病性（Wang et al., 2025；工程设计策略详见 [Ch24 从基础到抗病育种](../part8-抗病工程与未来展望/ch24-从基础到抗病育种.md)）。

---

## 5.6 经典研究范式解析：痕量内源免疫第二信使的受体亲和捕获鉴定

在近十年植物免疫生物化学研究中，2022 年对 `pRib-AMP/ADP` 与 `ADPr-ATP/di-ADPR` 两类生理第二信使的结构鉴定，集中体现了实验设计逻辑在突破技术瓶颈中的决定性作用：

!!! example "经典实验解析：Huang et al. (2022, Science) 与 Jia et al. (2022, Science) —— 基于受体复合体亲和捕获鉴定 TIR 催化小分子信使"
    - **前期研究面临的技术瓶颈**：2019 年发现植物 TIR 结构域具备 `NADase` 活性后，多个实验室在体外将纯化 TIR 蛋白与 `NAD⁺` 孵育并进行液质联用分析，检测到大量烟酰胺（Nam）、腺苷二磷酸核糖（ADPR）及变体环化 ADPR（`v-cADPR`）等主产物；然而将这些高丰度产物纯品直接加入纯化的 `EDS1–PAD4` 或 `EDS1–SAG101` 蛋白体系中，**均无法诱导其构象激活或招募下游 RNL**。原因在于真正具备生理活性的核苷酸信使在细胞内丰度极低且化学性质不稳定，在粗提液中易被高出数个数量级的常规初级代谢物及非特异水解副产物完全掩盖。
    - **实验破局策略（异源共表达与受体亲和捕获）**：柴继杰团队与 Jane E. Parker 团队摒弃了从体外反应粗提液中盲目分离痕量组分的常规路径，转而依据配体—受体高亲和力特异结合原理设计实验：**既然真正的生理第二信使必然以高亲和力特异结合于下游 `EDS1–PAD4` 或 `EDS1–SAG101` 的配体口袋中，研究团队遂将激活态植物 TIR 蛋白（加效应子）与 `EDS1–PAD4`（或 `EDS1–SAG101`）在昆虫细胞内共表达，待活细胞内完成酶促合成与受体结合后，直接亲和纯化 `EDS1` 异源二聚体以富集其结合口袋内捕获的内源小分子。**
    - **三重正交证据链闭环**：
        1. 对昆虫细胞共表达纯化获得的激活态 `EDS1–PAD4` 与 `EDS1–SAG101` 复合体直接开展近 2 Å 超高分辨率冷冻电镜重构——在两类异源二聚体内部正电口袋中直接观测到分子体积显著不同的清晰配体电子密度；
        2. 将纯化的受体复合体加热变性，释放出经受体口袋高度纯化富集的内源配体，通过高分辨串联质谱（LC-HRMS/MS）精确解析出 `pRib-AMP/ADP` 与 `ADPr-ATP/di-ADPR` 的分子式与共价连接结构；
        3. 在无任何 TIR 蛋白参与的纯体外生化体系中，利用化学或酶法从头合成上述纯品化合物，证实纳摩尔级浓度的合成配体即可充分、特异地驱动 `EDS1–PAD4–ADR1` 与 `EDS1–SAG101–NRG1` 三元复合体组装。这一“靶受体亲和捕获结合冷冻电镜与质谱（receptor-capture cryo-EM & MS）”策略，已成为鉴定未知痕量内源信号配体的经典研究范式。

---

## 5.7 实验设计与读图要点：抗病小体组装与细胞死亡检测的质控准则

（相关实验原图的逐面板判读训练详见 [Ch21](../part7-实验逻辑与研究技术/ch21-蛋白质相互作用研究技术.md) 与 [Ch23](../part7-实验逻辑与研究技术/ch23-遗传学与免疫表型研究技术.md#case-hr-assembly)）

| 实验场景 | 核心科学问题 | 常见实验误区与质控准则 |
| --- | --- | --- |
| **成孔型 NLR（`ZAR1`、`NRC2`、`NRG1` 等）的荧光蛋白或免疫亲和标签融合** | 观察激活前后的亚细胞质膜定位，或亲和纯化抗病小体复合体 | **关键设计禁忌：避免将大分子量标签（如 27 kDa 的 GFP）直接融合于成孔型 NLR 的 N 端。** 激活态抗病小体依赖最前端 N 端 `α1` 两亲性螺旋聚拢插入质膜脂双层；N 端融合大型球状蛋白会产生严重空间位阻，阻断跨膜孔道形成，导致融合蛋白虽正常积累但完全丧失钙通道活性与 HR 表型（假阴性）。标签应优先置于 **C 端**（或经结构验证的内部柔性环），且必须通过缺失突变体的抗病功能回补实验验证融合蛋白的生理活性。 |
| **蓝色非变性聚丙烯酰胺凝胶电泳（BN-PAGE）检测抗病小体寡聚化** | 在本氏烟草瞬时表达或拟南芥内源体系中检测约 700–1,000 kDa 的高阶寡聚复合体条带 | **常见误区 1**：未平行开展还原变性胶（SDS-PAGE）免疫印迹——若某点突变体在 BN-PAGE 高分子量区无条带，必须首先通过 SDS-PAGE 确认其单体总蛋白稳态积累水平与野生型一致，以区分“寡聚化界面受损”与“蛋白折叠不稳定被降解”。<br>**常见误区 2**：取样时间点滞后——若待整片叶片发生宏观干枯坏死后再提取蛋白，受检细胞早已裂解且蛋白发生广泛降解；必须在诱导后寡聚启动但组织尚未大规模崩溃的早期时间窗取样。 |
| **叶片电解质渗漏率（Ion Leakage）定量测定程序性细胞死亡** | 通过电导率仪定量测定质膜通透性改变及破损释放的胞内离子比例 | **常见误区**：仅测定初始孵育液电导率 `C1` 而未测定煮沸全裂解后的总电导率 `C2`——不同基因型叶片厚度与含盐量存在差异，必须计算归一化比值 **`C1 / C2`** 方具备跨基因型可比性；同时需明确“电解质渗漏仅反映质膜完整性丧失，不等同于病原生长受抑”，必须平行开展活菌菌落计数（`CFU`）以区分有效免疫限制与单纯组织坏死。 |

---

## 5.8 进阶推荐阅读

### 里程碑研究原著
- **Wang J, Hu M, Wang J, et al.** Reconstitution and structure of a plant NLR resistosome conferring immunity. *Science*, 2019a, 364: eaav5870.（及同期姊妹篇 **Wang J, Wang J, Hu M, et al.** *Science*, 2019b, 364: eaav5868）—— *植物抗病小体结构生物学的奠基之作，系统解析拟南芥 `ZAR1` 自抑制态、预激中间态与五聚体成孔态的连续变构过程。*
- **Bi G, Su M, Li N, et al.** The ZAR1 resistosome is a calcium-permeable channel triggering plant immune signaling. *Cell*, 2021, 184: 3528–3541. —— *综合运用人工平面脂双层电生理记录与孔道内壁 `Glu11Ala` 点突变，证实 `ZAR1` 抗病小体本身即为钙通透性阳离子通道。*
- **Ma S, Lapin D, Liu L, et al.** Direct pathogen-induced assembly of an NLR immune receptor complex to form a holoenzyme. *Science*, 2020, 369: eabe3069. —— *阐明 TNL 受体 `RPP1` 如何通过效应子诱导的四聚化组装非对称 TIR 二聚体并形成复合 NADase 活性中心。*
- **Huang S, Jia A, Song W, et al.** Identification and receptor mechanism of TIR-catalyzed small molecules in plant immunity. *Science*, 2022, 377: eabq3297.（及同期 **Jia A, Huang S, Song W, et al.** *Science*, 2022, 377: eabq8180）—— *运用受体复合体亲和捕获结合高分辨电镜与质谱，鉴定出 `pRib-AMP/ADP` 与 `ADPr-ATP/di-ADPR` 两类核苷酸免疫第二信使。*

### 权威综述与前沿拓展
- **Adachi H, Derevnina L, Kamoun S.** NLR singletons, pairs, and networks: evolution, assembly, and regulation of the intracellular immunoreceptor circuitry of plants. *Curr Opin Plant Biol*, 2019, 50: 121–131. —— *系统梳理植物 NLR 从单体型、成对型向多对多辅助受体网络演化的经典综述。*
- **Lapin D, Bhandari DD, Parker JE.** Origins and immunity networking functions of EDS1 family proteins. *Annu Rev Phytopathol*, 2022, 60: 253–276. —— *深入评述 `EDS1–PAD4–SAG101` 信号枢纽在种子植物中的起源与谱系共演化规律。*
- **Madhuprakash J, Toghani A, Contreras MP, et al.** A disease resistance protein triggers oligomerization of its NLR helper into a hexameric resistosome to mediate innate immunity. *Sci Adv*, 2024, 10: eadr2594. —— *揭示茄科辅助受体 `NbNRC2` 的同源六聚体抗病小体结构及“瞬时激活与解离”机制。*

---

## 5.9 本章自测与思考

??? question "1. 试评析以下两项关于植物 NLR 受体的陈述是否准确，并给出具体的分子反例加以说明：①“辅助 NLR（Helper NLR）等同于 RNL（ADR1 与 NRG1）”；②“所有 CNL 受体激活后均组装为五聚体抗病小体”。"
    **参考答案与解析：**上述两项陈述均混淆了“结构域谱系分类”与“网络功能角色及具体寡聚化学计量”：① **Helper NLR 是功能角色范畴，并非 RNL 谱系所独有**——在番茄、马铃薯、本氏烟草等茄科植物中承担核心下游信号执行功能的 **`NRC2 / NRC3 / NRC4`** 家族，在功能分工上属于典型的 Helper NLR，但在结构域谱系上则属于携带典型四螺旋束 CC 结构域的 **CNL**；② **CNL 谱系内部存在不同的寡聚化学计量与功能分化**——单体型拟南芥 `ZAR1` 与小麦 `Sr35` 激活后确系组装为**五聚体（5×）**，但茄科辅助型 CNL **`NbNRC2`** 在受上游感知型受体 `Rx` 激活后，自组装形成的是不含感知受体的**同源六聚体（6×）**（Madhuprakash et al., 2024），而众多上游感知型 CNL（如 `Rx` 自身）因 N 端 `MADA` 成孔基序退化并不直接形成跨膜孔道。

??? question "2. 拟南芥 `ZAR1–RKS1` 复合体结合经效应子修饰的诱饵蛋白 `PBL2^UMP^` 后，为何需要先经历一个“释放了 ADP 但仍维持单体状态”的预激中间态，而非一步直接完成跨膜成孔？此外，若将 GFP 荧光标签直接融合于 `ZAR1` 的最 N 端研究其亚细胞定位，会导致何种实验后果？"
    **参考答案与解析：**
    1. **两步顺序变构校验抑制本底自发激活**：激活态抗病小体一旦在质膜形成钙孔道即会触发强烈的离子内流乃至细胞死亡。将“危险配体结合变构挤出 `ADP`（解除第一重抑制）”与“胞内 `ATP/dATP` 填入驱动 `WHD` 翻转暴露寡聚界面（启动五聚化）”拆分为连续两步校验，可有效避免单一受体分子因生理热涨落偶发构象松动而引发非特异成孔伤及健康细胞。
    2. **N 端大型标签产生空间位阻阻断跨膜孔道形成**：`ZAR1` 五聚体依赖各亚基最前端（N 端）向外翻折的 `α1` 两亲性螺旋共同插入质膜脂双层构建漏斗状通道。若在最 N 端直接融合约 27 kDa 的桶状 GFP 蛋白，巨大的空间位阻将阻碍 `α1` 螺旋插入脂双层，导致融合蛋白虽能稳定表达，却完全丧失钙离子通道活性、超敏细胞死亡及抗病功能。因此，成孔型 NLR 的标签应优先置于 C 端，并须经遗传突变体抗病回补实验验证功能完整性。

??? question "3. 同一个 TNL 受体（如 `RPS4`）被激活后，如何借助同一个核心蛋白 `EDS1` 分别调控“抗病基因转录重编程”与“快速超敏细胞死亡（HR）”两条下游通路？若敲除拟南芥的 *SAG101* 基因，植株接种携带对应无毒效应子的病原菌时将呈现何种表型特征？"
    **参考答案与解析：**四聚化的 TNL 全酶通过复合 TIR 活性中心同时催化生成两类分子量不同的核糖基化核苷酸第二信使：**小分子量信使 `pRib-AMP / pRib-ADP`** 特异契合 **`EDS1–PAD4`** 异源二聚体紧凑的结合口袋，招募激活 **`ADR1`** 形成适度通量的钙通道，主要驱动水杨酸合成与系统性抗病基因转录；**大分子量信使 `ADPr-ATP / di-ADPR`** 则特异结合具有宽敞口袋的 **`EDS1–SAG101`** 异源二聚体，专一招募激活 **`NRG1.1/1.2`** 形成高通量钙孔道以快速执行 HR 细胞死亡。因此，单独敲除 *SAG101*（或构建 *nrg1.1 nrg1.2* 双突变体）将阻断 `EDS1–SAG101–NRG1` 细胞死亡支路，使叶片宏观快速 HR 坏死表型显著减弱或消失；但由于 `EDS1–PAD4–ADR1` 转录防御支路依然完好，植株仍能有效限制病原菌增殖，展现出**细胞死亡与细菌生长限制表型的遗传解耦**。

??? question "4. 水稻和小麦基因组中完全缺失 TNL 类抗病基因，为何在逾亿年演化历程中依然严格保留了 `EDS1`、`PAD4` 与 `ADR1` 基因？在抗病分子育种中，若将双子叶拟南芥或烟草的单一 TNL 抗病基因直接单独转入水稻，通常会面临哪些分子障碍？"
    **参考答案与解析：**禾本科单子叶植物祖先在演化过程中发生了通路模块的协同丢失——同步丢失了 **`TNL ＋ SAG101 ＋ NRG1`** 这一专司大分子量核苷酸信使合成与感知的细胞死亡分支；然而禾本科基因组仍编码多种孤立截短的 TIR 结构域蛋白（可合成 `pRib-AMP/ADP`），且部分细胞表面 PRR 与 CNL 通路亦需借道放大水杨酸依赖的基础与系统抗性，故 **`EDS1–PAD4–ADR1`** 核心转录抗病模块受到强烈纯化选择而被完整保留。在跨纲抗病工程中，若仅将双子叶植物的单一 TNL 基因转入水稻，一方面水稻缺乏内源 `SAG101–NRG1` 执行模块，另一方面双子叶 TNL/信使体系与单子叶内源 `EDS1–PAD4–ADR1` 之间的分子互作界面可能存在跨谱系不兼容，往往难以重建完整抗性；相比之下，转移单体型 CNL（如 `Sr35`）或成套共转移兼容的受体—辅助因子模块更具可行性。

??? question "5. 在 `ZAR1^E11A^` 点突变回补植株中，SDS-PAGE 显示蛋白丰度正常，BN-PAGE 显示其仍能组装为约 900 kDa 的五聚体，共聚焦显微镜亦证实其正常定位于质膜，但叶片无电解质渗漏且对病原菌完全感病。从实验逻辑角度分析，为何该突变体比“无法寡聚成环的突变体”更能严格证明抗病小体的钙通道功能？"
    **参考答案与解析：**若某突变直接破坏了五聚体组装或质膜定位，其感病表型仅能证明“五聚体组装及上膜是免疫信号输出的必要条件”，却无法排除竞争性假说——即“五聚体仅作为膜锚定蛋白支架，通过其外周结构域招募其他内源质膜蛋白触发下游信号”。而 `Glu11` 位于五聚体漏斗状跨膜孔道最内侧的选择性咽喉处，`E11A` 点突变完整保留了**单体稳定表达 → 识别 `PBL2^UMP^` → 五聚体轮盘组装 → 插入质膜定位**的全部结构支架特征，唯独选择性消除了流经中央孔道的 **跨膜 `Ca²⁺` 电流**，即导致下游活性氧爆发、HR 与抗病性同步丧失。这种高特异性的功能分离对照直接证实：**经抗病小体中央孔道内流的钙离子流本身即是启动 ETI 信号级联的直接生化触发因素。**

---

## 5.10 参考文献

1. Adachi H, Contreras MP, Harant A, et al. An N-terminal motif in NLR immune receptors is functionally conserved across distantly related plant species. *eLife*, 2019, 8: e49956. DOI: 10.7554/eLife.49956.
2. Adachi H, Derevnina L, Kamoun S. NLR singletons, pairs, and networks: evolution, assembly, and regulation of the intracellular immunoreceptor circuitry of plants. *Curr Opin Plant Biol*, 2019, 50: 121–131.
3. Bent AF, Kunkel BN, Dahlbeck D, et al. *RPS2* of *Arabidopsis thaliana*: a leucine-rich repeat class of plant disease resistance genes. *Science*, 1994, 265: 1856–1860.
4. Bi G, Su M, Li N, et al. The ZAR1 resistosome is a calcium-permeable channel triggering plant immune signaling. *Cell*, 2021, 184: 3528–3541.e12. DOI: 10.1016/j.cell.2021.05.003.
5. Cesari S, Bernoux M, Moncuquet P, et al. A novel conserved mechanism for plant NLR protein pairs: the “integrated decoy” hypothesis. *Front Plant Sci*, 2014, 5: 606.
6. Cesari S, Thouri M, Broz P, et al. The rice resistance protein pair RGA4/RGA5 recognizes the *Magnaporthe oryzae* effectors AVR-Pia and AVR1-CO39 by direct binding. *Plant Cell*, 2013, 25: 1463–1481.
7. Derevnina L, Contreras MP, Adachi H, et al. Plant pathogens convergently evolved to counteract redundant nodes of an NLR immune receptor network. *PLoS Biol*, 2021, 19: e3001136.
8. Feng F, Yang F, Rong W, et al. A *Xanthomonas* uridine 5'-monophosphate transferase inhibits plant immune kinases. *Nature*, 2012, 485: 114–118.
9. Förderer A, Li E, Lawson AW, et al. A wheat resistosome defines common principles of immune receptor channels. *Nature*, 2022, 610: 532–539. DOI: 10.1038/s41586-022-05231-w.
10. Ge D, Ortiz-Morea FA, Xie Y, et al. Assembly of helper NLR resistosome clusters upon activation of a coiled-coil NLR. *Nature*, 2026, 652: 251–258. DOI: 10.1038/s41586-026-10215-1.
11. Horsefield S, Burdett H, Zhang X, et al. NAD⁺ cleavage activity by animal and plant TIR domains in cell death pathways. *Science*, 2019, 365: 793–799.
12. Huang S, Jia A, Song W, et al. Identification and receptor mechanism of TIR-catalyzed small molecules in plant immunity. *Science*, 2022, 377: eabq3297. DOI: 10.1126/science.abq3297.
13. Jacob P, Kim NH, Wu F, et al. Plant immune response activated by *Arabidopsis* RNL receptors that form calcium-permeable channels. *Science*, 2021, 373: 420–425. DOI: 10.1126/science.abg7917.
14. Jia A, Huang S, Song W, et al. TIR-catalyzed ADP-ribosylation reactions produce signaling molecules for plant immunity. *Science*, 2022, 377: eabq8180. DOI: 10.1126/science.abq8180.
15. Jones JDG, Vance RE, Dangl JL. Intracellular innate immune surveillance devices in plants and animals. *Science*, 2016, 354: aaf6395.
16. Lapin D, Bhandari DD, Parker JE. Origins and immunity networking functions of EDS1 family proteins. *Annu Rev Phytopathol*, 2022, 60: 253–276.
17. Le Roux C, Huet G, Jauneau A, et al. A receptor pair with an integrated decoy converts pathogen disabling of transcription factors to immunity. *Cell*, 2015, 161: 1074–1088.
18. Locci F, Parker JE. Plant NLR immunity activation and execution: a biochemical perspective. *Open Biol*, 2024, 14: 230387. DOI: 10.1098/rsob.230387.
19. Ma S, Lapin D, Liu L, et al. Direct pathogen-induced assembly of an NLR immune receptor complex to form a holoenzyme. *Science*, 2020, 369: eabe3069. DOI: 10.1126/science.abe3069.
20. Madhuprakash J, Toghani A, Contreras MP, et al. A disease resistance protein triggers oligomerization of its NLR helper into a hexameric resistosome to mediate innate immunity. *Sci Adv*, 2024, 10: eadr2594. DOI: 10.1126/sciadv.adr2594.
21. Martin R, Qi T, Zhang H, et al. Structure of the activated ROQ1 resistosome directly recognizing the pathogen effector XopQ. *Science*, 2020, 370: eabd9993. DOI: 10.1126/science.abd9993.
22. Sarris PF, Duxbury Z, Huh SU, et al. A plant immune receptor detects pathogen effectors that target WRKY transcription factors. *Cell*, 2015, 161: 1089–1100.
23. Selvaraj M, Toghani A, Pai H, et al. Activation of plant immunity through conversion of a helper NLR homodimer into a resistosome. *PLoS Biol*, 2024, 22: e3002868.
24. Wan L, Essuman K, Anderson RG, et al. TIR domains of plant immune receptors are NAD⁺-cleaving enzymes that promote cell death. *Science*, 2019, 365: 799–803.
25. Wang G, Roux B, Feng F, et al. The decoy substrate of a pathogen effector and a pseudokinase specify pathogen-induced modified-self recognition and immunity in plants. *Cell Host Microbe*, 2015, 18: 285–295.
26. Wang J, Hu M, Wang J, et al. Reconstitution and structure of a plant NLR resistosome conferring immunity. *Science*, 2019a, 364: eaav5870. DOI: 10.1126/science.aav5870.
27. Wang J, Wang J, Hu M, et al. Ligand-triggered allosteric ADP release primes a plant NLR complex. *Science*, 2019b, 364: eaav5868. DOI: 10.1126/science.aav5868.
28. Wang X, Ji C, Wang L, et al. Remodelling autoactive NLRs for broad-spectrum immunity in plants. *Nature*, 2025, 645: 737–745. DOI: 10.1038/s41586-025-09252-z.
29. Whitham S, Dinesh-Kumar SP, Choi D, et al. The product of the tobacco mosaic virus resistance gene *N*: similarity to Toll and the interleukin-1 receptor. *Cell*, 1994, 78: 1101–1115.
30. Wu CH, Abd-El-Haliem A, Bozkurt TO, et al. NLR network mediates immunity to diverse plant pathogens. *Proc Natl Acad Sci USA*, 2017, 114: 8113–8118.
31. Wu Z, Tian L, Liu X, et al. Truncated *Arabidopsis* NLR protein NRG1.3 acts as a negative regulator of immunity. *Plant Physiol*, 2022, 189: 2475–2489.
32. Yu D, Song W, Tan EYJ, et al. TIR domains of plant immune receptors are 2',3'-cAMP/cGMP synthetases mediating cell death. *Cell*, 2022, 185: 2370–2386. DOI: 10.1016/j.cell.2022.04.032.
33. Zhao YB, Liu MX, Chen TT, et al. Pathogen effector AvrSr35 triggers Sr35 resistosome assembly via a direct recognition mechanism. *Sci Adv*, 2022, 8: eabq5108.
