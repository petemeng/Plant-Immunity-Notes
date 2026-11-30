# Ch11 非编码RNA与抗病毒免疫

> *与具有细胞壁及保守表面分子模式的细菌、真菌不同，植物病毒属于严格胞内寄生的极简遗传实体，通常仅由数千个核苷酸组成的基因组与衣壳蛋白构成，并经媒介昆虫口针或机械微伤口直接进入宿主细胞质。面对缺乏细胞外识别靶标的病毒入侵，植物以病毒复制过程中不可避免产生的双链 RNA 为核心分子特征，建立起序列特异的 RNA 沉默防线，并与蛋白质免疫受体及跨界囊泡转运机制协同构成多层次防御网络。*

!!! abstract "本章学习导引"
    **本章围绕植物抗病毒免疫、内源非编码 RNA 稳态调控及跨界 RNA 干扰展开系统阐述：**

    - **抗病毒 RNA 沉默核心通路**：解析植物如何识别病毒复制中间体或二级结构形成的**双链 RNA（`dsRNA`）**，依次经类 Dicer 核酸内切酶（`DCL4 / DCL2 / DCL3`）分级切割、RNA 依赖的 RNA 聚合酶（`RDR1 / RDR6`）次级指数扩增，以及 Argonaute 效应蛋白（`AGO1 / AGO2`）介导的靶标切割与翻译抑制，实现细胞内病毒清除与维管束系统免疫信号传递。
    - **病毒沉默抑制子（VSR）干扰机制与宿主多层反制**：剖析代表性病毒 RNA 沉默抑制子（`P19`、`2b`、`HC-Pro`、`P0`）针对沉默通路各节点的生化阻断策略，阐明宿主基于 `AGO1–miR403–AGO2` 去抑制回路的次级防线，并系统对比胞内 `NLR` 受体（`N`、`Rx`、`Sw-5b`）、质膜激酶 `NIK1` 翻译抑制通路及隐性翻译起始因子（`*eIF4E*`）抗性三大蛋白质抗病毒机制。
    - **内源非编码 RNA 对免疫稳态的精细调控**：阐述 `miR393` 抑制生长素信号促进抗菌防御、`22 nt miR482 / miR2118` 超家族触发相位次级小 RNA（`phasiRNA`）批量维持百余个 `NLR` 转录本静息低表达的增益控制逻辑，以及长链非编码 RNA（如 `ELENA1`）在细胞核内的转录解阻遏功能。
    - **细胞外囊泡与双向跨界 RNA 干扰（`ck-RNAi`）**：探讨病原真菌分泌小 RNA 劫持宿主 `AGO1` 抑制免疫，以及植物利用 `TET8 / PEN1` 标记的细胞外囊泡（`EVs`）与核糖核蛋白复合物反向递送小 RNA 沉默真菌毒力基因的双向互作机制，并介绍由此衍生的宿主诱导基因沉默（`HIGS`）与喷雾诱导基因沉默（`SIGS`）绿色防控技术。

    **阅读建议：**前十章重点讨论蛋白质与蛋白质之间的立体构象识别；本章引入以碱基互补配对为核心的核酸序列特异性免疫范式。建议沿“病毒 `dsRNA` 感知与扩增 → 病毒 `VSR` 干扰与宿主蛋白防线协同 → 内源非编码 RNA 稳态调控 → 跨界小 RNA 转运与应用”的主线阅读，生物分子凝聚体、跨代表观遗传判定标准与胞外囊泡生化质控详见 **「专题拓展」**。基因表达与胞间连丝基础可回顾 [Ch00](../part1-病理舞台与免疫骨架/ch00-细胞分子与侵染基础.md)。

---

## 11.1 抗病毒 RNA 沉默的核心分子通路

从比较免疫学视角审视植物病毒的侵染特征，可以清晰认识宿主表面模式识别体系面临的局限：细菌具有鞭毛蛋白 `flg22` 与延伸因子 `elf18`，真菌具有细胞壁几丁质多糖，这些保守分子在质外体空间即可被质膜上的模式识别受体（PRRs）捕获。然而，植物病毒缺乏细胞结构与独立代谢机器，其基因组通常仅编码复制酶、移动蛋白（`MP`）、外壳蛋白（`CP`）与沉默抑制子等少数几种蛋白质；在自然传播中，病毒颗粒多借蚜虫、粉虱、飞虱、叶蝉等媒介昆虫的刺吸式口针或农事微伤口直接跨越细胞壁进入宿主活细胞质，征用植物核糖体、氨基酸与核苷酸底物完成复制。在既无典型胞外 PAMP 暴露、又无脊椎动物干扰素与适应性抗体的条件下，植物依靠什么分子特征识别结构极度精简且高度易变的病毒？

演化选择的答案聚焦于几乎所有植物病毒在细胞内增殖时均无法回避的核酸结构特征——**双链 RNA（double-stranded RNA, `dsRNA`）**。
在未受侵染的健康植物细胞中，内源基因转录产生的信使 RNA（mRNA）主体呈单链状态（除特定前体 microRNA 等局部茎环结构外）；相反，无论是正链或负链 RNA 病毒经病毒编码的 RNA 依赖性 RNA 聚合酶（RdRp）合成互补链复制中间体、单链病毒基因组自身折叠形成高度紧实的局部二级茎环结构，还是单链环状 DNA 双生病毒发生双向收敛转录产生重叠互补转录本，**均会在宿主细胞内生成外源长链 `dsRNA`**。

植物将外源 `dsRNA` 作为核心病毒分子模式，通过高度保守的酶学级联将其加工为互补向导分子以定向清除同源病毒核酸——这一机制即**抗病毒 RNA 沉默（Antiviral RNA Silencing）**（Ding & Voinnet, 2007；核心通路与病毒抑制位点见图 11.1）：

![Gaffar & Koch 2019 图1：植物抗病毒RNA沉默核心流水线与各类病毒沉默抑制子VSR精准狙击位点](../assets/images/papers/gaffar2019-viruses-rnai-fig1.jpg){: .paper-figure }

*图 11.1 植物抗病毒 RNA 沉默三级酶学通路及代表性病毒沉默抑制子（VSRs）的作用靶点。原图出自 Gaffar & Koch (2019) Viruses Fig. 1（DOI: 10.3390/v11070673，CC BY 4.0）。**读图要点**：沿中央灰色主箭头自上而下追踪沉默级联的三个阶段，并对照外围**黄色六边形（`V = silencing suppressors`，病毒沉默抑制子）**的阻断环节——① **初级加工阶段（顶层）**：病毒复制或折叠暴露的红蓝双链 `viral dsRNA` 在双链 RNA 结合蛋白 `DRB4` 协同下，被核心核酸内切酶 **`DCL4/2`**（及核内 `DCL1/3`）切割为短双链病毒源小干扰 RNA（`Primary and secondary vsiRNAs`）；② **次级扩增回路（右侧环路）**：宿主调动 RNA 依赖的 RNA 聚合酶 **`RDR1/6`**（协同辅助因子 `AVI1/2`、磷脂翻转酶 `ALA1/2` 等），以切割产生的单链病毒 RNA 片段为模板重新合成长链 `dsRNA` 并返回顶层由 `DCL4/2` 循环切割，实现次级 `vsiRNAs` 的指数级扩增；③ **效应装载与双模式沉默阶段（中下层）**：单链向导 `vsiRNA` 装载入以 **`AGO1 / AGO2`** 为核心的蓝色 **RNA 诱导沉默复合体（`RISC`）**，通过序列互补配对沿两条路径抑制病毒 `Target RNA`——左路介导核酸内切降解（`RNA Slicing → mRNA cleavage`），右路介导核糖体翻译抑制（`Translational inhibition`）；④ **病毒 VSR 的多节点干预**：花椰菜花叶病毒 `P6` 抑制辅助蛋白 `DRB4`；`Hc-Pro / AL2 / βC1 / 2b / P6` 集中抑制右侧 `RDR1/6` 介导的次级扩增；番茄丛矮病毒家族 `P14` 与水稻条纹病毒 `NS3` 螯合双链 `vsiRNAs`；芜菁皱缩病毒衣壳蛋白 `P38` 与 `P1` 干扰 `DCL4/2` 及 `AGO1` 功能；马铃薯卷叶病毒 **`P0`**（及马铃薯 X 病毒 `P25`）则直接靶向核心效应蛋白 `AGO1` 促使其降解。*

抗病毒 RNA 沉默通路依催化顺序可划分为三个紧密衔接的功能模块（表 11.1）：

1. **分级加工模块：具有特定标尺刻度的类 Dicer 核酸内切酶（`DCL4 / DCL2 / DCL3`）**  
   模式植物拟南芥编码 4 个含 RNase III 催化结构域的类 Dicer 蛋白（Blevins et al., 2006; Deleris et al., 2006）。其中 `DCL1` 主要定位于细胞核加工植物内源初级 `miRNA` 前体；而在细胞质抗 RNA 病毒免疫中，**`DCL4`**（与双链 RNA 结合蛋白 `DRB4` 形成复合物）充当首要加工酶，将病毒 `dsRNA` 高效切割为长度精确为 **`21 nt` 的病毒源小干扰 RNA（virus-derived siRNAs, `vsiRNAs`）**。  
   遗传上位性分析揭示了关键的**层级功能代偿（hierarchical action）**：当 `DCL4` 被基因敲除或受病毒沉默抑制子（如芜菁皱缩病毒 `P38`）特异阻断时，次级加工酶 **`DCL2`** 立即接替底物加工，生成长度为 **`22 nt` 的 `vsiRNAs`**。值得注意的是，`22 nt` 小 RNA 具有极强的招募下游聚合酶启动次级扩增的能力；因此在实验接种不含强抑制子的病毒（或抑制子缺陷毒株）时，`*dcl4*` 单突变体常保留显著抗性，唯有构建 **`*dcl2 dcl4*` 双突变体**才会导致抗 RNA 病毒沉默防线全面丧失。针对进入宿主细胞核复制的 **DNA 病毒**（如双生病毒科与花椰菜花叶病毒科），核定位的 **`DCL3`** 则将其双向转录产生的 `dsRNA` 切割为 **`24 nt` `vsiRNAs`**，装载入 `AGO4` 引导病毒微染色体发生从头 DNA 甲基化与组蛋白修饰，实施**转录水平基因沉默（Transcriptional Gene Silencing, `TGS`）**（Raja et al., 2008）。

2. **末端甲基化保护（`HEN1`）与次级信号指数扩增模块（`RDR1 / RDR6`）**  
   由 `DCL` 切割产生的双链 `vsiRNA` 具有 2 nt 的 3' 悬垂末端，随即由小 RNA 甲基转移酶 **`HEN1`** 在两条链 3' 末端核糖的 2'-羟基上引入甲基化修饰（`2'-O-methylation`），以防止小 RNA 发生 3' 尿苷酸化及外切核酸酶降解。由于病毒基因组在胞质内呈指数级复制，仅靠切割病毒复制直接暴露的少量初级 `dsRNA` 难以完全遏制感染；为此，宿主调动 **RNA 依赖的 RNA 聚合酶 `RDR6`**（与共定位稳定蛋白 `SGS3` 协同）以及受水杨酸（`SA`）转录诱导的 **`RDR1`**：以初级切割产生的无 5' 帽或无 3' poly(A) 尾的异常单链病毒 RNA 为模板，从头合成长链互补 `dsRNA` 并再次交由 `DCL4 / DCL2` 切割，从而产生高丰度的**次级 `vsiRNAs`（secondary vsiRNAs）**。此外，`21–22 nt` 的 `vsiRNAs` 可先于病毒颗粒经胞间连丝向邻近健康细胞扩散，并进入韧皮部筛管随同化物长距离转运至茎尖分生组织与新生叶片（Melnyk et al., 2011），使远端未受侵染组织预先建立序列特异的抗病毒状态——这也是许多病毒感染植株新生顶叶病毒滴度骤降、症状显著减轻（即病理学上的**“症状恢复 symptom recovery”**现象）的核心分子基础。

3. **序列制导效应模块：Argonaute 家族蛋白（`AGO1 / AGO2`）**  
   甲基化修饰后的 `vsiRNA` 双链经解旋去除乘客链（passenger strand），保留向导链（guide strand）结合至 **`AGO1` 或 `AGO2`**（及特定病毒互作中的 `AGO5 / AGO7`）蛋白内部，组装为具有活性的 **RNA 诱导沉默复合体（`RISC`）**。`RISC` 通过沃森—克里克碱基互补配对特异识别病毒单链 mRNA 或基因组 RNA，一方面利用 `AGO` 蛋白 `PIWI` 结构域的类 RNase H 催化活性在相对于向导链 5' 端第 10 与第 11 位核苷酸配对处精准切断靶标 RNA（**核酸内切降解，Slicing**），另一方面通过空间阻滞与招募翻译阻遏因子阻断病毒蛋白质翻译（**翻译抑制，Translational inhibition**）。

| 通路功能节点 | 核心蛋白组分 | 特征产物或生化活性 | 遗传表型与调控特征 |
| --- | --- | --- | --- |
| **首要胞质切割酶** | **`DCL4`**（＋ `DRB4`） | **`21 nt`** `vsiRNA` | 抗 RNA 病毒首要核酸内切酶，介导快速局部靶标切割与短距离胞间信号移动 |
| **次级代偿切割酶** | **`DCL2`** | **`22 nt`** `vsiRNA` | `DCL4` 缺失或受抑时的关键功能备份；`22 nt` 产物可高效触发 `RDR6` 依赖的次级小 RNA 扩增 |
| **核内甲基化切割酶** | **`DCL3`** | **`24 nt`** `vsiRNA` | 主导针对核内 DNA 病毒（如双生病毒）的 RNA 指导 DNA 甲基化（`RdDM`）与染色质转录沉默 |
| **次级信号聚合酶** | **`RDR6`（＋`SGS3`）/ `RDR1`** | 合成次级长链 `dsRNA` | 实现抗病毒小 RNA 信号的指数级放大与全株韧皮部系统抗病毒预警（`RDR1` 受水杨酸诱导） |
| **核心效应核酸酶** | **`AGO1` / `AGO2`** | 组装 `RISC` 切割或抑制翻译 | 健康状态下 `AGO1` 装载内源 **`miR403`** 负调控 `*AGO2*` mRNA；当 `AGO1` 受病毒抑制降解时，`AGO2` 去抑制上调接替防御 |

---

## 11.2 病毒 RNA 沉默抑制子（VSR）的作用机制与宿主反制防线

### 11.2.1 病毒 RNA 沉默抑制子（VSR）的多靶点干扰机制与宿主次级去抑制效应

面对植物严密的抗病毒 RNA 沉默级联，能够在自然界成功定殖致病的植物病毒普遍在其精简的基因组中演化出了至少一个编码**病毒 RNA 沉默抑制子（Viral Suppressor of RNA Silencing, `VSR`）**的开放阅读框（甚至由外壳蛋白、移动蛋白或复制酶兼任）。

系统发育与结构比较显示，不同科属植物病毒的 `VSR` 并无共同演化起源，而是通过趋同演化针对宿主沉默通路的不同环节发展出各具特色的生化阻断机制（对照图 11.1 黄色六边形与表 11.2）：

| 病毒来源与抑制子 | 核心靶向节点 | 分子作用机制 | 附带宿主发育效应与宿主反制回路 |
| --- | --- | --- | --- |
| **番茄丛矮病毒 `P19`** | **`19–21 bp` 小 RNA 双链** | **尺寸选择性分子卡尺**：`P19` 同源二聚体形成马鞍形结合面，两端色氨酸残基精确卡住 `19–21 bp` 双链小 RNA 两端 5'/3' 末端，不依赖碱基序列竞争性螯合 `vsiRNA` 双链以阻止其装载入 `AGO1`（Silhavy et al., 2002; Vargason et al., 2003） | 同步螯合植物内源 `21 nt miRNA/miRNA*` 双链，干扰生长发育基因调控，导致感染叶片呈现严重卷曲畸形症状 |
| **黄瓜花叶病毒 `2b`** | **`AGO1` 催化域 ＋ 多尺度小 RNA** | **双靶点协同抑制**：一方面通过富含碱性氨基酸的结构域结合不同长度的 `siRNA` 与长 `dsRNA` 阻断 `RDR` 次级扩增，另一方面直接结合 `AGO1` 的 `PAZ` 与 `PIWI` 结构域抑制其切片酶活性（Zhang et al., 2006） | 同时干扰宿主 `SA` 与 `JA` 信号通路交互，改变感染植株挥发物组分以增强对传毒蚜虫的吸引效应 |
| **马铃薯 Y 病毒 `HC-Pro`** | **小 RNA 双链 ＋ `HEN1` 甲基化通路** | 多功能木瓜蛋白酶样抑制子：结合螯合 `vsiRNA` 双链，并通过干扰宿主甲硫氨酸循环关键酶（`SAHH / SAMS`）削弱 `HEN1` 介导的小 RNA 3' 端 `2'-O-甲基化`，加速抗病毒小 RNA 降解（Kasschau et al., 2003; Lakatos et al., 2006） | 内源负调控 `NLR` 的 `miRNA` 活性同步受损，间接解除对宿主多个抗病基因转录本的转录后抑制 |
| **马铃薯卷叶病毒 `P0`** | **未装载小 RNA 的游离 `AGO1` 蛋白** | **劫持宿主泛素与自噬降解途径**：携带微型 `F-box` 基序整合入植物内源 SCF 类 E3 泛素连接酶复合物，识别尚未装载小 RNA 的 `AGO1` 蛋白并诱导其经内质网关联的**选择性自噬—液泡途径**彻底降解（Baumberger et al., 2007; Derrien et al., 2012） | **触发宿主次级去抑制反制**：`AGO1` 蛋白耗竭导致依赖 `AGO1` 发挥功能的内源 `miR403` 失效，解除对 **`*AGO2*` mRNA** 的切割抑制，促使对 `P0` 不敏感的 `AGO2` 蛋白显著积累并接管抗病毒切割（Harvey et al., 2011） |

表 11.2 最后一行所示的 **`P0–AGO1–miR403–AGO2` 调控轴**是植物免疫系统中**反反制（Counter-counter-defense）**设计的典型代表：
在未受病毒侵染的健康拟南芥中，组成性表达的首要效应蛋白 `AGO1` 特异装载内源 **`miR403`**，持续切割次级效应蛋白 **`*AGO2*` 的 mRNA**，使其维持在低基础表达水平。一旦马铃薯卷叶病毒（或甜菜西方黄化病毒）分泌 `P0` 蛋白通过自噬途径清除宿主 `AGO1`，`miR403` 介导的负调控随即解除，`*AGO2*` mRNA 迅速稳定并大量翻译出 `AGO2` 蛋白；由于 `AGO2` 并不被 `P0` 识别降解且具备强效的 `vsiRNA` 装载与病毒 RNA 切割活性，宿主得以迅速重建第二道抗病毒沉默防线。此外，如下文 11.3 节所述，`AGO1` 功能受抑还会同步解除 `miR482 / miR2118` 超家族对全基因组大量胞内 `NLR` 受体转录本的日常抑制，整体抬升细胞的免疫警戒水平。

### 11.2.2 蛋白质介导的抗病毒机制：胞内 NLR 受体、NIK1 翻译抑制通路与隐性翻译起始因子抗性

除核酸层面的 RNA 沉默外，植物在长期演化中还针对病毒蛋白质结构及其对宿主翻译机器的绝对依赖，建立起三类重要的**蛋白质抗病毒机制**，它们也是作物抗病毒育种的核心遗传资源：

1. **胞内 NLR 受体介导的特异识别：从局部坏死封锁（HR）到无细胞死亡的极端抗性（ER）**  
   如第十章图 10.1F 所示，植物胞内 NLR 受体可通过直接或间接方式识别病毒复制酶、外壳蛋白或移动蛋白（在此时这些病毒蛋白在遗传上即充当无毒因子）：
   - **烟草 TNL 受体 `N` 蛋白**：在烟草花叶病毒（TMV）复制酶螺旋酶结构域 `p50` 诱导叶绿体硫氰酸酶样蛋白 `NRIP1` 重定位至胞质与细胞核后，`N` 蛋白结合 `NRIP1–p50` 复合物并激活典型的**局部超敏细胞死亡（HR）**，在接种点形成肉眼可见的坏死枯斑，限制病毒向周围健康组织扩散（Whitham et al., 1994; Caplan et al., 2008）。
   - **马铃薯 CNL 受体 `Rx` 与极端抗性（Extreme Resistance, `ER`）**：马铃薯 `Rx`（在胞质核质转运辅助蛋白 `RanGAP2` 协同下，并依赖下游辅助受体 `NRC2/3/4`）识别马铃薯 X 病毒（PVX）外壳蛋白（`CP`）三维折叠表面。值得注意的是，在自然感染生理剂量下，`Rx` 在首个受侵染细胞中即可迅速阻断病毒增殖，**叶片完全不产生任何宏观或微观的超敏细胞死亡坏死斑，病毒积累量已降至检测限以下**——植物病理学将这种早于且独立于细胞死亡的高效抗病毒表型定义为**极端抗性（`ER`）**（Bendahmane et al., 1999; Tameling & Baulcombe, 2007），直接证实 NLR 介导的抗病毒免疫可与宿主细胞死亡解耦。
   - **番茄广谱抗斑萎病毒受体 `Sw-5b`**：该 CNL 受体演化出独特的 N 端茄科特异结构域（`SD`），与 `LRR` 协同采用“两步识别（two-step recognition）”机制，高灵敏度识别正番茄斑萎病毒属（*Orthotospovirus*）胞间移动蛋白 `NSm` 中一段跨物种高度保守的 **21 氨基酸表位肽（`NSm^21^`）**，从而赋予番茄对多种斑萎病毒的广谱抗性（Zhu et al., 2017; Li et al., 2019）。

2. **质膜类受体激酶 `NIK1–RPL10A–LIMYB` 通路：系统性下调宿主核糖体生物合成以阻断病毒翻译**  
   针对在细胞核内复制的单链环状 DNA **双生病毒（Geminiviruses）**，Elizabeth Fontes 团队阐明了一条独立于 PTI 活性氧爆发与 RNAi 的细胞表面激酶抗病毒通路（Zorzatto et al., 2015）：与共受体 `BAK1/SERK` 同属 `LRR-RLK II` 亚家族的质膜跨膜激酶 **`NIK1`**（NSP-Interacting Kinase 1）在感知双生病毒感染相关信号后，其激酶激活环第 474 位苏氨酸（`Thr474`）发生磷酸化激活；激活后的 `NIK1` 间接促使胞质核糖体大亚基蛋白 **`RPL10A`** 磷酸化并转位进入细胞核，与 MYB 家族转录因子 **`LIMYB`** 组装成转录阻遏复合物，直接结合数十个编码**宿主核糖体亚基蛋白与翻译起始/延伸因子**的基因启动子并普遍下调其转录水平。宿主植物细胞对翻译机器总量的适度下调具有较强的生理耐受性，但高度依赖宿主核糖体高通量合成病毒蛋白的双生病毒 mRNA 却因翻译效率骤降而无法建立有效感染。作为演化博弈的对应面，双生病毒编码核穿梭蛋白（`NSP`）特异结合 `NIK1` 激酶域以阻断 `Thr474` 磷酸化；而利用基因工程在番茄中表达不受 `NSP` 抑制的拟磷酸化功能获得型突变体 `NIK1^T474D^`，可赋予作物显著的抗双生病毒能力。

3. **基于宿主翻译起始因子修饰的隐性抗病基因（`*eIF4E / eIF(iso)4E*`）**  
   在辣椒、番茄、甜瓜、莴苣、豌豆与大麦等作物的商业化抗病毒育种中，田间应用持久性最为突出的抗病毒位点有相当比例属于**隐性抗病基因（recessive resistance genes）**（Robaglia & Caranta, 2006; Truniger & Aranda, 2009）。  
   这一现象在分子机制上完美对应于占植物已知 RNA 病毒近三分之一的**马铃薯 Y 病毒科（Potyviridae）**（及部分其他正链 RNA 病毒）的翻译起始策略：此类病毒基因组 RNA 的 5' 端不含真核生物标准的 `m⁷GpppN` 帽子结构，而是共价连接一个病毒基因组连接蛋白（**`VPg`**）；病毒进入细胞后，`VPg` 必须直接物理结合宿主的**真核翻译起始因子 4E（`eIF4E`）或其植物特异的旁系同源异构体 `eIF(iso)4E`**，才能招募 `eIF4G` 与 40S 核糖体亚基启动病毒多聚蛋白翻译。由于高等植物基因组中通常同时存在功能冗余的 `eIF4E` 与 `eIF(iso)4E` 基因家族成员，当特定病毒专一依赖的某一个宿主亚型（如辣椒 `*pvr2*`、豌豆 `*sbm1*` 或大麦 `*rym4/5*` 等位基因）发生非同义点突变改变表面电荷，或经 CRISPR 基因编辑精准修饰互作界面时，宿主细胞仍可依靠冗余同源亚型维持正常的自身 mRNA 翻译与生长发育，而病毒 `VPg` 因丧失关键招募支点导致病毒复制周期在翻译起始阶段即告中断。

---

## 11.3 内源非编码 RNA 对植物免疫稳态的转录与转录后调控

除直接参与外源病毒核酸清除外，植物基因组编码的内源**微小 RNA（microRNAs, `miRNAs`）**与**长链非编码 RNA（long non-coding RNAs, `lncRNAs`）**在抗细菌、抗真菌免疫响应以及“防御—生长权衡”调控中发挥着关键的信号整合功能：

1. **`miR393` 介导的生长素信号下调与抗菌防御强化**  
   2006 年，Lionel Navarro 与 Olivier Voinnet 团队报道了首个调控植物固有免疫的内源 `miRNA`——**`miR393`**（Navarro et al., 2006）：当拟南芥质膜受体 `FLS2` 识别细菌鞭毛肽 `flg22` 后，迅速在转录水平诱导 `*MIR393a/b*` 表达，成熟的 `miR393` 装载入 `AGO1` 并靶向切割编码生长素核心受体组分 ***TIR1*、*AFB2* 与 *AFB3*** 的 mRNA，从而稳定生长素转录阻遏蛋白 `Aux/IAA` 并抑制生长素响应基因表达。由于生长素信号在生理上可促进细胞壁松弛并通过交叉互作拮抗水杨酸（`SA`）防御，感染早期由 `miR393` 触发的生长素通路阻遏有效限制了丁香假单胞菌的增殖。后续研究还发现，由同一前体茎环对侧链产生的乘客链 **`miR393b*`** 可特异性装载入 `AGO2`，靶向抑制高尔基体逆向囊泡运输调控基因 `*MEMB12*`，从而加速抗菌病程相关蛋白 `PR1` 向质外体的分泌外排。

2. **`22 nt miR482 / miR2118` 超家族触发 `phasiRNA` 级联对 `NLR` 基因家族的全局静息缓冲**  
   如第十八章将深入讨论的，番茄、大豆、马铃薯及裸子植物基因组中常包含数百个胞内 `NLR` 基因，若在无病原侵染的正常生境中持续高水平表达，极易因本底自激活造成严重的代谢消耗与自身免疫矮化。David Baulcombe、翟继先与 Blake Meyers 等团队揭示了一套跨物种保守的转录后批量增益调控机制（Zhai et al., 2011; Shivaprasad et al., 2012; Boccara et al., 2014）：植物编码一类特征长度为 **`22 nt`** 的 **`miR482 / miR2118` 超家族**（在拟南芥中对应 `miR472` 等），其序列专门互补靶向 `NLR` 家族基因高度保守的核苷酸结合结构域 **`P-loop`（Walker A）基序编码区**。由于向导链长度为 `22 nt`，`AGO1` 在靶标 `NLR` 转录本上完成初级切割后即高效招募 `RDR6–SGS3–DCL4` 复合体，沿被切开的 `NLR` mRNA 以 21 nt 为固定相位连续切割产生一串**相位次级小干扰 RNA（phased secondary siRNAs, `phasiRNAs`）**；生成的次级小 RNA 可进一步反式沉默同家族数十至上百个序列相近的 `NLR` 转录本，在非感染期将庞大的 `NLR` 受体库维持于低能耗的基础稳态。而一旦细菌、真菌、卵菌或病毒侵入细胞并分泌抑制宿主小 RNA 通路的效应子（如病毒 `VSR` 或疫霉菌 `PSR1 / PSR2`），`miR482/2118–phasiRNA` 抑制网络随即被削弱，从而触发**全基因组百余个 `NLR` 转录本同步去抑制上调**，迅速提升宿主细胞的整体胞内免疫敏感度。

3. **细胞核长链非编码 RNA（`lncRNA`）介导的转录复合物重构**  
   长度大于 200 nt 且不具备长开放阅读框的 **`lncRNA`** 可通过特定的二级/三级结构充当蛋白质互作支架或分子诱饵（molecular decoy）调控免疫基因转录。例如在拟南芥中，受细菌激发子 `elf18` 或 `flg22` 强烈诱导的核定位长链非编码 RNA **`ELENA1`**（*ELF18-INDUCED LONG-NONCODING RNA 1*）可直接结合转录中介体复合体亚基 **`MED19a`** 与核仁素/核质纤维蛋白 **`FIB2`**（Seo et al., 2017, 2019）：在静息状态下，`FIB2` 结合 `MED19a` 并阻碍其激活下游防御基因；PAMP 诱导积累的 `ELENA1` 通过竞争性结合促使抑制因子 `FIB2` 从 `MED19a` 上解离，从而促进中介体复合物招募至病程相关基因 `*PR1*` 启动子区驱动高水平抗病转录。在水稻中，受白叶枯病菌诱导表达的 `lncRNA` **`ALEX1`** 则通过激活内源茉莉酸合成与信号通路显著增强对细菌性叶枯病的抗性（Yu et al., 2020）。

??? note "专题拓展 11.1：核内生物分子凝聚体、动态 DNA 去甲基化与跨代表观遗传免疫记忆的判定标准"
    - **RNA 参与构建的核内液—液相分离生物分子凝聚体（LLPS）**：近年细胞生物学研究表明，免疫转录重编程与转录后加工高度依赖由新生非编码/编码 RNA 与含固有无序区（IDRs）蛋白质共同驱动形成的无膜细胞器——**生物分子凝聚体（biomolecular condensates）**（例如水杨酸信号诱导鸟苷酸结合蛋白样因子 `GBPL3` 在核孔复合体附近发生相分离招募转录中介体与 RNA 聚合酶 II 激活 `*CBP60g / SARD1*` 转录，以及 `NPR1` 凝聚体协调细胞存活与转录调控；详见 [Ch06](../part3-胞内识别与全株协调/ch06-免疫激素网络.md) 与 [Ch17](../part5-根系共生与环境生态/ch17-环境因子与免疫.md)）。
    - **转座元件邻近区域的动态 DNA 去甲基化与 `NLR` 转录诱导**：植物基因组中许多 `NLR` 基因簇紧邻转座元件（TEs）分布；静息状态下，由 `Pol IV–RDR2–DCL3–AGO4` 与 `24 nt siRNA` 介导的 **RNA 指导 DNA 甲基化（`RdDM`）**维持转座子区的异染色质沉默，并局部延伸限制邻近免疫基因的基础转录。在细菌感染或水杨酸处理下，宿主 DNA 糖基化酶/去甲基化酶（如 `ROS1`）局部降低启动子近端转座元件的甲基化水平，染色质开放度增加从而协同促进邻近 `NLR` 与防御基因的诱导表达（Dowen et al., 2012）。
    - **实验遗传学严谨辨析：“代际/母体效应”与真正的“跨代表观遗传免疫记忆”**：早期研究观察到拟南芥亲本植株（`P0`）经病原菌持续接种后，其直接结出的子一代种子（`S1`）萌发后表现出增强的抗病预激状态（Luna et al., 2012; Slaughter et al., 2012）。然而，演化与表观遗传学界对此确立了严格的实验界定准则（Holeski et al., 2012）：当亲本 `P0` 在生殖生长期遭受病原侵染时，正在母体花器官内发育的配子体及 **`S1` 代胚胎、胚乳和种皮本身已直接暴露于母体升高的水杨酸、防御代谢物、营养分配改变乃至种传微生物环境中**——因此在 `S1` 代观察到的抗性增强在严格意义上仅属于**代际效应或母体环境效应（intergenerational / maternal effect）**。唯有将 `S1` 植株置于完全无病原胁迫的标准环境中自交繁种，证实从未直接或作为胚胎暴露于初始胁迫的**孙代（`S2`）乃至曾孙代（`S3`）**仍稳定保持免疫预激表型，且排除 DNA 序列突变并确定特定位点可遗传表观修饰的因果作用，方可严格定义为**跨代表观遗传免疫记忆（transgenerational epigenetic memory）**。

---

## 11.4 细胞外囊泡与双向跨界 RNA 干扰

早期研究主要关注小 RNA 在植物细胞内部及维管束系统内的移动；而 2013 至 2018 年间由金海翎（Hailing Jin）团队、郭惠珊团队等取得的一系列突破性发现证明：**小 RNA 能够作为跨物种通讯与攻防效应分子，跨越植物与病原真菌（及卵菌、寄生植物）之间的双层细胞壁与质膜，进入对方细胞质并招募异源宿主的 `AGO` 蛋白沉默靶基因。** 这一双向分子互作范式被称为**跨界 RNA 干扰（Cross-Kingdom RNAi, `ck-RNAi`）**（图 11.2）：

1. **病原向宿主的跨界攻击：真菌小 RNA 充当“核酸效应子”劫持植物 `AGO1`**  
   2013 年，Arne Weiberg 与金海翎团队在《Science》报道了典型坏死营养型真菌**灰霉病菌（*Botrytis cinerea*）**的跨界致病机制（Weiberg et al., 2013; Wang et al., 2017）：灰霉病菌在侵染拟南芥与番茄叶片时，利用真菌自身的类 Dicer 酶 `BcDCL1` 与 `BcDCL2`（主要来源于长末端重复逆转录转座子区域）加工生成一批特定真菌小 RNA（如 `Bc-siR3.1`、`Bc-siR3.2`、`Bc-siR5` 与 `Bc-siR37`），将其转运进入宿主植物细胞；这些 5' 端多以尿苷（U）起始的 `21 nt` 真菌小 RNA **直接装载入植物内源的 `AtAGO1` 蛋白**，引导植物 `RISC` 靶向切割宿主自身的免疫信号激酶基因（`*MPK1*`、`*MPK2*`）、过氧化物氧还蛋白基因（`*PRXIIF*`）、细胞壁果胶酶相关基因及 `*WRKY*` 转录因子 mRNA，从而抑制宿主免疫促进病斑扩展。  
   这一机制解释了一个极具启发性的反直觉遗传学表型：尽管 `AGO1` 在抗病毒与内源调控中不可或缺，但接种灰霉病菌时，拟南芥亚致死弱等位突变体 **`*ago1-27*` 反而表现出较野生型植株显著增强的抗灰霉病能力**——原因在于宿主 `AGO1` 功能受损直接剥夺了灰霉病菌跨界小 RNA 赖以执行切割的宿主效应平台。

2. **宿主向病原的跨界反击：植物外泌小 RNA 与 `TET8` 细胞外囊泡递送途径**  
   与病原菌的核酸攻击相对，植物同样主动向入侵真菌输出内源小 RNA 以抑制病原毒力。2016 年，郭惠珊团队发现在棉花抵御土传维管束真菌大丽轮枝菌（*Verticillium dahliae*，黄萎病病原菌）侵染时，棉花根细胞显著上调并向真菌菌丝内输出植物内源 **`miR166` 与 `miR159`**，分别跨界切割真菌毒力必需的 `Ca²⁺` 依赖性半胱氨酸蛋白酶基因 `*Clp-1*` 与异三聚体微管相关基因 `*HiC-15*`（Zhang et al., 2016）。  
   2018 年，蔡强与金海翎团队在《Science》进一步阐明了亲水性且易受质外体核糖核酸酶降解的小 RNA 如何安全跨越胞外空间进入真菌细胞的细胞生物学机制——**植物细胞外囊泡（Extracellular Vesicles, `EVs`）介导的包裹保护与靶向递送**（Cai et al., 2018）：受灰霉病菌侵染的拟南芥细胞在侵染位点向质外体大量分泌膜表面富集四跨膜蛋白 **`TET8`（Tetraspanin 8）**（以及另一类由语法蛋白 **`PEN1`** 标记的亚群）的纳米级脂双层外泌体样囊泡；宿主细胞内的特定 RNA 结合蛋白（包括 `AGO1`、DEAD-box RNA 解旋酶 `RH11 / RH37` 及膜联蛋白 `ANN1 / ANN2`）负责选择性结合抗真菌小 RNA（如反式作用小 RNA `TAS1c-siR483`、`TAS2-siR453`）并将其分选装载入 `TET8` 阳性囊泡内部，保护小 RNA 免受质外体核酸酶降解并高效被真菌菌丝摄取，进而沉默真菌囊泡运输与细胞壁合成相关的毒力基因。

![Kellari, Papadopoulou & Dalakouras 2026 图1：植物—真菌界面双向跨界RNAi囊泡/蛋白传递机制及RDR6扩增决定的全株维管移动模型](../assets/images/papers/kellari2026-jxb-ckrnai-fig1.jpg){: .paper-figure }

*图 11.2 植物—真菌侵染界面双向跨界 RNA 干扰（`ck-RNAi`）的递送途径及宿主 `RDR6` 扩增决定的根—冠系统性传递模型。原图出自 Kellari, Papadopoulou & Dalakouras (2026) Journal of Experimental Botany Fig. 1 A–E（DOI: 10.1093/jxb/eraf543，CC BY 4.0）。**读图要点**：该综述图整合了微观界面跨膜转运假说与宏观全株维管信号传递条件——① **面板 A（根细胞—真菌菌丝界面分子转运模型）**：在左侧 `ROOT PLANT CELL 1` 与右侧黄色 `FUNGAL CELL` 之间的质外体界面处，植物向外分泌胞外 RNA（`exRNA`）存在三条候选并行途径——由 **`TET8` 或 `PEN1` 标记的细胞外囊泡包裹途径（`EV-associated`）**、与囊泡外 **RNA 结合蛋白（`RBPs / AGO`）** 结合的核糖核蛋白复合物途径，以及潜在的游离 RNA 形式（`Naked?`），进入真菌胞质后装配入 `Fungal RISC` 介导转录后基因沉默（`PTGS`）；反向方向上，真菌通过含四跨膜蛋白 `PLS1` 的真菌囊泡或诱导宿主网格蛋白介导内吞（`CME?`）将蓝色真菌小 RNA 递送入植物细胞，劫持胞质 `Plant RISC` 或细胞核 `AGO4 / RdDM` 通路沉默宿主免疫基因，而植物胞质内的绿色聚合酶 **`RDR6`** 可将跨界或外源小 RNA 信号扩增为次级 `secondary siRNAs`，经胞间连丝（`SYMPLAST`）转运至相邻维管伴胞；② **面板 B–E（局部侵染与全株系统防护的 `RDR6` 依赖性对比）**：无论是根部土传真菌侵染向上传递（**B 对比 C**）还是冠层叶部真菌侵染向下传递（**D 对比 E**），若缺乏宿主 `RDR6` 介导的次级扩增（**B、D**，蓝色短虚线箭头），初级小 RNA 信号在局部扩散数层细胞后即因稀释而衰减；唯有激活 **`RDR6` 次级扩增回路（C、E，红色实线长箭头）**，产生的高丰度次级 `siRNAs` 方可进入韧皮部（`Phloem`）与木质部（`Xylem`）维管系统，建立跨器官的根—冠双向系统性跨界 RNA 防护。*

### 11.4.1 基于跨界 RNA 干扰的病害防控策略：HIGS 与 SIGS

对双向跨界 RNAi 及真菌主动摄取环境 RNA 机制的揭示，催生了两类具有高度物种序列专一性与环境安全性的作物病虫害防控新技术（详见 [Ch24](../part8-抗病工程与未来展望/ch24-从基础到抗病育种.md)）：

1. **宿主诱导的基因沉默（Host-Induced Gene Silencing, `HIGS`）**：通过遗传转化在作物体内稳定表达靶向病原真菌、卵菌、寄生线虫或刺吸昆虫必需毒力/存活基因（如灰霉病菌 `*BcDCL1/2*`、禾谷镰刀菌细胞色素 P450 羊毛甾醇脱甲基酶基因 `*CYP51*`）的双链发夹 RNA；在生物信息学设计阶段严格剔除与作物自身、传粉昆虫（如蜜蜂）及哺乳动物转录组存在连续 ≥19–21 nt 同源配对的序列区段，使作物在侵染界面持续产生高特异性小 RNA 以阻断病虫害定殖。
2. **喷雾诱导的基因沉默（Spray-Induced Gene Silencing, `SIGS`）——非转基因外源 RNA 生物农药**：部分重要植物病原真菌（如灰霉病菌、禾谷镰刀菌、核盘菌）能够直接从叶表或质外体高效摄取外源长链 `dsRNA` 与 `sRNA`。据此，可通过微生物发酵或无细胞酶促合成低成本制备靶向病原必需基因的 `dsRNA` 水剂，并利用层状双氢氧化物纳米粘土片（**`BioClay`**）或脂质/多糖纳米载体包封以抵御紫外线光解、雨水冲刷与叶表核酸酶降解（将叶面持效期由裸露 RNA 的 3–5 天延长至 20–30 天），通过常规田间喷雾即可在不改变作物基因组的前提下实现绿色精准防控。

??? note "专题拓展 11.2：质外体囊泡内外 RNA 的生化鉴别标准与跨界小 RNA 互作新进展"
    - **区分囊泡内腔包裹 RNA 与囊泡外蛋白结合 RNA 的生化质控准则**：Roger Innes 团队在 **Zand Karimi et al. (2022)** 中对拟南芥质外体冲洗液开展系统的差速超速离心、密度梯度分选与酶学消化分析发现：100,000 × *g* 沉淀级分中相当比例的植物小 RNA 与环状 RNA 并非包裹于脂双层囊泡内腔，而是结合在囊泡外部的高分子量蛋白质复合物（**囊泡外核糖核蛋白复合物，`extravesicular RNPs`**）中。因此，当前跨界 RNA 运输研究确立了严格的**去垢剂膜保护实验（detergent-sensitive RNase protection assay）**金标准：仅当候选小 RNA 在单独加入核糖核酸酶 `RNase A`（必要时辅以蛋白酶 K 去除外部保护蛋白）处理时保持不被降解，而在预先加入非离子去垢剂 `Triton X-100` 溶解脂双层囊泡膜后再加入 `RNase A` 时被完全酶解，方可确证该小 RNA 定位于细胞外囊泡腔室内部。此外，不同病原菌对外源裸露 `dsRNA` 的摄取效率存在显著物种差异（例如灰霉病菌与镰刀菌摄取效率极高，而小麦壳针孢叶枯病菌 *Zymoseptoria tritici* 则几乎不摄取外源 `dsRNA`），开发 `SIGS` 产品前必须逐一评估目标病原的摄取能力。
    - **根际微生物组塑造与宿主内源 `ceRNA` 反制机制**：跨界小 RNA 的生态学范畴正进一步向地下微生态与反向防御延伸。2025 年研究证实，施用有机肥可促进番茄根系向根际土壤特异分泌内源 `miRNA`，选择性调控根际有益生防细菌的代谢与扩增，从而协同抑制土传青枯雷尔氏菌的定殖（Liu et al., 2025）。2026 年针对水稻纹枯病（立枯丝核菌 *Rhizoctonia solani*）的研究进一步发现，面对病原真菌转运入胞的跨界致病小 RNA，水稻可诱导表达内源**竞争性内源 RNA（`ceRNA`）**模块，通过序列互补吸附（sponging）真菌跨界小 RNA 以解除其对宿主免疫靶基因的沉默抑制，揭示了宿主在核酸层面对病原 `ck-RNAi` 的直接反制策略（Ni et al., 2026）。

---

## 11.5 关键实验证据解析：病原真菌跨界小 RNA 劫持宿主 AGO1 的因果验证

!!! example "经典实验解析：Weiberg et al. (2013, Science) —— 灰霉病菌小 RNA 跨界进入植物细胞并沉默免疫基因的实验证明"
    - **核心方法学挑战与假阳性排除需求**：在灰霉病菌侵染的拟南芥或番茄叶片总 RNA 测序文库中检出大量真菌来源的小 RNA 读段，并不足以证明“跨界 RNA 干扰”的发生——因为感染组织内含有大量真菌菌丝，组织研磨过程必然混入真菌细胞内部自有的小 RNA 及坏死菌丝裂解产生的非特异核酸降解片段。
    - **确立跨界功能因果关系的四步实验证据链**：
        1. **宿主特异性 `AGO1` 免疫共沉淀测序（`AtAGO1-IP sRNA-seq`）**：研究团队并未局限于分析全叶片总 RNA 匀浆，而是利用特异性针对**拟南芥内源 `AtAGO1` 蛋白**的抗体从感染叶片裂解液中免疫富集宿主 `RISC` 复合物，经严格洗涤去除游离核酸后提取其结合的小 RNA 进行测序。结果显示，`Bc-siR3.1`、`Bc-siR3.2` 与 `Bc-siR5` 等特定 5'-U 起始真菌小 RNA 在植物 `AtAGO1-IP` 组分中呈显著特异性富集，排除了胞外死菌碎片的随机污染。
        2. **体内精确切割位点鉴定（`5'-RLM-RACE`）与同义突变抗切割回补**：利用 RNA 连接酶介导的 5' 快速扩增 cDNA 末端技术，在感染组织中直接捕获到宿主靶基因 `*MPK1*`、`*MPK2*` mRNA 的体内切割产物，其断裂位置精确位于与真菌小 RNA 第 10–11 位核苷酸互补配对的磷酸二酯键处；进一步在植物体内表达在配对区引入**同义碱基突变**（编码氨基酸序列完全不变，但破坏与 `Bc-siRNA` 的碱基互补）的抗切割版 `*MPK*` 基因，可有效消除转录本下调并恢复抗病性。
        3. **病原端生物合成突变体验证**：敲除灰霉病菌自身的双 Dicer 基因构建 `*bcdcl1 bcdcl2*` 双突变菌株，该菌株丧失生成上述转座子源小 RNA 的能力，尽管体外菌丝生长正常，但在拟南芥与番茄叶片上的致病力显著下降；而在宿主植物中异源表达这几条单一的 `Bc-siRNA` 则可回补 `*bcdcl1 bcdcl2*` 菌株的致病缺陷。
        4. **宿主端效应平台遗传反证**：接种拟南芥亚致死弱突变体 **`*ago1-27*`** 时，由于真菌跨界小 RNA 失去了在宿主细胞内组装活性 `RISC` 的必需载体，植株反而表现出较野生型显著增强的抗灰霉病表型。分子富集、精确切口、病原合成缺失与宿主受体反证四重证据共同构成了严谨的跨界因果闭环。

---

## 11.6 实验设计与读图要点：非编码 RNA 与跨界免疫实验的质控要点

（基因转录定量与染色质互作通用质控准则详见 [Ch22 表达定位与转录调控研究技术](../part7-实验逻辑与研究技术/ch22-表达定位与转录调控研究技术.md)。）

| 实验场景 | 可得出的有效推论 | 常见实验误区与质控标准 | 代表方法文献 |
| --- | --- | --- | --- |
| **生物信息学靶标预测软件提示某条病原小 RNA 与宿主某抗病基因转录本存在 18–20 nt 序列互补** | 仅提供序列层面的潜在靶向假说 | **将序列互补等同于真实体内跨界切割的误区**：首先必须将候选小 RNA 严格比对宿主与病原双方参考基因组及结构 RNA 库，排除与高丰度核糖体 `rRNA / tRNA` 降解片段序列完全一致造成的物种归属假阳性；其次必须完整提供**接收方 `AGO-IP` 装载富集 ＋ 体内 `5'-RLM-RACE`（或降解组测序）精确第 10–11 位切口检出 ＋ 同义抗切割突变回补功能**的多维证据链。 | Weiberg et al., 2013; Zhang et al., 2016 |
| **收集植物质外体冲洗液经 100,000 × *g* 超速离心，在沉淀级分中通过 RT-qPCR 检出特定小 RNA** | 仅证明该小 RNA 存在于高沉降系数的颗粒或大分子复合物组分中 | **将超速离心粗沉淀等同于囊泡腔内定位的误区**：操作中微量细胞破损释放的细胞器膜碎片以及囊泡外大分子核糖核蛋白复合物（`RNPs`）均会共沉淀于管底。必须结合碘克沙醇（iodixanol）连续密度梯度离心纯化、免疫印迹核验 `TET8 / PEN1` 囊泡标志蛋白阳性且胞内叶绿体/内质网标志蛋白阴性，并严格执行 **`RNase A`（± 蛋白酶 K）与 `Triton X-100 + RNase A` 破膜酶解对照**。 | Cai et al., 2018; Zand Karimi et al., 2022 |
| **利用双靶点 CRISPR/Cas9 将编码某病原诱导型 `lncRNA` 的 1 kb 基因组 DNA 区段整段敲除，观察到突变体抗病性显著下降** | 仅证明该 **1 kb 基因组 DNA 区段**对免疫表型具有正向贡献 | **混淆顺式 DNA 调控元件与反式 RNA 转录本功能的误区**：整段删除基因组 DNA 可能直接破坏了邻近蛋白质编码抗病基因所需的**顺式增强子（enhancer）**或染色质拓扑边界，或消除了聚合酶滑行转录该区段本身的顺式染色质重塑效应，而非成熟 `lncRNA` 分子自身的反式功能。必须补充**不删除基因组序列仅在转录起始点下游插入 `poly(A)` 强转录终止信号**、转录后 RNAi/反义寡核苷酸敲降，以及最关键的**异位染色体插入反式遗传回补（trans-complementation）**验证。 | Seo et al., 2017, 2019 |

---

## 11.7 进阶推荐阅读

### 里程碑原著与经典综述
- **Ding SW, Voinnet O.** Antiviral immunity directed by small RNAs. *Cell*, 2007, 130: 209–222. —— *丁守伟与 Olivier Voinnet 撰写的抗病毒 RNA 沉默经典综述，系统奠定病毒 `dsRNA` 识别、`DCL/RDR/AGO` 级联与病毒 `VSR` 博弈的理论框架。*
- **Weiberg A, Wang M, Lin FM, et al.** Fungal small RNAs suppress plant immunity by hijacking host RNA interference pathways. *Science*, 2013, 342: 118–123.（建议与 **Cai Q, Qiao L, Wang M, et al.** *Science*, 2018, 360: 1126–1129 联合阅读）—— *揭示灰霉病菌小 RNA 跨界劫持植物 `AGO1` 致病，以及植物利用 `TET8` 细胞外囊泡反向递送小 RNA 沉默真菌毒力基因的双向跨界互作机制。*
- **Zorzatto C, Machado JPB, Lopes KVG, et al.** NIK1-mediated translation suppression functions as a plant antiviral immunity mechanism. *Nature*, 2015, 520: 679–682. —— *阐明质膜类受体激酶 `NIK1` 通过 `RPL10A–LIMYB` 转录阻遏轴系统性下调宿主翻译机器以抵御双生病毒的非经典抗病毒通路。*
- **Navarro L, Dunoyer P, Jay F, et al.** A plant miRNA contributes to antibacterial resistance by repressing auxin signaling. *Science*, 2006, 312: 436–439. —— *鉴定植物首个参与固有免疫调控的内源 `miRNA`，阐明 `flg22 → miR393 ⊣ TIR1/AFB` 抑制生长素信号以强化抗菌免疫的分子机制。*

### 代表性图谱来源与方法学文献
- **Gaffar FY, Koch A.** Catch me if you can! RNA silencing-based improvement of antiviral plant immunity. *Viruses*, 2019, 11: 673. —— *本章图 11.1 来源文献，清晰归纳植物抗病毒 RNA 沉默核心通路及不同家族病毒沉默抑制子（`VSRs`）的分子靶点。*
- **Kellari LM, Papadopoulou KK, Dalakouras A.** Cross-kingdom RNAi: a universal mechanism of inter-organismal communication with many unknowns. *J Exp Bot*, 2026. DOI: 10.1093/jxb/eraf543. —— *本章图 11.2 来源文献，深入评述跨界 RNA 递送载体的生物化学证据及宿主 `RDR6` 扩增在全株系统传递中的决定作用。*
- **Zand Karimi H, Baldrich P, Rutter BD, et al.** *Arabidopsis* apoplastic fluid contains sRNA- and circular RNA–protein complexes that are located outside extracellular vesicles. *Plant Cell*, 2022, 34: 1863–1881. —— *严格区分植物质外体囊泡内腔 RNA 与囊泡外核糖核蛋白复合物（`extravesicular RNPs`）的方法学标杆文献。*
- **Shivaprasad PV, Chen HM, Patel K, et al.** A microRNA superfamily regulates nucleotide binding site–leucine-rich repeats and other mRNAs. *Plant Cell*, 2012, 24: 859–874. —— *揭示 `22 nt miR482/2118` 超家族通过触发次级小 RNA 批量调控宿主 `NLR` 基因家族表达稳态与病原诱导去抑制的原理。*

---

## 11.8 本章自测与思考

??? question "1. 为什么在拟南芥中单基因敲除首要抗病毒切割酶基因 `*DCL4*` 时，植株对许多正链 RNA 病毒仍保留较强的抗性，而构建 `*dcl2 dcl4*` 双突变体后病毒滴度则急剧失控？此外，当马铃薯卷叶病毒利用 `P0` 蛋白通过自噬途径降解宿主 `AGO1` 时，植物细胞内部如何启动两重去抑制反制机制？"
    **参考答案与解析：**拟南芥胞质中的 `DCL4`（生成 `21 nt` `vsiRNA`）与 `DCL2`（生成 `22 nt` `vsiRNA`）具有严格的层级功能冗余：当 `DCL4` 缺失或受病毒抑制时，次级切割酶 `DCL2` 接替加工病毒 `dsRNA`，且其生成的 `22 nt` 小 RNA 能高效触发 `RDR6` 依赖的次级 `vsiRNA` 指数扩增，唯有同时敲除 `*DCL2*` 与 `*DCL4*` 才会阻断胞质抗 RNA 病毒初级与次级小 RNA 的生物合成。当病毒利用 F-box 抑制子 `P0` 靶向清除宿主 `AGO1` 蛋白时，会同步触发宿主体内两条基于内源小 RNA 失活的去抑制回路：① 正常状态下依赖 `AGO1–miR403` 切割抑制的次级效应蛋白 **`*AGO2*` mRNA 解除阻遏并大量翻译积累**（且 `AGO2` 不受 `P0` 降解），迅速接管病毒 RNA 的序列特异切割；② 正常状态下受 `AGO1–miR482/2118/472–phasiRNA` 通路维持低表达的数十至上百个**胞内 `NLR` 抗病受体转录本同步解除转录后抑制而显著上调**，整体增强宿主细胞的蛋白质免疫监控水平。

??? question "2. 除 `DCL–RDR–AGO` 介导的抗病毒 RNA 沉默与胞内 `NLR` 受体（如 `N`、`Rx`、`Sw-5b`）外，植物针对病毒“缺乏独立蛋白质合成机器、必须依赖宿主翻译系统”这一弱点，还演化出了哪两类机制迥异的蛋白质层面抗病毒策略？"
    **参考答案与解析：**第一类是**主动下调宿主全局翻译容量的质膜激酶信号通路（`NIK1–RPL10A–LIMYB`）**：质膜类受体激酶 `NIK1` 在双生病毒感染触发 `Thr474` 磷酸化激活后，驱动核糖体蛋白 `RPL10A` 入核并与转录因子 `LIMYB` 形成转录阻遏复合物，系统性下调宿主核糖体生物合成与翻译相关基因表达，使高度依赖高通量翻译的双生病毒 mRNA 无法有效合成病毒蛋白。第二类是**阻断病毒招募翻译起始复合物的隐性抗病机制（`*eIF4E / eIF(iso)4E*` 等位变异）**：马铃薯 Y 病毒科等正链 RNA 病毒基因组 5' 端共价连接的 `VPg` 蛋白必须结合宿主特定亚型的帽结合翻译起始因子才能启动翻译；当该特定亚型编码基因发生界面氨基酸替换（自然隐性等位基因或 CRISPR 精准编辑）而丧失与 `VPg` 的亲和力时，植物依靠基因组中功能冗余的同源旁系亚型维持自身正常生长发育，病毒则因翻译起始受阻而无法完成侵染循环。

??? question "3. 结合图 11.2（Kellari 等 2026 原图）分析：① 植物向病原真菌递送外泌小 RNA 主要有哪些候选物理载体？如何设计严谨的生化实验区分候选小 RNA 是包裹于 `TET8` 细胞外囊泡内腔还是结合于囊泡外部？② 为什么宿主 `RDR6` 扩增活性决定了局部根部或叶部真菌侵染能否引发全株跨器官的系统性跨界 RNA 防御？"
    **参考答案与解析：**
    1. **候选递送载体与生化鉴别准则**：候选途径主要包括 **`TET8 / PEN1` 标记的细胞外囊泡（`EVs`）腔内包裹运输**、**囊泡外 RNA 结合蛋白（`RBPs / AGO`）核糖核蛋白复合物护送**以及潜在的游离外泌形式。鉴别囊泡内外定位需在密度梯度纯化囊泡级分后实施**去垢剂膜保护实验**：若单独加入 `RNase A`（及蛋白酶 K 消化外部结合蛋白）处理后小 RNA 仍保持完整，而预先加入去垢剂 `Triton X-100` 破坏脂双层膜结构后再经 `RNase A` 处理则完全降解，即可证明该小 RNA 确实包裹于脂双层囊泡内腔。
    2. **`RDR6` 在全株系统移动中的放大作用**：若缺乏宿主 `RDR6` 活性，局部侵染位点产生的初级小 RNA 分子数量有限，经胞间连丝短距离扩散数层细胞后即因稀释而低于有效浓度阈值（图 11.2B、D）；唯有依赖植物胞质 `RDR6` 催化的次级双链合成与循环切割产生高丰度次级 `siRNAs`，小 RNA 信号方能大量装载进入伴胞及韧皮部/木质部维管长距离运输系统，实现根部与地上冠层之间的全株系统性防护（图 11.2C、E）。

??? question "4. 某研究者利用双靶点 CRISPR/Cas9 将一段受病原菌诱导表达的长链非编码 RNA（`lncRNA-X`）对应的 1.2 kb 基因组区段整段切除，发现纯合缺失突变体对病原菌高度感病，遂得出结论：“`lncRNA-X` 转录本通过反式互作正调控植物抗病性”。请指出该实验设计未能排除的替代解释，并给出确证 RNA 转录本功能的实验方案。"
    **参考答案与解析：**整段删除 1.2 kb 基因组 DNA 序列同时改变了三个不同层面的分子要素，无法单一归因于成熟 `lncRNA-X` 分子的反式功能：① 被删除的基因组 DNA 片段本身可能包含调控邻近编码抗病蛋白基因表达所必需的**顺式增强子（enhancer）、绝缘子或启动子元件**；② 可能是 RNA 聚合酶 II 跨过该基因座进行转录延伸的动作本身通过局部染色质开放影响了邻近基因；③ 才是转录生成的 `lncRNA-X` 分子自身的反式生物学活性。严谨的确证方案包括：在不删除内源基因组序列的前提下，于转录起始位点下游精准插入强转录终止信号盒（`poly(A)` 终止子）或采用转录后 RNAi 敲降验证表型；最为关键的决定性证据是在缺失突变体背景的其他染色体位点导入外源表达框开展**反式异位遗传回补（trans-complementation）**——唯有异位表达成熟 `lncRNA-X` 转录本能够恢复野生型抗病表型，方可严格证实其作为反式调控 RNA 分子的功能。

??? question "5. 对处于开花结实期的拟南芥母株叶片接种丁香假单胞菌，收获其直接结出的种子（`S1` 代）并在无菌土壤中培育，观察到 `S1` 代幼苗的抗病性显著强于未接种亲本的后代。为什么不能仅凭 `S1` 代数据将该现象定义为“跨代表观遗传免疫记忆（Transgenerational Epigenetic Memory）”？"
    **参考答案与解析：**当亲本母株（`P0`）在生殖生长期遭受病原菌侵染时，母体花器官内正在发育的配子体、受精胚珠以及 **`S1` 代胚胎、胚乳与种皮本身已处于侵染母体的生理内环境中**，直接暴露于母体系统性升高的水杨酸、防御次生代谢物、碳氮营养重分配乃至潜在的微量种子内生菌群变化之中；因此在演化与表观遗传学规范中，仅在 `S1` 代检出的表型改变属于直接环境暴露范畴的**代际效应或母体效应（intergenerational / maternal effect）**。要确立严格意义上的**跨代表观遗传免疫记忆**，必须将 `S1` 代植株全程置于无病原胁迫的均一对照环境中自交繁育，证明从未以任何发育阶段直接接触初始胁迫信号的**孙代（`S2`）乃至曾孙代（`S3`）**仍稳定遗传显著的免疫预激表型，并进一步锁定介导该表型传递的特异位点 DNA 甲基化或组蛋白修饰因果证据。

---

## 11.9 参考文献

1. Baumberger N, Tsai CH, Lie M, et al. The *Polerovirus* silencing suppressor P0 targets ARGONAUTE proteins for degradation. *Curr Biol*, 2007, 17: 1609–1614.
2. Bendahmane A, Kanyuka K, Baulcombe DC. The *Rx* gene from potato controls separate virus resistance and cell death responses. *Plant Cell*, 1999, 11: 781–792.
3. Blevins T, Rajeswaran R, Shivaprasad PV, et al. Four plant Dicers mediate viral small RNA biogenesis and DNA virus induced silencing. *Nucleic Acids Res*, 2006, 34: 6233–6246. DOI: 10.1093/nar/gkl886.
4. Boccara M, Sarazin A, Thiébeauld O, et al. The *Arabidopsis* miR472-RDR6 silencing pathway modulates PAMP- and effector-triggered immunity through the post-transcriptional control of disease resistance genes. *PLoS Pathog*, 2014, 10: e1003883.
5. Borges F, Martienssen RA. The expanding world of small RNAs in plants. *Nat Rev Mol Cell Biol*, 2015, 16: 727–741.
6. Cai Q, Qiao L, Wang M, et al. Plants send small RNAs in extracellular vesicles to fungal pathogen to silence virulence genes. *Science*, 2018, 360: 1126–1129.
7. Caplan JL, Mamillapalli P, Burch-Smith TM, et al. Chloroplastic protein NRIP1 mediates innate immune receptor recognition of a viral effector. *Cell*, 2008, 132: 449–462.
8. Deleris A, Gallego-Bartolome J, Bao J, et al. Hierarchical action and inhibition of plant Dicer-like proteins in antiviral defense. *Science*, 2006, 313: 68–71.
9. Derrien B, Baumberger N, Schepetilnikov M, et al. Degradation of the antiviral component ARGONAUTE1 by the autophagy pathway. *Proc Natl Acad Sci USA*, 2012, 109: 15982–15986.
10. Ding SW, Voinnet O. Antiviral immunity directed by small RNAs. *Cell*, 2007, 130: 209–222.
11. Dowen RH, Pelizzola M, Schmitz RJ, et al. Widespread dynamic DNA methylation in response to biotic stress. *Proc Natl Acad Sci USA*, 2012, 109: E2183–E2191.
12. Gaffar FY, Koch A. Catch me if you can! RNA silencing-based improvement of antiviral plant immunity. *Viruses*, 2019, 11: 673. DOI: 10.3390/v11070673.
13. Harvey JJW, Lewsey MG, Patel K, et al. An antiviral defense role of AGO2 in plants. *PLoS One*, 2011, 6: e14639.
14. Holeski LM, Jander G, Agrawal AA. Transgenerational defense induction and epigenetic inheritance in plants. *Trends Ecol Evol*, 2012, 27: 618–626.
15. Kasschau KD, Xie Z, Allen E, et al. P1/HC-Pro, a viral suppressor of RNA silencing, interferes with *Arabidopsis* development and miRNA function. *Dev Cell*, 2003, 4: 205–217.
16. Kellari LM, Papadopoulou KK, Dalakouras A. Cross-kingdom RNAi: a universal mechanism of inter-organismal communication with many unknowns. *J Exp Bot*, 2026. DOI: 10.1093/jxb/eraf543.
17. Lakatos L, Csorba T, Pantaleo V, et al. Small RNA binding is a common strategy to suppress RNA silencing by several viral suppressors. *EMBO J*, 2006, 25: 2768–2780.
18. Li J, Huang H, Zhu M, et al. A plant immune receptor adopts a two-step recognition mechanism to enhance viral effector perception. *Mol Plant*, 2019, 12: 248–262.
19. Liu S, Li HY, Zhang T, et al. Organic fertilizer enhances the secretion of microRNAs from tomato roots to facilitate beneficial rhizosphere microorganism expansion and suppress *Ralstonia solanacearum* proliferation. *Microbiome*, 2025, 13: 159. DOI: 10.1186/s40168-025-02137-3.
20. Luna E, Bruce TJA, Roberts MR, et al. Next-generation systemic acquired resistance. *Plant Physiol*, 2012, 158: 844–853.
21. Melnyk CW, Molnar A, Baulcombe DC. Intercellular and systemic movement of RNA silencing signals. *EMBO J*, 2011, 30: 3553–3563.
22. Navarro L, Dunoyer P, Jay F, et al. A plant miRNA contributes to antibacterial resistance by repressing auxin signaling. *Science*, 2006, 312: 436–439.
23. Ni J, Mao W, Shi T, et al. A rice ceRNA module suppresses *Rhizoctonia solani*-induced cross-kingdom RNAi to reduce fungal pathogenicity. *Nat Commun*, 2026, 17: 4233. DOI: 10.1038/s41467-026-72158-5.
24. Raja P, Sanville BC, Buchmann RC, Bisaro DM. Viral genome methylation as an epigenetic defense against geminiviruses. *J Virol*, 2008, 82: 8997–9007.
25. Robaglia C, Caranta C. Translation initiation factors: a weak link in plant RNA virus infection. *Trends Plant Sci*, 2006, 11: 40–45.
26. Seo JS, Diloknawarit P, Park BS, Chua NH. ELF18-INDUCED LONG NONCODING RNA 1 evicts fibrillarin from mediator subunit to enhance *PATHOGENESIS-RELATED GENE 1* (*PR1*) expression. *New Phytol*, 2019, 221: 2067–2079.
27. Seo JS, Sun HX, Park BS, et al. ELF18-INDUCED LONG-NONCODING RNA associates with Mediator to enhance expression of innate immune response genes in *Arabidopsis*. *Plant Cell*, 2017, 29: 1024–1038.
28. Shivaprasad PV, Chen HM, Patel K, et al. A microRNA superfamily regulates nucleotide binding site–leucine-rich repeats and other mRNAs. *Plant Cell*, 2012, 24: 859–874.
29. Silhavy D, Molnár A, Lucioli A, et al. A viral protein suppresses RNA silencing and binds silencing-generated, 21- to 25-nucleotide double-stranded RNAs. *EMBO J*, 2002, 21: 3070–3080.
30. Slaughter A, Daniel X, Flors V, et al. Descendants of primed *Arabidopsis* plants exhibit resistance to biotic stress. *Plant Physiol*, 2012, 158: 835–843.
31. Tameling WIL, Baulcombe DC. Physical association of the NB-LRR resistance protein Rx with a Ran GTPase-activating protein is required for extreme resistance to *Potato virus X*. *Plant Cell*, 2007, 19: 1682–1694.
32. Truniger V, Aranda MA. Recessive resistance to plant viruses. *Adv Virus Res*, 2009, 75: 119–159.
33. Vargason JM, Szittya G, Burgyán J, Hall TMT. Size selective recognition of siRNA by an RNA silencing suppressor. *Cell*, 2003, 115: 799–811.
34. Wang M, Weiberg A, Dellota E Jr, Yamane D, Jin H. *Botrytis* small RNA Bc-siR37 suppresses plant defense genes by cross-kingdom RNAi. *Nat Plants*, 2017, 3: 16231.
35. Weiberg A, Wang M, Lin FM, et al. Fungal small RNAs suppress plant immunity by hijacking host RNA interference pathways. *Science*, 2013, 342: 118–123.
36. Whitham S, Dinesh-Kumar SP, Choi D, et al. The product of the tobacco mosaic virus resistance gene *N*: similarity to toll and the interleukin-1 receptor. *Cell*, 1994, 78: 1101–1115.
37. Yu Y, Zhou YF, Feng YZ, et al. Transcriptional landscape of pathogen-responsive lncRNAs in rice unveils the role of ALEX1 in jasmonate pathway and disease resistance. *Plant Biotechnol J*, 2020, 18: 679–690.
38. Zand Karimi H, Baldrich P, Rutter BD, et al. *Arabidopsis* apoplastic fluid contains sRNA- and circular RNA–protein complexes that are located outside extracellular vesicles. *Plant Cell*, 2022, 34: 1863–1881. DOI: 10.1093/plcell/koac043.
39. Zhai J, Jeong DH, De Paoli E, et al. MicroRNAs as master regulators of the plant NB-LRR defense gene family via the production of phased, trans-acting siRNAs. *Genes Dev*, 2011, 25: 2540–2553.
40. Zhang T, Zhao YL, Zhao JH, et al. Cotton plants export microRNAs to inhibit virulence gene expression in a fungal pathogen. *Nat Plants*, 2016, 2: 16153.
41. Zhang X, Yuan YR, Pei Y, et al. Cucumber mosaic virus-encoded 2b suppressor inhibits *Arabidopsis* Argonaute1 cleavage activity to counter plant defense. *Genes Dev*, 2006, 20: 3255–3268.
42. Zhu M, Jiang L, Bai B, et al. The intracellular immune receptor Sw-5b confers broad-spectrum resistance to tospoviruses through recognition of a conserved 21-amino acid viral effector epitope. *Plant Cell*, 2017, 29: 2214–2232.
43. Zorzatto C, Machado JPB, Lopes KVG, et al. NIK1-mediated translation suppression functions as a plant antiviral immunity mechanism. *Nature*, 2015, 520: 679–682.
