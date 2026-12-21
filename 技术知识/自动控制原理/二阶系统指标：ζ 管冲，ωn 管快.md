# Second-Order System: The Four Numbers Every Question Asks
### 二阶系统指标：ζ 管冲，ωn 管快（卡片）

**One-liner / 一句话**：Every second-order question gives you a transfer function (or a pole pair) and wants **four numbers** — \(\zeta,\ \omega_n\) and the transient indices built from them (\(\sigma\%,\ t_r,\ t_p,\ t_s\)). Read \(\zeta\) and \(\omega_n\) first; everything else is a formula away.

中文：二阶题就是"先读出 \(\zeta\) 和 \(\omega_n\)，再把四个指标代公式"。给 \(\Phi(s)\) 或给极点都能读；反过来给指标也能倒推 \(\zeta,\omega_n\)。

---

## 1. Standard form — read \(\zeta,\ \omega_n\) off the denominator

\[
T(s)=\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2},\qquad
s=-\zeta\omega_n\pm j\,\omega_n\sqrt{1-\zeta^2}=-\sigma\pm j\omega_d
\]

| Symbol | Name | How to read |
| --- | --- | --- |
| \(\omega_n\) | undamped natural frequency 自然振荡频率 | \(\omega_n=\sqrt{\text{constant term}}\)（化标准型后） |
| \(\zeta\) | damping ratio 阻尼比 | \(\zeta=\dfrac{\text{coefficient of }s}{2\omega_n}\) |
| \(\sigma=\zeta\omega_n\) | decay rate = distance from \(j\omega\)-axis | \(-\operatorname{Re}(s)\)，管 \(t_s\) |
| \(\omega_d=\omega_n\sqrt{1-\zeta^2}\) | damped natural frequency | \(\operatorname{Im}(s)\)，管 \(t_p\) |

**From a pole pair** \(s=-\sigma\pm j\omega_d\)：

\[
\omega_n=\sqrt{\sigma^2+\omega_d^2}=|s|,\qquad
\zeta=\frac{\sigma}{\omega_n},\qquad
\zeta=\cos\beta\quad(\beta=\angle\ \text{from the negative real axis})
\]

**一定要先化标准型**：分母常数项 \(=\omega_n^2\)，\(s\) 项系数 \(=2\zeta\omega_n\)，分子首项要化成 \(\omega_n^2\)（多余常数除出去，不然 \(\zeta,\omega_n\) 读数全错）。

---

## 2. The four indices — all from \(\zeta,\omega_n\) (underdamped \(0<\zeta<1\))

\[
c(t)=1-\frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin\big(\omega_d t+\beta\big),\qquad \beta=\arccos\zeta
\]

| Index | Formula | Depends on | Chinese |
| --- | --- | --- | --- |
| **Percent overshoot** \(M_p\) | \(M_p=e^{-\pi\zeta/\sqrt{1-\zeta^2}}\times100\%\) | **only \(\zeta\)** | 超调量 |
| **Peak time** \(t_p\) | \(t_p=\dfrac{\pi}{\omega_d}=\dfrac{\pi}{\omega_n\sqrt{1-\zeta^2}}\) | \(\omega_d\) | 峰值时间 |
| **Rise time** \(t_r\) | \(t_r=\dfrac{\pi-\beta}{\omega_d},\ \beta=\arccos\zeta\) | \(\zeta,\omega_d\) | 上升时间 |
| **Settling time** \(t_s\) | \(t_s\approx\dfrac{3}{\zeta\omega_n}\ (5\%)\) or \(\dfrac{4}{\zeta\omega_n}\ (2\%)\) | \(\sigma=\zeta\omega_n\) | 调节时间 |

> 有的教材写 \(t_s\approx 3.5/(\zeta\omega_n)\) (5%)、\(4.4/(\zeta\omega_n)\) (2%)——按老师给的口径。
> 最佳阻尼比 \(\zeta=0.707\)（\(\beta=45^\circ\)）：\(M_p\approx4.3\%\)，\(t_s\) 与超调的常用折中。

**反向公式（给指标求 \(\zeta\)）**：

\[
\ln\frac{1}{M_p}=\frac{\pi\zeta}{\sqrt{1-\zeta^2}}
\quad\Longrightarrow\quad
\zeta=\frac{|\ln M_p|}{\sqrt{\pi^2+\ln^2 M_p}}
\]

其中 \(M_p\) 是小数（10% 代 0.1）。记住几个现值：\(M_p=4.3\%\Rightarrow\zeta=0.707\)；\(16.3\%\Rightarrow0.5\)；\(25.4\%\Rightarrow0.4\)；\(1.5\%\Rightarrow0.8\)。

---

## 3. Pole map ↔ indices (考试最爱画图题)

极点越靠左（\(\sigma\) 大）越稳越快；越靠虚轴（\(\beta\) 小、\(\zeta\) 小）越冲。四条"等值线"：

| Given index | Constant-value locus on s-plane | Reason |
| --- | --- | --- |
| \(M_p\) (or \(\zeta\)) | **ray** from the origin, constant angle \(\beta\) | \(M_p\) depends only on \(\zeta=\cos\beta\) |
| \(t_s\) | **vertical line** \(\sigma=\zeta\omega_n\) | \(t_s\approx3/\sigma\) or \(4/\sigma\) |
| \(t_p\) | **horizontal line** \(\omega_d\) | \(t_p=\pi/\omega_d\) |
| \(\omega_n\) | **circle** \(|s|=\omega_n\) | \(\omega_n=\sqrt{\sigma^2+\omega_d^2}\) |

中文：超调看角度（射线），快慢看离虚轴多远（竖线），峰到得早不早看高度（横线），自然频率看半径（圆）。

---

## 4. Worked example 1 — read the numbers from a TF

\[
T(s)=\frac{16}{s^2+4s+16}
\]

\[
\omega_n=\sqrt{16}=4,\qquad 2\zeta\omega_n=4\Rightarrow\zeta=0.5,\qquad
\sigma=2,\qquad \omega_d=4\times\frac{\sqrt3}{2}=3.46
\]

\[
\text{poles}: -2\pm j3.46,\qquad \beta=\arccos 0.5=60^\circ
\]

| Index | Value |
| --- | --- |
| \(M_p\) | \(e^{-\pi\times0.5/\sqrt{1-0.25}}=e^{-1.814}=16.3\%\) |
| \(t_p\) | \(\pi/3.46=0.91\ \text{s}\) |
| \(t_r\) | \((\pi-\pi/3)/3.46=0.60\ \text{s}\) |
| \(t_s\) (2%) | \(4/2=2\ \text{s}\)（5%：\(3/2=1.5\ \text{s}\)） |

---

## 5. Worked example 2 — reverse: specs → \(\zeta,\ \omega_n\)

**Requirement \(M_p\le10\%\), \(t_s\le1\ \text{s}\) (2% band).**

1. 超调：\(M_p=0.10\Rightarrow \zeta\ge\dfrac{|\ln 0.1|}{\sqrt{\pi^2+\ln^2 0.1}}=0.591\)
2. 调节时间：\(t_s\approx\dfrac{4}{\zeta\omega_n}\le1\Rightarrow \zeta\omega_n\ge4\Rightarrow \omega_n\ge\dfrac{4}{0.591}=6.77\ \text{rad/s}\)
3. 取 \(\zeta=0.6,\ \omega_n=6.8\)，则闭环保底

\[
T(s)=\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}=\frac{46.2}{s^2+8.16s+46.2}
\]

中文：先由超调卡 \(\zeta\) 下限，再由 \(t_s\) 卡 \(\zeta\omega_n\) 下限，联立得到 \(\omega_n\) 下限。

---

## 6. Parameters changing: which index moves?

| Change | \(M_p\) | \(t_p\) | \(t_s\) | Why |
| --- | --- | --- | --- | --- |
| \(\zeta\uparrow\) (fixed \(\omega_n\), \(0<\zeta<1\)) | ↓ | ↑ | ↓ | 离虚轴更远：不冲、峰来得晚、更快稳 |
| \(\omega_n\uparrow\) (fixed \(\zeta\)) | **same** | ↓ | ↓ | 同一条射线往外走：超调不变，全变快 |
| \(K\uparrow\) in \(G=\dfrac{K}{s(s+1)}\) | ↑ | ↓ | **same** | \(\sigma=0.5\) 不变 → \(t_s\) 不变；\(\zeta=1/(2\sqrt K)\) 变小 → 更冲更早 |

中文：**\(\omega_n\) 管快慢，\(\zeta\) 管冲不冲**；调 \(K\) 时先看它有没有移动实部 \(\sigma\)。

---

## 7. Beyond the standard form (why the formulas may not match)

- **Closed-loop zero**：brings the peak earlier and **increases overshoot**; the standard-form formulas no longer apply. A zero near the \(j\omega\)-axis is the worst.
- **Third pole far left**：if it is ≥5× farther left than the dominant pair, ignore it.
- **Dominant pole pair**：the pair closest to the \(j\omega\)-axis sets the indices.
- **Definitions differ**：\(t_r\) 有的书用 0→100%，有的用 10%→90%——按老师的；\(t_s\) 用 5% 还是 2% 也一样。

---

## 8. Answer sentences

> The closed-loop transfer function is \(T(s)=\dfrac{16}{s^2+4s+16}\). Comparing with the standard form gives \(\omega_n=4\ \text{rad/s}\) and \(\zeta=0.5\). Hence the poles are at \(s=-2\pm j3.46\), the percent overshoot is \(M_p=e^{-\pi\zeta/\sqrt{1-\zeta^2}}=16.3\%\), the peak time is \(t_p=\pi/\omega_d=0.91\ \text{s}\), and the settling time is \(t_s\approx4/(\zeta\omega_n)=2\ \text{s}\) for the 2% band.

> For \(M_p\le10\%\) we need \(\zeta\ge0.591\); for \(t_s\le1\ \text{s}\) we need \(\zeta\omega_n\ge4\), hence \(\omega_n\ge6.77\ \text{rad/s}\).

---

## 9. Pitfalls / 易错点

1. **不化标准型就读 \(\zeta,\ \omega_n\)**——分母 \(s\) 项不是 \(2\zeta\omega_n\)，常数项不是 \(\omega_n^2\)，先除分子常数。
2. **把超调算成 \(\zeta\omega_n\) 的函数**——\(M_p\) 只和 \(\zeta\) 有关，和 \(\omega_n\) 无关。
3. **\(t_s\) 用 \(\omega_n\) 而不是 \(\sigma=\zeta\omega_n\)**——记得乘 \(\zeta\)。
4. **\(t_r\) 公式里的 \(\beta\) 是弧度**，\(\beta=\arccos\zeta\) 不是 \(\arccos(1/\zeta)\)。
5. **\(K\uparrow\) 就一定更快**——像 \(G=K/[s(s+1)]\) 实部不动，\(t_s\) 根本不变（见第 6 节）。
6. **带零点/三阶还套标准公式**——先判主导极点，或按实际曲线读。

---

## 10. Self-check

For \(T(s)=\dfrac{9}{s^2+3s+9}\)：求 \(\zeta,\omega_n\)、极点、\(M_p\)、\(t_s\)(2%)。

Answer: \(\omega_n=3,\ 2\zeta\omega_n=3\Rightarrow\zeta=0.5,\ \omega_d=2.598\)，poles \(-1.5\pm j2.598\)；\(M_p=16.3\%\)；\(t_s\approx4/1.5=2.67\ \text{s}\)。

## Related

- [[时域快速性：快慢看极点实部]] —— \(t_r,t_p,t_s\) 的完整讲法与 \(K\) 变化的影响
- [[阻尼与稳定：振不振还是发不散]] —— \(\zeta\) 决定振不振，实部符号决定稳不稳
- [[根轨迹看稳准快冲：一张图四把尺子]] —— 根轨迹上怎么看出稳、准、快、冲
- [[时域、频域与根轨迹三种方法]] —— 三种视角的总览
- [[时域判稳：Routh 第一列]] —— 先判稳，再谈指标
- [[时域准确度：三种跟住能力与三个误差系数]] —— 第二个指标"准"：稳态误差
- [[根轨迹：一个方程、两条条件、两个增益]] —— 极点随 \(K\) 移动的轨迹画法
- [[首一、尾一、多项式：各配哪个增益]] —— 化标准型前先搞清增益形式
- [[自动控制原理整体框架]] —— 整门课的主线
- [[带宽：闭环波特图上的 −3 dB 分界线]] —— 带宽的频域定义及二阶系统 \(\omega_b,\zeta,\omega_n\) 的关系
