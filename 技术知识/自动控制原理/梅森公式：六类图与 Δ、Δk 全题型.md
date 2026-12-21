# Mason's Gain Formula: Six Diagram Types, \(\Delta\), and \(\Delta_k\)
### 梅森公式：六类图、所有回路组合与 Δk（卡片）

**One-liner / 一句话**：Mason's formula is only **four lists**: forward paths \(P_k\), loop gains \(L_i\), non-touching loop products for \(\Delta\), and the loops avoided by each path for \(\Delta_k\).

中文：梅森公式不是直接套一个长式子，而是按顺序列四张清单：**路、圈、互不接触的圈、每条路避开了哪些圈**。

\[
\boxed{T=\frac{\sum_{k}P_k\Delta_k}{\Delta}}
\]

\[
\boxed{\Delta=1-\sum_iL_i+\sum_{i<j}L_iL_j-\sum_{i<j<k}L_iL_jL_k+\cdots}
\]

> **Only non-touching loops enter the product terms.** 两两乘积只取互不接触的两条回路；三三乘积只取三条都互不接触的回路，符号继续交替。

---

## 1. The five symbols you must read correctly

| Symbol | English meaning | 中文判断方法 |
| --- | --- | --- |
| \(P_k\) | gain of forward path \(k\) | 从输入到输出的第 \(k\) 条**不重复经过节点**的路，把经过的支路增益相乘 |
| \(L_i\) | gain of loop \(i\) | 沿闭合回路走一圈，把所有支路增益相乘，**负号也乘进去** |
| touch | share at least one node | 两条回路只要**共用一个节点**就算接触；线条交叉但没有共同节点不算 |
| \(\Delta\) | graph determinant | 整张图共用同一个分母；按 \(1-\) 单圈 \(+\) 双圈 \(-\) 三圈写 |
| \(\Delta_k\) | cofactor for path \(P_k\) | 把碰到第 \(k\) 条前向通路的回路增益设为 0，再从 \(\Delta\) 得到 |

**最容易错的一句**：\(\Delta_k\) 不是“第 \(k\) 条回路的 \(\Delta\)”，而是**第 \(k\) 条前向通路对应的修正项**。

### The fixed six-step method

1. Mark the input and the requested output.
2. List **all** forward paths \(P_1,P_2,\ldots\).
3. List **all** loops \(L_1,L_2,\ldots\), including their signs.
4. Make a touching table; build \(\Delta\) with non-touching products only.
5. For each \(P_k\), find the loops it avoids and write \(\Delta_k\).
6. Substitute once, then check with a simpler block-diagram reduction if possible.

中文：先找路，再找圈；先判断碰不碰，再写 \(\Delta\)；最后逐条路径写 \(\Delta_k\)。不要一边看图一边直接往总公式里塞。

---

## 2. Example 1 — one forward path, one loop

<svg style="width:100%;max-width:720px;height:auto;display:block;margin:12px auto;" viewBox="0 0 720 285" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ms1-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#1f2937"/></marker></defs><rect width="720" height="285" fill="#ffffff"/><!--PREFIX:ms1--><path d="M 80 110 L 220 110" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms1-arrow)"/><text x="150" y="91" font-family="Arial, sans-serif" font-size="16" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 270 110 L 560 110" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms1-arrow)"/><text x="415" y="88" font-family="Arial, sans-serif" font-size="18" fill="#1d4ed8" text-anchor="middle" font-weight="normal">G</text><path d="M 590 135 L 590 205 L 245 205 L 245 133" fill="none" stroke="#c2410c" stroke-width="2.4"  marker-end="url(#ms1-arrow)"/><text x="418" y="228" font-family="Arial, sans-serif" font-size="18" fill="#c2410c" text-anchor="middle" font-weight="normal">-H</text><circle cx="55" cy="110" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="55" y="116" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">R</text><circle cx="245" cy="110" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="245" y="116" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">E</text><circle cx="590" cy="110" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="590" y="116" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">C</text><text x="60" y="265" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="start" font-weight="normal">P(C) = G</text><text x="250" y="265" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="start" font-weight="normal">P(E) = 1</text><text x="440" y="265" font-family="Arial, sans-serif" font-size="17" fill="#c2410c" text-anchor="start" font-weight="normal">L1 = -GH</text></svg>

这里的节点 \(E\) 就是比较点后的误差。只有一条回路：

\[
L_1=-GH,\qquad \Delta=1-L_1=1+GH
\]

回路同时碰到通往 \(C\) 和通往 \(E\) 的前向通路，所以两种情况的 \(\Delta_1\) 都是 1。

| Requested output | Forward path | \(\Delta_1\) | Result |
| --- | --- | --- | --- |
| \(C/R\) | \(P_1=G\) | 1 | \(\boxed{\dfrac{C}{R}=\dfrac{G}{1+GH}}\) |
| \(E/R\) | \(P_1=1\) | 1 | \(\boxed{\dfrac{E}{R}=\dfrac{1}{1+GH}}\) |

中文：**分母由回路决定，分子由“走到哪里”决定。** 到 \(E\) 没经过 \(G\)，所以 \(P=1\)；到 \(C\) 经过了 \(G\)，所以 \(P=G\)。

**Unit feedback / 单位反馈**：令 \(H=1\)，就得到 \(E/R=1/(1+G)\)，即 \(E=R/(1+G)\)。

**Sign variants / 符号变体**：

| Loop shown | Loop gain to substitute | \(\Delta\) |
| --- | --- | --- |
| negative feedback | \(L=-GH\) | \(1+GH\) |
| positive feedback | \(L=+GH\) | \(1-GH\) |
| self-loop of gain \(a\) | \(L=a\) | \(1-a\) |

---

## 3. Example 2 — two forward branches, two touching loops

<svg style="width:100%;max-width:760px;height:auto;display:block;margin:12px auto;" viewBox="0 0 760 370" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ms2-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#1f2937"/></marker></defs><rect width="760" height="370" fill="#ffffff"/><!--PREFIX:ms2--><path d="M 75 165 L 145 165" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms2-arrow)"/><text x="110" y="145" font-family="Arial, sans-serif" font-size="16" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 180 145 L 215 75 L 265 75" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms2-arrow)"/><text x="218" y="57" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="middle" font-weight="normal">G1</text><path d="M 315 75 L 475 75 L 510 145" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms2-arrow)"/><text x="400" y="57" font-family="Arial, sans-serif" font-size="16" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 180 185 L 215 255 L 265 255" fill="none" stroke="#15803d" stroke-width="2.4"  marker-end="url(#ms2-arrow)"/><text x="218" y="282" font-family="Arial, sans-serif" font-size="17" fill="#15803d" text-anchor="middle" font-weight="normal">G2</text><path d="M 315 255 L 475 255 L 510 185" fill="none" stroke="#15803d" stroke-width="2.4"  marker-end="url(#ms2-arrow)"/><text x="400" y="282" font-family="Arial, sans-serif" font-size="16" fill="#15803d" text-anchor="middle" font-weight="normal">1</text><path d="M 550 165 L 665 165" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms2-arrow)"/><text x="608" y="145" font-family="Arial, sans-serif" font-size="16" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 530 188 L 530 325 L 165 325 L 165 188" fill="none" stroke="#c2410c" stroke-width="2.4"  marker-end="url(#ms2-arrow)"/><text x="350" y="350" font-family="Arial, sans-serif" font-size="18" fill="#c2410c" text-anchor="middle" font-weight="normal">-H</text><circle cx="55" cy="165" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="55" y="171" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">R</text><circle cx="165" cy="165" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="165" y="171" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x</text><circle cx="290" cy="75" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="290" y="81" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">u</text><circle cx="290" cy="255" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="290" y="261" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">v</text><circle cx="530" cy="165" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="530" y="171" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">y</text><circle cx="690" cy="165" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="690" y="171" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">C</text></svg>

蓝、绿两条前向通路是

\[
P_1=G_1,\qquad P_2=G_2
\]

每条支路都能和底部 \(-H\) 各走成一条回路，所以**有两条回路，不是一条**：

\[
L_1=-G_1H,\qquad L_2=-G_2H
\]

它们共用节点 \(x,y\)，因此互相接触，**不能写 \(L_1L_2\)**：

\[
\Delta=1-(L_1+L_2)=1+(G_1+G_2)H
\]

每条回路都碰到每条前向通路，所以 \(\Delta_1=\Delta_2=1\)：

\[
\boxed{T=\frac{G_1+G_2}{1+(G_1+G_2)H}}
\]

中文：先并联 \(G_1+G_2\)，再套反馈公式，也能得到同样答案。梅森公式把“两条支路、两条回路”的对应关系直接展示出来。

---

## 4. Example 3 — two non-touching loops: the pair product appears

<svg style="width:100%;max-width:820px;height:auto;display:block;margin:12px auto;" viewBox="0 0 820 300" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ms3-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#1f2937"/></marker></defs><rect width="820" height="300" fill="#ffffff"/><!--PREFIX:ms3--><path d="M 65 145 L 115 145" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms3-arrow)"/><text x="90" y="125" font-family="Arial, sans-serif" font-size="15" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 165 145 L 245 145" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms3-arrow)"/><text x="205" y="123" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="middle" font-weight="normal">G1</text><path d="M 295 145 L 435 145" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms3-arrow)"/><text x="365" y="123" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="middle" font-weight="normal">G2</text><path d="M 485 145 L 565 145" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms3-arrow)"/><text x="525" y="123" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="middle" font-weight="normal">G3</text><path d="M 615 145 L 730 145" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms3-arrow)"/><text x="675" y="123" font-family="Arial, sans-serif" font-size="15" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 270 122 L 270 45 L 140 45 L 140 122" fill="none" stroke="#c2410c" stroke-width="2.4"  marker-end="url(#ms3-arrow)"/><text x="205" y="30" font-family="Arial, sans-serif" font-size="17" fill="#c2410c" text-anchor="middle" font-weight="normal">-H1</text><path d="M 590 168 L 590 255 L 460 255 L 460 168" fill="none" stroke="#7e22ce" stroke-width="2.4"  marker-end="url(#ms3-arrow)"/><text x="525" y="282" font-family="Arial, sans-serif" font-size="17" fill="#7e22ce" text-anchor="middle" font-weight="normal">-H2</text><circle cx="45" cy="145" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="45" y="151" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">R</text><circle cx="140" cy="145" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="140" y="151" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x1</text><circle cx="270" cy="145" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="270" y="151" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x2</text><circle cx="460" cy="145" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="460" y="151" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x3</text><circle cx="590" cy="145" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="590" y="151" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x4</text><circle cx="755" cy="145" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="755" y="151" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">C</text><text x="365" y="205" font-family="Arial, sans-serif" font-size="15" fill="#6b7280" text-anchor="middle" font-weight="normal">separating branch G2</text></svg>

前向通路和两条回路为

\[
P_1=G_1G_2G_3,\qquad L_1=-G_1H_1,\qquad L_2=-G_3H_2
\]

\(L_1\) 只经过 \(x_1,x_2\)，\(L_2\) 只经过 \(x_3,x_4\)。它们没有共同节点，所以是 **non-touching loops / 互不接触回路**：

\[
\begin{aligned}
\Delta
&=1-(L_1+L_2)+L_1L_2\\
&=1+G_1H_1+G_3H_2+G_1G_3H_1H_2
\end{aligned}
\]

前向通路经过所有节点，碰到所有回路，所以 \(\Delta_1=1\)：

\[
\boxed{T=\frac{G_1G_2G_3}{1+G_1H_1+G_3H_2+G_1G_3H_1H_2}}
\]

| Situation | What enters \(\Delta\) |
| --- | --- |
| 两回路共用节点 | 只写 \(1-(L_1+L_2)\) |
| 两回路不共用节点 | 还必须写 \(+L_1L_2\) |

中文：**“接触”看节点，不看图上线条有没有交叉。** 只要共用一个节点，就不能取乘积。

---

## 5. Example 4 — three mutually non-touching loops: pair and triple products

<svg style="width:100%;max-width:830px;height:auto;display:block;margin:12px auto;" viewBox="0 0 830 260" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ms4-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#1f2937"/></marker></defs><rect width="830" height="260" fill="#ffffff"/><!--PREFIX:ms4--><path d="M 65 150 L 145 150" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms4-arrow)"/><text x="105" y="130" font-family="Arial, sans-serif" font-size="15" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 195 150 L 305 150" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms4-arrow)"/><text x="250" y="128" font-family="Arial, sans-serif" font-size="18" fill="#1d4ed8" text-anchor="middle" font-weight="normal">a</text><path d="M 355 150 L 465 150" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms4-arrow)"/><text x="410" y="128" font-family="Arial, sans-serif" font-size="18" fill="#1d4ed8" text-anchor="middle" font-weight="normal">b</text><path d="M 515 150 L 625 150" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms4-arrow)"/><text x="570" y="128" font-family="Arial, sans-serif" font-size="18" fill="#1d4ed8" text-anchor="middle" font-weight="normal">c</text><path d="M 675 150 L 745 150" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms4-arrow)"/><text x="710" y="130" font-family="Arial, sans-serif" font-size="15" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 155 130 C 105 35 245 35 185 126" fill="none" stroke="#c2410c" stroke-width="2.4"  marker-end="url(#ms4-arrow)"/><text x="170" y="42" font-family="Arial, sans-serif" font-size="17" fill="#c2410c" text-anchor="middle" font-weight="normal">L1</text><path d="M 315 130 C 265 35 405 35 345 126" fill="none" stroke="#c2410c" stroke-width="2.4"  marker-end="url(#ms4-arrow)"/><text x="330" y="42" font-family="Arial, sans-serif" font-size="17" fill="#c2410c" text-anchor="middle" font-weight="normal">L2</text><path d="M 475 130 C 425 35 565 35 505 126" fill="none" stroke="#c2410c" stroke-width="2.4"  marker-end="url(#ms4-arrow)"/><text x="490" y="42" font-family="Arial, sans-serif" font-size="17" fill="#c2410c" text-anchor="middle" font-weight="normal">L3</text><circle cx="45" cy="150" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="45" y="156" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">R</text><circle cx="170" cy="150" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="170" y="156" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x1</text><circle cx="330" cy="150" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="330" y="156" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x2</text><circle cx="490" cy="150" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="490" y="156" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x3</text><circle cx="650" cy="150" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="650" y="156" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x4</text><circle cx="770" cy="150" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="770" y="156" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">C</text><text x="420" y="240" font-family="Arial, sans-serif" font-size="16" fill="#6b7280" text-anchor="middle" font-weight="normal">Three loops on three different nodes: mutually non-touching</text></svg>

三个自环分别绕在三个不同节点上，所以任意两个、三个都互不接触。前向通路 \(P_1=abc\)，并且碰到所有回路，因此 \(\Delta_1=1\)。

\[
\boxed{\Delta=1-(L_1+L_2+L_3)+(L_1L_2+L_1L_3+L_2L_3)-L_1L_2L_3}
\]

\[
\boxed{T=\frac{abc}{\Delta}}
\]

若三个自环增益分别为 \(L_1=-a_1,L_2=-a_2,L_3=-a_3\)，把负号代入后：

\[
\Delta=1+(a_1+a_2+a_3)+(a_1a_2+a_1a_3+a_2a_3)+a_1a_2a_3
\]

中文：口诀不是“正负号随便交替”，而是 **1 减单圈、加互不接触双圈、减互不接触三圈**。回路的负号先写在 \(L_i\) 里面，再代入。

---

## 6. Example 5 — when \(\Delta_k\neq1\)

<svg style="width:100%;max-width:760px;height:auto;display:block;margin:12px auto;" viewBox="0 0 760 375" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ms5-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#1f2937"/></marker></defs><rect width="760" height="375" fill="#ffffff"/><!--PREFIX:ms5--><path d="M 70 180 L 140 180" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms5-arrow)"/><text x="105" y="160" font-family="Arial, sans-serif" font-size="15" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 175 160 L 230 70 L 300 70" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms5-arrow)"/><text x="225" y="48" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="middle" font-weight="normal">G1</text><path d="M 350 70 L 610 70 L 650 160" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms5-arrow)"/><text x="485" y="48" font-family="Arial, sans-serif" font-size="15" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 175 200 L 240 250" fill="none" stroke="#15803d" stroke-width="2.4"  marker-end="url(#ms5-arrow)"/><text x="195" y="240" font-family="Arial, sans-serif" font-size="17" fill="#15803d" text-anchor="middle" font-weight="normal">G2</text><path d="M 310 250 L 490 250" fill="none" stroke="#15803d" stroke-width="2.4"  marker-end="url(#ms5-arrow)"/><text x="400" y="228" font-family="Arial, sans-serif" font-size="17" fill="#15803d" text-anchor="middle" font-weight="normal">G3</text><path d="M 540 230 L 650 195" fill="none" stroke="#15803d" stroke-width="2.4"  marker-end="url(#ms5-arrow)"/><text x="600" y="242" font-family="Arial, sans-serif" font-size="15" fill="#15803d" text-anchor="middle" font-weight="normal">1</text><path d="M 520 273 L 520 330 L 285 330 L 285 273" fill="none" stroke="#c2410c" stroke-width="2.4"  marker-end="url(#ms5-arrow)"/><text x="405" y="355" font-family="Arial, sans-serif" font-size="18" fill="#c2410c" text-anchor="middle" font-weight="normal">-H</text><circle cx="50" cy="180" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="50" y="186" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">R</text><circle cx="160" cy="180" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="160" y="186" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x</text><circle cx="325" cy="70" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="325" y="76" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">u</text><circle cx="675" cy="180" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="675" y="186" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">C</text><circle cx="285" cy="250" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="285" y="256" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">y</text><circle cx="520" cy="250" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="520" y="256" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">z</text><text x="400" y="112" font-family="Arial, sans-serif" font-size="16" fill="#1d4ed8" text-anchor="middle" font-weight="normal">P1 = G1 avoids the lower loop</text><text x="400" y="295" font-family="Arial, sans-serif" font-size="16" fill="#c2410c" text-anchor="middle" font-weight="normal">L1 = -G2G3H</text></svg>

一条反馈回路只在下方支路：

\[
L_1=-G_2G_3H,\qquad \Delta=1+G_2G_3H
\]

两条前向通路为

\[
P_1=G_1,\qquad P_2=G_2G_3
\]

- 上方 \(P_1\) 不经过 \(y,z\)，**避开回路 \(L_1\)**，所以 \(\Delta_1=1-L_1=1+G_2G_3H\)。
- 下方 \(P_2\) 经过回路，\(\Delta_2=1\)。

因此

\[
\boxed{T=\frac{G_1(1+G_2G_3H)+G_2G_3}{1+G_2G_3H}}
\]

也可以把第一项拆出来检查：

\[
T=G_1+\frac{G_2G_3}{1+G_2G_3H}
\]

这正是“上方直通支路 + 下方反馈系统”的并联结果。

**Numeric check / 数字检查**：若 \(G_1=2,G_2G_3=12,H=0.5\)，则 \(G_2G_3H=6\)：

\[
T=\frac{2(1+6)+12}{1+6}=\frac{26}{7}
\]

中文：**只有碰到某条回路的通路，才把这条回路从自己的 \(\Delta_k\) 中删掉。** 没碰到的回路必须保留。

---

## 7. Example 6 — full exam problem: two paths, four loops, one non-touching pair, and \(\Delta_2\neq1\)

<svg style="width:100%;max-width:940px;height:auto;display:block;margin:12px auto;" viewBox="0 0 940 430" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ms6-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#1f2937"/></marker></defs><rect width="940" height="430" fill="#ffffff"/><!--PREFIX:ms6--><path d="M 150 158 L 150 55 L 720 55 L 720 158" fill="none" stroke="#15803d" stroke-width="2.8"  marker-end="url(#ms6-arrow)"/><text x="435" y="35" font-family="Arial, sans-serif" font-size="18" fill="#15803d" text-anchor="middle" font-weight="normal">G4  (P2; also part of L4)</text><path d="M 65 180 L 120 180" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms6-arrow)"/><text x="92" y="160" font-family="Arial, sans-serif" font-size="15" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 180 180 L 300 180" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms6-arrow)"/><text x="240" y="158" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="middle" font-weight="normal">G1</text><path d="M 360 180 L 500 180" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms6-arrow)"/><text x="430" y="158" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="middle" font-weight="normal">G2</text><path d="M 560 180 L 690 180" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms6-arrow)"/><text x="625" y="158" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="middle" font-weight="normal">G3</text><path d="M 750 180 L 850 180" fill="none" stroke="#1d4ed8" stroke-width="2.4"  marker-end="url(#ms6-arrow)"/><text x="800" y="158" font-family="Arial, sans-serif" font-size="15" fill="#1d4ed8" text-anchor="middle" font-weight="normal">1</text><path d="M 330 203 L 330 290 L 150 290 L 150 203" fill="none" stroke="#c2410c" stroke-width="2.4"  marker-end="url(#ms6-arrow)"/><text x="240" y="315" font-family="Arial, sans-serif" font-size="17" fill="#c2410c" text-anchor="middle" font-weight="normal">-H1  (L1)</text><path d="M 530 203 L 530 385 L 330 385 L 330 203" fill="none" stroke="#7e22ce" stroke-width="2.4"  marker-end="url(#ms6-arrow)"/><text x="430" y="412" font-family="Arial, sans-serif" font-size="17" fill="#7e22ce" text-anchor="middle" font-weight="normal">-H2  (L2)</text><path d="M 720 203 L 720 290 L 530 290 L 530 203" fill="none" stroke="#c2410c" stroke-width="2.4"  marker-end="url(#ms6-arrow)"/><text x="625" y="315" font-family="Arial, sans-serif" font-size="17" fill="#c2410c" text-anchor="middle" font-weight="normal">-H3  (L3)</text><circle cx="45" cy="180" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="45" y="186" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">R</text><circle cx="150" cy="180" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="150" y="186" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x1</text><circle cx="330" cy="180" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="330" y="186" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x2</text><circle cx="530" cy="180" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="530" y="186" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x3</text><circle cx="720" cy="180" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="720" y="186" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">x4</text><circle cx="875" cy="180" r="19" fill="#ffffff" stroke="#1f2937" stroke-width="2.2"/><text x="875" y="186" font-family="Arial, sans-serif" font-size="16" fill="#1f2937" text-anchor="middle" font-weight="normal">C</text><text x="430" y="225" font-family="Arial, sans-serif" font-size="17" fill="#1d4ed8" text-anchor="middle" font-weight="normal">P1 = G1G2G3</text></svg>

### Step A — list forward paths

\[
P_1=G_1G_2G_3,\qquad P_2=G_4
\]

\(P_1\) 沿主链走；\(P_2\) 从 \(x_1\) 直接跨到 \(x_4\)。

### Step B — list every loop with its sign

| Loop | Route | Gain |
| --- | --- | --- |
| \(L_1\) | \(x_1\to x_2\to x_1\) | \(-G_1H_1\) |
| \(L_2\) | \(x_2\to x_3\to x_2\) | \(-G_2H_2\) |
| \(L_3\) | \(x_3\to x_4\to x_3\) | \(-G_3H_3\) |
| \(L_4\) | \(x_1\to x_4\to x_3\to x_2\to x_1\) | \(-G_4H_1H_2H_3\) |

### Step C — make the touching table

| Pair | Shared node? | Product in \(\Delta\)? |
| --- | --- | --- |
| \(L_1,L_2\) | yes: \(x_2\) | no |
| \(L_2,L_3\) | yes: \(x_3\) | no |
| \(L_1,L_3\) | **no** | **yes: \(+L_1L_3\)** |
| \(L_4\) with any other loop | yes | no |

顶部跨级支路 \(G_4\) 与三条反馈支路还会组成大回路 \(L_4\)，**不要只数三个小回路**。\(L_4\) 经过全部四个节点，所以与其他回路都接触。不存在三个都互不接触的回路，因此没有三三乘积：

\[
\begin{aligned}
\Delta
&=1-(L_1+L_2+L_3+L_4)+L_1L_3\\
&=\boxed{1+G_1H_1+G_2H_2+G_3H_3+G_4H_1H_2H_3+G_1G_3H_1H_3}
\end{aligned}
\]

### Step D — write a separate \(\Delta_k\) for each path

- \(P_1\) 经过 \(x_1,x_2,x_3,x_4\)，碰到全部回路：\(\Delta_1=1\)。
- \(P_2\) 只经过 \(x_1,x_4\)：在 \(x_1\) 碰到 \(L_1,L_4\)，在 \(x_4\) 碰到 \(L_3,L_4\)，但不碰 \(L_2\)。

所以

\[
\boxed{\Delta_2=1-L_2=1+G_2H_2}
\]

### Step E — substitute once

\[
\boxed{T=\frac{G_1G_2G_3+G_4(1+G_2H_2)}{1+G_1H_1+G_2H_2+G_3H_3+G_4H_1H_2H_3+G_1G_3H_1H_3}}
\]

**Numeric check**：取

\[
G_1=1,\quad G_2=2,\quad G_3=3,\quad G_4=4,\quad
H_1=0.5,\quad H_2=0.25,\quad H_3=\frac13
\]

则

\[
\Delta=1+0.5+0.5+1+\frac16+0.5=\frac{11}{3},
\]

\[
P_1=6,\qquad P_2\Delta_2=4(1+0.5)=6
\]

\[
\boxed{T=\frac{6+6}{11/3}=\frac{36}{11}}
\]

中文：这道综合题把四个核心动作全考了：**数两条路、数四个圈（含大回路）、只保留 \(L_1L_3\)、给第二条路留下 \(1-L_2\)**。

---

## 8. The complete type checklist

| Case | What changes in Mason's formula |
| --- | --- |
| No loop | \(\Delta=1\)，所有 \(\Delta_k=1\)，所以 \(T=\sum P_k\) |
| One loop | \(\Delta=1-L_1\) |
| Several loops, all touching | 只有单圈项：\(\Delta=1-\sum L_i\) |
| Two non-touching loops | 加 \(+L_iL_j\) |
| Three mutually non-touching loops | 再加三三乘积 \(-L_iL_jL_k\) |
| Several forward paths | 分子写 \(\sum P_k\Delta_k\)，不能只写最大的一条路 |
| A path avoids every loop | 该路径 \(\Delta_k=\Delta\) |
| A path touches every loop | 该路径 \(\Delta_k=1\) |
| A path avoids only some loops | 在 \(\Delta\) 中保留这些未接触回路及其合法的互不接触组合 |
| Self-loop / positive feedback | 不另背新公式，直接把带符号的回路增益代入 |

### Six traps that lose marks

1. **漏回路**：两条并联支路配同一个反馈，可能形成两条回路。
2. **把接触回路也相乘**：共用一个节点就不能放进互不接触乘积。
3. **把 \(\Delta_k\) 全写成 1**：只有碰到所有回路的前向通路才是 1。
4. **负号写两次**：先把负号写进 \(L_i\)，再按 \(1-\sum L_i\) 代入。
5. **把线条交叉当接触**：没有共同节点就不算接触。
6. **换输出就重算分母**：同一张图通常仍是同一个 \(\Delta\)，只重新找通往新输出的 \(P_k,\Delta_k\)。

---

## 9. Self-test

1. 两条回路共用一个节点，\(\Delta\) 中能否出现 \(L_1L_2\)？
2. 若 \(L_1,L_2\) 互不接触，而某条前向通路只碰 \(L_1\)、不碰 \(L_2\)，它的 \(\Delta_k\) 是什么？
3. 综合题中为什么 \(\Delta_2=1+G_2H_2\)，而不是 \(1\) 或 \(\Delta\)？
4. 若要求的是比较点后的 \(E/R\)，为什么分子可以是 \(1\)，而 \(C/R\) 的分子是 \(G\)？

**Answers**：1）不能。2）\(\Delta_k=1-L_2\)，因为含 \(L_1\) 的项都删除。3）\(P_2\) 碰到 \(L_1,L_3,L_4\)，只避开 \(L_2\)。4）到 \(E\) 不经过 \(G\)，到 \(C\) 多经过一个 \(G\)。

## 10. Exam answer sentence

> List every forward path and every loop gain, including its sign. The determinant is one minus the sum of individual loop gains, plus products of non-touching pairs, minus products of mutually non-touching triples, and so on. For each forward path, \(\Delta_k\) is obtained by removing every term containing a loop that touches that path. Finally, substitute into \(T=\sum P_k\Delta_k/\Delta\).

中文答题骨架：列前向通路 → 列带符号回路增益 → 判断接触关系写 \(\Delta\) → 按每条通路写 \(\Delta_k\) → 一次性代入。

## Related

- [[方框图化简：三条规则、四个移动、梅森公式]] —— 三种连接、挪点规则和梅森公式入门
- [[误差传递函数：从方框图读出 E=R(1+G)]] —— 为什么同一分母下 \(E/R\) 与 \(C/R\) 的分子不同
- [[TSGSHS：T(s)、G(s)、H(s)三个传递函数]] —— 前向、反馈与闭环传递函数的符号
- [[根轨迹：一个方程、两条条件、两个增益]] —— \(\Delta=0\) 与 \(1+GH=0\) 的联系
- [[自动控制原理整体框架]] —— 建模之后如何用三种方法分析同一系统
