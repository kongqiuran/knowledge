# TSGSHS: T(s), G(s), H(s) — The Three Transfer Functions
### 闭环、前向、反馈传递函数（卡片）

**One-liner / 一句话**：In a single-loop negative-feedback system, \(G(s)\) is the forward path, \(H(s)\) is the feedback path, \(T(s)=\dfrac{G(s)}{1+G(s)H(s)}\) is the closed-loop transfer function the input actually sees, and \(G(s)H(s)\) is the open-loop transfer function whose "\(1+\)" gives the characteristic equation.

> TSGSHS = **T**(s) · **G**(s) · **H**(s) — 三个符号的读音首字母。

---

## 1. The block diagram

```
R(s) ──►⊗──► E(s) ──► G(s) ──► C(s)
        ▲ −
        │ B(s)
        └──── H(s) ◄──────────────┘
```

| Signal | Meaning | 中文 |
| --- | --- | --- |
| \(R(s)\) | reference input | 给定输入 |
| \(C(s)\) | output (controlled variable) | 输出（被控量） |
| \(E(s)=R(s)-H(s)C(s)\) | actuating signal (error signal) | 偏差信号 |
| \(B(s)=H(s)C(s)\) | feedback signal | 反馈信号 |

中文：反馈回来的是 \(B(s)=H(s)C(s)\)，比较点拿 \(B\) 跟 \(R\) 相比，剩下的 \(E(s)\) 送进前向通道。

## 2. The four names

| Symbol | English name | 中文名 | Ratio | What it covers |
| --- | --- | --- | --- | --- |
| \(G(s)\) | forward-path transfer function | 前向通道传递函数 | \(C(s)/E(s)\) | controller × plant, with the feedback loop **opened** |
| \(H(s)\) | feedback transfer function | 反馈传递函数 | \(B(s)/C(s)\) | sensor / measuring element; \(H=1\) ⇒ **unity feedback** 单位反馈 |
| \(G(s)H(s)\) | open-loop transfer function (loop gain) | 开环传递函数 | \(B(s)/E(s)\) | loop cut at the summing point — what Bode, Nyquist and root locus draw |
| \(T(s)\) | closed-loop transfer function | 闭环传递函数 | \(C(s)/R(s)\) | the whole loop closed = \(\dfrac{G}{1+GH}\) |

中文提醒：中文教材里的「**开环传递函数**」指的是 \(G(s)H(s)\)，**不是单独的 G(s)**。G(s) 叫前向通道传递函数（forward-path transfer function）。

## 3. Where \(T(s)\) comes from

\[
C(s)=G(s)E(s),\qquad E(s)=R(s)-H(s)C(s)
\]

Substitute \(E(s)\):

\[
C(s)=G(s)\bigl[R(s)-H(s)C(s)\bigr]
\]

\[
C(s)\bigl[1+G(s)H(s)\bigr]=G(s)R(s)
\]

\[
T(s)=\frac{C(s)}{R(s)}=\frac{G(s)}{1+G(s)H(s)}
\]

Similarly, the **error transfer function** 误差传递函数:

\[
\frac{E(s)}{R(s)}=\frac{1}{1+G(s)H(s)}
\]

Two special forms:

| Case | Closed-loop transfer function |
| --- | --- |
| Unity feedback \(H(s)=1\) | \(T(s)=\dfrac{G(s)}{1+G(s)}\) |
| General \(H(s)\ne1\) | \(T(s)=\dfrac{1}{H(s)}\cdot\dfrac{G(s)H(s)}{1+G(s)H(s)}\) |

中文：\(H\ne1\) 时闭环按 \(1/H\) 跟踪输入——所以反馈传感器（H）不准，输出就准不了。

## 4. What each piece decides

| Piece | Decides | 说明 |
| --- | --- | --- |
| \(1+G(s)H(s)=0\) (characteristic equation) | closed-loop poles → stability, ζ, ωn, transient shape | 只跟 \(GH\) 有关，跟输入 \(R\) 无关 |
| Numerator \(G(s)\) | zeros of \(T(s)\) → response shape (extra overshoot, dip) | 零点只改形状，不改稳定 |
| \(H(s)\) | closed-loop gain scale and steady-state accuracy | 直流：\(T(0)=\dfrac{G(0)}{1+G(0)H(0)}\) |

**Which method uses which function**

| Method | Function it works with |
| --- | --- |
| Time domain | \(T(s)\) directly (or the characteristic equation \(1+GH=0\)) |
| Root locus | \(G(s)H(s)\) — loci of the roots of \(1+GH=0\) |
| Frequency domain (Bode, Nyquist) | \(G(s)H(s)\), with \(P\) = open-loop RHP poles |

## 5. Common pitfalls

1. **Open-loop TF = \(G(s)H(s)\)**, not \(G(s)\) alone. If a question says "the open-loop transfer function is …", write the product of both paths.
2. The formula \(1+GH\) assumes **negative feedback** (负反馈). Positive feedback would give \(1-GH\).
3. Closed-loop poles are roots of \(1+GH=0\) — they are **not** the poles or zeros of \(G(s)\) alone.
4. With a disturbance \(D(s)\) entering between controller and plant (plant = \(G_2\)), the disturbance-to-output transfer function has numerator \(G_2\) but the **same denominator** \(1+G_1G_2H\). Stability does not depend on where the input enters.
5. \(H(s)\) may be dynamic (e.g. a sensor lag \(1/(\tau s+1)\)), not just a gain — keep it in \(GH\) when you form the characteristic equation.

## 6. Worked example

\(G(s)=\dfrac{K}{s(s+1)}\), unity feedback \(H(s)=1\):

\[
G(s)H(s)=\frac{K}{s(s+1)},\qquad T(s)=\frac{\frac{K}{s(s+1)}}{1+\frac{K}{s(s+1)}}=\frac{K}{s^2+s+K}
\]

Characteristic equation \(s^2+s+K=0\): \(\omega_n=\sqrt{K}\), \(2\zeta\omega_n=1\), so

\[
\zeta=\frac{1}{2\sqrt{K}}
\]

中文：\(GH\) 的分子就是 \(T(s)\) 的分子；闭环分母是「开环分母 + 开环分子」。

## 7. Self-check

\(G(s)=\dfrac{10}{s+1}\), \(H(s)=0.1\). Find \(G(s)H(s)\), \(T(s)\), and the closed-loop pole.

Answer: \(G(s)H(s)=\dfrac{1}{s+1}\); \(T(s)=\dfrac{10/(s+1)}{1+1/(s+1)}=\dfrac{10}{s+2}\); closed-loop pole at \(s=-2\).

## 8. Answer sentences

- "The forward-path transfer function is \(G(s)\) and the feedback transfer function is \(H(s)\); the open-loop transfer function is \(G(s)H(s)=\dots\)"
- "The closed-loop transfer function is \(T(s)=G(s)/[1+G(s)H(s)]=\dots\)"
- "The characteristic equation \(1+G(s)H(s)=0\) gives the closed-loop poles, which determine stability."

## Related

- [[自动控制原理整体框架]] —— 整门课的主线
- [[时域、频域与根轨迹三种方法]] —— 三个方法分别直接用 T(s) 还是 GH
- [[傅里叶、拉普拉斯、DTFT、z 变换的区分方式]] —— \(G(s)\) 所在的拉普拉斯域，以及它与傅里叶、z 变换的分工
- [[根轨迹：一个方程、两条条件、两个增益]] —— 由 \(1+GH=0\) 推出的两条根轨迹条件
- [[误差传递函数：从方框图读出 E=R(1+G)]] —— 带图的推导：E=R−C、C=GE 怎么变成 E=R/(1+G)
- [[状态空间表达式：u是外力，x是记忆]] —— 同一个 \(G(s)\) 可以有无数种状态空间实现（内部描述 vs 端口描述）\n- 待建：方框图化简与梅森公式 / 劳斯判据与稳态误差 / 根轨迹绘制规则 / 伯德图与稳定裕度 / 超前滞后校正
- [[方框图化简：三条规则、四个移动、梅森公式]] —— 画完的图怎么合并成一个方块 \(T(s)\)（含梅森公式）
- [[梅森公式：六类图与 Δ、Δk 全题型]] —— 由前向通路、回路增益和 \(\Delta_k\) 求闭环传递函数
- [[带宽：闭环波特图上的 −3 dB 分界线]] —— 带宽看闭环 \(T\)，严格定义为低频幅值下降 3 dB
