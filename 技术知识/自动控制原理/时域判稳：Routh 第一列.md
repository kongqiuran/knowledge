# Stability in the Time Domain: Routh's First Column
### 时域看稳定：只看 Routh 第一列（卡片）

**One-liner / 一句话**：Time-domain stability has **one** criterion — every root of the closed-loop characteristic equation must lie in the open left half-plane. To get that without solving for roots, there is **one** hand tool: build the Routh array and read its **first column**. All positive, no zero ⇒ stable.

中文：判稳就一句话——**闭环特征根全在左半平面**。不看根也能判，靠 Routh 表**第一列**。

---

## 1. The criterion

\[
1+G(s)H(s)=0\ \Longrightarrow\ a_0s^n+a_1s^{n-1}+\cdots+a_n=0
\]

**稳定 \(\iff\) 这个方程的所有根实部为负 \(\iff\) 全在开左半平面。**

中文：注意用的是**闭环**特征方程（\(1+GH=0\) 展开），不是开环 \(G(s)\) 的分母。

## 2. Step 1 — scan the coefficients first

把首项系数化成正（\(a_0>0\)，否则整体乘 \(-1\)），然后查两件事：

| 查什么 | 不合格的长相 | 结论 |
| --- | --- | --- |
| **① 是否全部为正** | 有任何一个负号 | **必不稳，直接结束** |
| **② 是否有 0 / 缺项** | 某个系数为 0（如 \(s^3+2s+1\) 缺 \(s^2\)） | **必不稳，直接结束** |

**这两个说法是一回事**：缺项就是那一项系数为 0。一起查即可。

**为什么**：若所有根都在左半平面，多项式能分解成

\[
a_0\prod(s+a_i)\prod\left[(s+\alpha_j)^2+\beta_j^2\right],\quad a_i>0,\ \alpha_j>0
\]

每个因子系数全正，正系数相乘仍然全正 ⇒ **系数不可能出现负数或 0**。逆否即得上面两条。

**但方向只有一个**：

| 看到 | 能下什么结论 |
| --- | --- |
| 有负号 / 有 0 / 缺项 | **必不稳**（一票否决，可以直接写答案） |
| 系数全为正 | **什么也不能说**，必须进 Step 2 |

反例：\(s^3+s^2+s+6\) 系数全正，却有 2 个右半平面根。

## 3. Step 2 — build the array (the "cross-multiply" rule)

**前两行直接抄系数，隔一个取一个**：

| | 第 1 列 | 第 2 列 | 第 3 列 |
| --- | --- | --- | --- |
| \(s^n\) | \(a_0\) | \(a_2\) | \(a_4\) |
| \(s^{n-1}\) | \(a_1\) | \(a_3\) | \(a_5\) |

**第三行起，每个新元素都是"交叉相乘再除以上一行首元"**：

```
       上一行：  R2[0]    R2[1]
       上上行：  R1[0]    R1[1]

新元素 = ( R2[0] × R1[1] − R1[0] × R2[1] ) ÷ R2[0]
```

\[
\boxed{\text{新元素}=\frac{\text{上一行首元}\times\text{上上行的下一项}-\text{上上行的首元}\times\text{上一行的下一项}}{\text{上一行首元}}}
\]

**三条手算技巧**

1. 每行算到"出现 0 为止"，后面的列不必算。
2. 可以随时整行约分、缩放，**只看符号，不看大小**。
3. 最后一行只有一项，等于 \(a_n\)。

## 4. Step 3 — read the first column

\[
\boxed{\text{第一列变号次数}=\text{右半平面根的个数}}
\]

| 第一列 | 变号次数 | 结论 |
| --- | --- | --- |
| 全正 / 全负（首项已化正时即全正） | **0** | **稳定** |
| 变号 1 次 | 1 | 不稳（1 个右半平面根） |
| 变号 2 次 | 2 | 不稳（通常是一对共轭根） |
| 出现 **0** | — | 有对称根，见第 6 节 |

中文：**变号 0 次就是稳；变几次号就有几个根在右边。**

## 5. Worked examples

**例 1（三阶，稳定）**：\(s^3+6s^2+11s+6=0\)

| | 第 1 列 | 第 2 列 |
| --- | --- | --- |
| \(s^3\) | \(1\) | \(11\) |
| \(s^2\) | \(6\) | \(6\) |
| \(s^1\) | \(\dfrac{6\times11-1\times6}{6}=10\) | \(0\) |
| \(s^0\) | \(6\) | |

第一列 \(1,\ 6,\ 10,\ 6\) 全正 ⇒ **变号 0 次 ⇒ 稳定**（真实根 \(-1,-2,-3\)）。

**例 2（四阶，不稳）**：\(s^4+2s^3+3s^2+4s+5=0\)

| | 第 1 列 | 第 2 列 |
| --- | --- | --- |
| \(s^4\) | \(1\) | \(3\) |
| \(s^3\) | \(2\) | \(4\) |
| \(s^2\) | \(\dfrac{2\times3-1\times4}{2}=1\) | \(\dfrac{2\times5-1\times0}{2}=5\) |
| \(s^1\) | \(\dfrac{1\times4-2\times5}{1}=-6\) | \(0\) |
| \(s^0\) | \(\dfrac{(-6)\times5-1\times0}{-6}=5\) | |

第一列 \(1,\ 2,\ 1,\ -6,\ 5\) → 符号 \(+,+,+,-,+\) ⇒ **变号 2 次 ⇒ 2 个右半平面根 ⇒ 不稳定**。

**注意**：这个方程系数 \(1,2,3,4,5\) 全为正，Step 1 放它过去，Step 3 才抓住。

## 6. When the first column contains 0

**情形 A｜只有首元为 0（整行不全为 0）→ 用 \(\varepsilon\)**

拿一个很小的正数 \(\varepsilon\) 顶替那个 0，照常往下推，最后令 \(\varepsilon\to0^+\) 看符号。

例：\(s^3+s^2-s-1=0\)（根 \(-1,-1,+1\)），\(s^1\) 行首元 \(=0\)，用 \((\varepsilon,0)\) 得 \(s^0\) 行 \(=-1\)，第一列 \(1,1,\varepsilon,-1\) ⇒ 变号 1 次 ⇒ 1 个右半平面根 ⇒ 不稳定。

**情形 B｜整行为 0 → 用辅助方程**

用**全零行的上一行**系数构造 \(A(s)\)：

- \(A(s)=0\) 的根就是那对**关于原点对称**的根
- 对 \(A(s)\) 求导，用 \(\dfrac{dA}{ds}\) 的系数**替换掉全零行**，继续排表

例：\(s^3+3s^2+2s+6=0\)，\(s^1\) 行首元 \(=\dfrac{3\times2-1\times6}{3}=0\)，用 \(s^2\) 行构造 \(A(s)=3s^2+6\Rightarrow s=\pm j\sqrt2\) ⇒ **一对纯虚根 ⇒ 临界稳定**（振荡频率 \(\sqrt2\)）。

**首元为 0 ≠ 一定临界**。它只说明"出现对称根"：

| 对称根 | 结论 |
| --- | --- |
| \(\pm j\omega\) | 临界稳定（工程上算不稳） |
| \(\pm a\)（一左一右） | 不稳定 |
| 原点重根 | 不稳定 |

## 7. Why this rule works (short version)

把系数摆成 Hurwitz 矩阵（第 1 行奇数下标、第 2 行偶数下标，每两行右移一格）：

\[
H=\begin{bmatrix} a_1 & a_3 & 0\\ a_0 & a_2 & 0\\ 0 & a_1 & a_3\end{bmatrix}
\]

**对 \(H\) 做高斯消元，消出来的主元就是 Routh 第一列**；而顺序主子式 \(\Delta_k\) 等于前 \(k\) 个主元的连乘。

\[
\Delta_1=p_1,\quad \Delta_2=p_1p_2,\quad \Delta_3=p_1p_2p_3
\]

所以"第一列全正" \(\iff\) "所有 \(\Delta_k>0\)" \(\iff\) Hurwitz 条件成立 \(\iff\) 稳定。

中文：Routh 表是 Hurwitz 行列式的手算加速版——**行列式是结果，消元主元是过程，两者是同一批数。**

## 8. Common pitfalls

1. **用开环分母排表**——必须用闭环特征方程 \(1+GH=0\) 展开式，否则 \(K\) 会漏。
2. **忘了先化 \(a_0>0\)**——否则"全负"也会被误读成"不变号"。
3. **缺项不补 0**——必须把 \(s\) 的每个次幂都占位，否则整张表错位。
4. **首元为 0 时硬除**——必须换 \(\varepsilon\) 或辅助方程。
5. **把"系数全正"当结论**——它只是必要条件，\(s^3+s^2+s+6\) 就是反例。

## 9. Where this sits among the three methods

| 方法 | 判稳看什么 | 一句话 |
| --- | --- | --- |
| **时域** | Routh 第一列变号次数 | **数根** |
| 根轨迹 | 极点有没有越过 \(j\omega\) 轴 | 看位置 |
| 频域 | \(\gamma>0\) 且 \(K_g>0\) dB；Nyquist \(Z=P-2N\) | 看余量 |

三者都在数"右半平面有几个根"，结论必须一致——这也是最好的自查手段。

## 10. Answer sentences

- "The closed-loop characteristic equation is \(1+G(s)H(s)=0\)."
- "All coefficients are positive, so the necessary condition is satisfied and the Routh array must be constructed."
- "The first column of the Routh array has no sign change, therefore there are no roots in the right half-plane and the system is stable."
- "The first column changes sign twice, so two roots lie in the right half-plane and the system is unstable."
- "A zero in the first column means a pair of roots symmetric about the origin; the auxiliary equation \(A(s)=0\) gives them directly."

## 11. Self-check

For \(G(s)=\dfrac{K}{s(s+1)(s+2)}\), \(H=1\), find the range of \(K\) for stability.

Answer: characteristic equation \(s^3+3s^2+2s+K=0\). Coefficients \(1,3,2,K>0\) ⇒ \(K>0\) (Step 1).

| | 第 1 列 | 第 2 列 |
| --- | --- | --- |
| \(s^3\) | 1 | 2 |
| \(s^2\) | 3 | \(K\) |
| \(s^1\) | \(\dfrac{6-K}{3}\) | 0 |
| \(s^0\) | \(K\) | |

第一列全正要求 \(\dfrac{6-K}{3}>0\) 且 \(K>0\) ⇒ **\(0<K<6\)**。\(K=6\) 时 \(s^1\) 行首元为 0，辅助方程 \(3s^2+6=0\Rightarrow s=\pm j\sqrt2\)，**临界稳定，振荡频率 \(\sqrt2\) rad/s**。

## Related

- [[自动控制原理整体框架]] —— 整门课的主线，判稳是第 ② 步
- [[根轨迹：一个方程、两条条件、两个增益]] —— 同一个 \(K_{\text{crit}}=6\) 从根轨迹看是"过虚轴"
- [[时域判稳：题型清单与十道题]] —— 十道例题，覆盖归一化 / ε / 辅助方程 / 参数范围等全部卡点
- [[频域判稳：三步与五个例子]] —— 同一个临界增益从频域（相角 −180° 处的幅值）看出来
- [[时域、频域与根轨迹三种方法]] —— 三种判稳口径的对照
- [[TSGSHS：T(s)、G(s)、H(s)三个传递函数]] —— 特征方程 \(1+GH=0\) 的来历
- [[时域准确度：三种跟住能力与三个误差系数]] —— 稳态误差与三个误差系数
- [[状态空间表达式：u是外力，x是记忆]] —— 状态矩阵 A 的特征值 \(\det(sI-A)=0\) 就是这里的特征方程
- 待建：二阶系统指标 / 伯德图与稳定裕度