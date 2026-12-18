# PN结正偏与反偏：怎么接、载流子怎么走

一句话：**P 接正、N 接负是正偏（导通）；反过来 P 接负、N 接正是反偏（截止）。**

口诀：**正偏 = P 接正，反着接就是反偏。**

## 一、先分清接法（最容易忘的地方）

- **正偏（正向偏置）**：P 区接电源**正极**，N 区接电源**负极**；
- **反偏（反向偏置）**：P 区接电源**负极**，N 区接电源**正极**。

注意：这里的“P 接正”说的是**电源正极**，不是 P 型半导体带正电（P 区和 N 区整体都是电中性的）。

<svg viewBox="0 0 560 430" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="PN结正偏与反偏接法和载流子运动对比">
  <rect x="18" y="14" width="524" height="198" rx="14" fill="#f0fdfa" stroke="#99f6e4" stroke-width="1.5"/>
  <text x="40" y="38" font-size="16.5" font-weight="700" fill="#0f766e">① 正偏（导通）：P 接正极，N 接负极</text>
  <rect x="60" y="50" width="190" height="54" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>
  <rect x="250" y="50" width="60" height="54" fill="#e2e8f0" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/>
  <rect x="310" y="50" width="190" height="54" fill="#fee2e2" stroke="#dc2626" stroke-width="1.8"/>
  <text x="155" y="83" font-size="16" font-weight="700" text-anchor="middle" fill="#1d4ed8">P 区</text>
  <text x="405" y="83" font-size="16" font-weight="700" text-anchor="middle" fill="#b91c1c">N 区</text>
  <text x="280" y="82" font-size="12.5" text-anchor="middle" fill="#475569">耗尽层</text>
  <text x="280" y="98" font-size="12" text-anchor="middle" fill="#475569">窄</text>
  <line x1="125" y1="124" x2="360" y2="124" stroke="#2563eb" stroke-width="2.4"/>
  <polygon points="360,124 348,118 348,130" fill="#2563eb"/>
  <text x="242" y="117" font-size="12.5" font-weight="700" text-anchor="middle" fill="#1d4ed8">空穴 P → N</text>
  <line x1="425" y1="148" x2="190" y2="148" stroke="#dc2626" stroke-width="2.4"/>
  <polygon points="190,148 202,142 202,154" fill="#dc2626"/>
  <text x="318" y="141" font-size="12.5" font-weight="700" text-anchor="middle" fill="#b91c1c">电子 N → P</text>
  <path d="M155,104 L155,180 L230,180" fill="none" stroke="#475569" stroke-width="1.8"/>
  <path d="M405,104 L405,180 L340,180" fill="none" stroke="#475569" stroke-width="1.8"/>
  <rect x="230" y="162" width="110" height="36" rx="8" fill="#ffffff" stroke="#475569" stroke-width="1.6"/>
  <text x="250" y="187" font-size="21" font-weight="700" text-anchor="middle" fill="#dc2626">+</text>
  <text x="285" y="185" font-size="12.5" text-anchor="middle" fill="#475569">电源</text>
  <text x="320" y="187" font-size="21" font-weight="700" text-anchor="middle" fill="#1d4ed8">−</text>

  <rect x="18" y="220" width="524" height="198" rx="14" fill="#fef2f2" stroke="#fecaca" stroke-width="1.5"/>
  <text x="40" y="244" font-size="16.5" font-weight="700" fill="#b91c1c">② 反偏（截止）：P 接负极，N 接正极</text>
  <rect x="60" y="256" width="155" height="54" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>
  <rect x="215" y="256" width="130" height="54" fill="#e2e8f0" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/>
  <rect x="345" y="256" width="155" height="54" fill="#fee2e2" stroke="#dc2626" stroke-width="1.8"/>
  <text x="137" y="289" font-size="16" font-weight="700" text-anchor="middle" fill="#1d4ed8">P 区</text>
  <text x="422" y="289" font-size="16" font-weight="700" text-anchor="middle" fill="#b91c1c">N 区</text>
  <text x="280" y="288" font-size="12.5" text-anchor="middle" fill="#475569">耗尽层</text>
  <text x="280" y="304" font-size="12" text-anchor="middle" fill="#475569">宽</text>
  <text x="280" y="340" font-size="13" font-weight="700" text-anchor="middle" fill="#475569">多数载流子被挡住，扩散过不去</text>
  <text x="280" y="362" font-size="12.5" text-anchor="middle" fill="#b91c1c">只有少子漂移：空穴 N → P，电子 P → N（很小）</text>
  <path d="M155,310 L155,386 L230,386" fill="none" stroke="#475569" stroke-width="1.8"/>
  <path d="M405,310 L405,386 L340,386" fill="none" stroke="#475569" stroke-width="1.8"/>
  <rect x="230" y="368" width="110" height="36" rx="8" fill="#ffffff" stroke="#475569" stroke-width="1.6"/>
  <text x="250" y="393" font-size="21" font-weight="700" text-anchor="middle" fill="#1d4ed8">−</text>
  <text x="285" y="391" font-size="12.5" text-anchor="middle" fill="#475569">电源</text>
  <text x="320" y="393" font-size="21" font-weight="700" text-anchor="middle" fill="#dc2626">+</text>
</svg>

## 二、正偏时载流子怎么动

P 接正、N 接负，外加电场从 P 指向 N，与内建电场方向相反，结果：

- **势垒降低**：V<sub>bi</sub> 变成 V<sub>bi</sub> − V；
- **耗尽层变窄**：挡路的离子层变薄；
- **多数载流子被电源推向结区**：
  - P 区的空穴被正极排斥，往右越过结区进入 N 区（**空穴 P → N**）；
  - N 区的电子被负极排斥，往左越过结区进入 P 区（**电子 N → P**）；
- 两边多子都往结区涌，扩散运动占上风 → 形成较大的正向电流，**导通**；
- 进入对面的多子变成对方的少子（少子注入），靠边界复合和外电路搬运继续维持电流。

记忆：**正偏像“推着多子过桥”，桥变窄、门变低，两边一起涌过去。**

## 三、反偏时载流子怎么动

P 接负、N 接正，外加电场与内建电场同向，结果：

- **势垒升高**：V<sub>bi</sub> 变成 V<sub>bi</sub> + |V|；
- **耗尽层变宽**：挡路的离子层变厚；
- **多数载流子被拉离结区**：
  - P 区空穴被负极吸引，往左缩回 P 区；
  - N 区电子被正极吸引，往右缩回 N 区；
  - 多数载流子扩散被挡住，过不去；
- **只有少数载流子能漂移过去**：
  - P 区的少子电子被 N 侧正极吸引，漂过结区进入 N 区（**电子 P → N**）；
  - N 区的少子空穴被 P 侧负极吸引，漂过结区进入 P 区（**空穴 N → P**）；
- 少子本来就极少，所以反向电流非常小，**几乎不导通（截止）**；只有反偏电压过大才会击穿。

记忆：**反偏像“把多子往后拉、把少子吸过去”，门高墙厚，只有漏网的少子形成微小电流。**

## 四、对照表

| 项目 | 正偏 | 反偏 |
| --- | --- | --- |
| 接法 | P 接正极，N 接负极 | P 接负极，N 接正极 |
| 外加电场方向 | P → N，与内建电场相反 | N → P，与内建电场同向 |
| 势垒 | 降低（V<sub>bi</sub> − V） | 升高（V<sub>bi</sub> + \|V\|） |
| 耗尽层 | 变窄 | 变宽 |
| 多数载流子 | 被电源推着越过结区 | 被拉离结区，扩散被挡住 |
| 少数载流子 | 边界少子被注入抬高 | 边界少子被抽走，趋近 0 |
| 空穴净运动 | P → N（多子扩散） | N → P（少子漂移） |
| 电子净运动 | N → P（多子扩散） | P → N（少子漂移） |
| 电流 | 很大，随电压指数增大，导通 | 极小，近似 0，截止 |

## 五、三个容易混的点

- **方向别背反**：空穴和电子带电极性相反，所以它们总是往相反方向走；但正偏时两者形成的**电流方向都是 P → N**（正电荷运动方向）。
- **不是 P 接正就一定导通得很猛**：硅管要正偏电压大约 0.7V（锗管约 0.3V）才明显导通。
- **反偏并不是完全没有电流**：少子漂移形成很小的反向饱和电流，只是远小于正向电流。

## 相关笔记

- [[PN结符号与注入类型]] —— P⁺、N⁺ 与单边/双边注入
- [[能带图：平衡与非平衡]] —— 平衡、正偏注入、反偏抽取与光照的能带
- [[PN结]] —— PN 结总览与单向导电
- [[PN结的形成]] —— 扩散、漂移和内建电场的来历
- [[扩散与载流子分布]] —— 扩散和载流子浓度分布
- [[PN结两侧载流子浓度关系]] —— 正偏反偏时边界少子的指数关系
- [[外界条件变化时分布图怎么变]] —— 正偏反偏时电荷、电场、电势、载流子图怎么变
- [[耗尽层内的位置分布]] —— 四张基础分布图
- [[PN区载流子符号速记]] —— n、p、N 等符号速记