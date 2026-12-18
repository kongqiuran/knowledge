# PN结符号与注入类型：P⁺、N⁺、单边注入 / Junction Notation and Injection Types

> 英文关键词：**heavily doped p-type (p⁺)**, **heavily doped n-type (n⁺)**, **p⁺n junction**, **pn⁺ junction**, **single-sided (one-sided) injection**, **double-sided (two-sided) injection**.

## 一、上标“+”不是接正极 / The superscript “+” is not positive terminal

**上标“+”表示重掺杂（heavily doped），不是正极、也不是正偏。**

The superscript “+” means **heavily doped**, not positive polarity or forward bias.

| 符号 | 含义 | English |
| --- | --- | --- |
| P | P 型区，通常指普通掺杂 | p-type region |
| N | N 型区，通常指普通掺杂 | n-type region |
| P⁺ | 重掺杂 P 型 | heavily doped p-type / p⁺ region |
| N⁺ | 重掺杂 N 型 | heavily doped n-type / n⁺ region |
| PN | P 区和 N 区组成的结，是统称 | PN junction |
| P⁺N | P 侧重掺杂、N 侧普通或较轻掺杂 | p⁺n junction |
| PN⁺ | N 侧重掺杂、P 侧普通或较轻掺杂 | pn⁺ junction |
| P⁺N⁺ | 两边都重掺杂 | p⁺n⁺ junction |

特别注意：

- **P⁺** 读作“P plus”，不是“P positive terminal”；
- **“P 接正、N 接负”** 说的是外加电压极性，即 P 区接电源正极，N 区接负极，也就是**正向偏置 / forward bias**；
- 不要把上标“+”和外加正偏混为一谈。

## 二、PN 结符号与单边注入 / Junction labels and injection

### 1. P⁺N 结 / p⁺n junction

- P 侧重掺杂，N 侧普通或轻掺杂；
- 强不对称结 / strongly asymmetric junction；
- 正偏时，P⁺区的空穴大量注入 N 区；
- N 区电子注入 P⁺区极少；
- 属于**单边注入 / one-sided injection**；
- 主要注入载流子：空穴 / holes。

### 2. PN⁺ 结 / pn⁺ junction

- N 侧重掺杂，P 侧普通或轻掺杂；
- 也是强不对称结；
- 正偏时，N⁺区的电子大量注入 P 区；
- P 区空穴注入 N⁺区极少；
- 也属于**单边注入 / one-sided injection**；
- 主要注入载流子：电子 / electrons；
- 它是 P⁺N 的左右镜像。

### 3. 普通 PN 结 / ordinary pn junction

- 如果两边掺杂差不多，正偏时两边都有明显注入；
- 属于**双边注入 / double-sided injection**；
- 如果两边掺杂差很多，则也会表现出单边注入；
- 所以“PN”只是统称，是否单边要看**掺杂比例 / doping ratio**，不能只看字母。

### 4. P 或 N 单独一个区域

- 只是 P 型区或 N 型区，不是结；
- 单独一个区域谈不上少子注入或单边注入。

### 5. P⁺N⁺ 结 / p⁺n⁺ junction

- 两边都是重掺杂；
- 不一定叫单边注入，两边都重，要看哪边更重；
- 耗尽层极薄，容易发生隧穿 / tunneling，常见于隧道二极管、齐纳二极管或欧姆接触相关讨论。

## 三、少子、多子、单边、大注入的区分 / Clearing up the terms

**少子注入 / minority-carrier injection**：正偏时多数载流子越结，进入对方中性区后变成少子。这是 PN 结正偏的核心现象。

**“多子注入” / majority-carrier injection**：通常不是和少子注入并列的独立分类。同一个过程，从来源侧看是多数载流子，从接收侧看就是少子。英文更常说：

- majority carriers are injected across the junction;
- they become excess minority carriers in the neutral region.

**单边注入 / single-sided injection**：说的是注入主要来自一边，是由掺杂不对称造成的。

**双边注入 / double-sided injection**：两边掺杂相近，两边注入都明显。

**小注入 / low-level injection**：注入的少子远少于多子，多子浓度基本不变。

**大注入 / high-level injection**：注入载流子接近多子浓度，多子浓度也明显变化，出现电导调制。

## 四、英文答题句式 / Exam sentences

- The “+” superscript denotes heavy doping, not positive polarity. For example, p⁺ means a heavily doped p-type region.
- In a p⁺n junction, the p-side is heavily doped while the n-side is more lightly doped, so under forward bias the injection is essentially one-sided.
- In a p⁺n junction, holes are injected from the p⁺ region into the n region, while electron injection from the n region is negligible.
- In a pn⁺ junction, electrons are injected from the n⁺ region into the p region.
- For a nearly symmetric pn junction, both sides inject significantly, which is called double-sided injection.
- “P connected to the positive terminal” refers to forward bias, not to the “+” superscript in p⁺.

## 相关笔记 / Related notes

- [[两边同时掺杂变重]]
- [[单边掺杂变重]]
- [[PN结正偏与反偏]]
- [[能带图：平衡与非平衡]]