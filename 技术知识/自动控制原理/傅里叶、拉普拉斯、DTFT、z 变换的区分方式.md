# Fourier · Laplace · DTFT · z: How to Tell Them Apart
### 傅里叶变换 · 拉普拉斯变换 · DTFT · z 变换 的区分方式（卡片）

**One-liner / 一句话**：Every transform is one cell of a **2 × 2 grid** — the horizontal axis is *continuous vs discrete time*, the vertical axis is *damping knob locked at 1 vs adjustable*. Fix the cell and the variable (\(j\omega\), \(s\), \(e^{j\Omega}\), \(z\)) follows automatically.

中文：别把四个变换混成一根轴。它们是**两根互相垂直的轴**交叉出的四个格子。

---

## 1. The grid / 四个格子

| | **Continuous time** \((t,\ \omega)\) | **Discrete time** \((n,\ \Omega)\) |
| --- | --- | --- |
| **Knob $=1$**<br>(no damping) | **Fourier** \(X(j\omega)\)<br>变量 \(j\omega\) | **DTFT** \(X(e^{j\Omega})\)<br>变量 \(e^{j\Omega}\) |
| **Knob adjustable**<br>(may damp) | **Laplace** \(X(s)\)<br>\(s=\sigma+j\omega\) | **z-transform** \(X(z)\)<br>\(z=re^{j\Omega}\) |

**Reading rule / 读表规则**：变量里带实部 \(\sigma\) 或半径 \(r\) 的在下排（全平面）；只有 \(j\omega\) 或 \(e^{j\Omega}\) 的在上排（边界）。

- 横向看 → 时间连不连续：连续用 \(\omega\)，离散用 \(\Omega\)。
- 纵向看 → 衰减旋钮锁不锁死：锁死是傅里叶 / DTFT，可调是拉普拉斯 / z。

## 2. Axis 1 — continuous vs discrete / 第一根轴：时间连不连续

**The only change is the frequency variable**: continuous signals use \(\omega\) in rad/s; discrete signals use the **normalised** digital frequency

\[
\Omega=\omega T=\frac{2\pi f}{f_s}\quad\text{(rad per sample)}
\]

| | Continuous | Discrete |
| --- | --- | --- |
| Frequency variable | \(\omega\), rad/s, unbounded | \(\Omega=\omega T\), rad/sample, \((-\pi,\pi]\) |
| Spectrum | unique, **not** periodic | repeats every \(2\pi\) (**many-to-one**) |
| Reason | \(t\) is continuous → every turn is observable | only \(\theta=n\Omega\) is observed → **turns between samples are lost** |
| Consequence | one frequency ↔ one spectrum | \(\Omega\) and \(\Omega+2\pi\) are the **same** signal → **aliasing** |
| Highest frequency | none | \(f_s/2\) (Nyquist), i.e. \(\Omega=\pi\) |

中文：连续时域和频谱**一一对应**；采样把"转了几圈"这个信息丢了，于是频率只能认出 \(2\pi\) 以内的零头，频谱就变成周期重复的。**\(2\pi\) 是"每格转满一圈"的那条线，超了就绕回来。**

## 3. Axis 2 — the damping knob / 第二根轴：衰减旋钮

Knob \(=1\) means \(|e^{j\omega t}|=|z|=1\): **pure rotation, no decay**. That is why Fourier / DTFT only converge for signals that do not grow.

| | Knob $=1$ (Fourier / DTFT) | Knob adjustable (Laplace / z) |
| --- | --- | --- |
| Multiplying factor | \(e^{-j\omega t}\), \(\;z^{-n}\) with \(\lvert z\rvert=1\) | \(e^{-st}=e^{-\sigma t}e^{-j\omega t}\), \(\;z^{-n}\) with \(z=re^{j\Omega}\) |
| Converges for | only non-growing signals | also growing signals, inside the ROC |
| Existence condition | boundary (axis / circle) lies **inside the ROC** | any non-empty ROC |
| Extra information | — | pole location ⇒ **stability** |

中文：旋钮就是"先乘一个衰减包络把信号压住"。压得住，才算得出来。**所以极点在边界内侧 ⇔ 频谱存在 ⇔ 系统稳定**，三件事是同一件事。

**Three kinds of signals / 三类信号，三种结局**：the knob exists precisely because some signals grow and some do not.

| Signal class | Example | Fourier (knob $=1$) | Laplace / z (knob set) |
| --- | --- | --- | --- |
| decaying 衰减 | \(e^{-2t}\), \((0.5)^n\) | exists | exists, ROC contains boundary |
| constant 等幅 | \(1(t)\), \(\sin\omega t\), \(u[n]\) | generalized ( impulses / poles on the axis ) | exists |
| growing 增长 | \(e^{2t}\), \(2^n\) | **does not exist** | exists inside its ROC (\(\sigma>2\), \(\lvert z\rvert>2\)) |

**The minimum knob setting is information, not a nuisance**: for a right-sided signal it is exactly the rightmost pole (\(\sigma>\sigma_p\), \(\lvert z\rvert>\lvert p\rvert\)). Push the knob past that boundary and the transform appears — which is why **pole location = stability margin**. 中文：旋钮要拧到多远才收敛，这个"多远"本身就是极点位置，也就是稳定裕度。

## 4. What each cell answers / 四格各自回答什么

| Cell | Variable | Convergence | Use it when |
| --- | --- | --- | --- |
| Fourier \(X(j\omega)\) | \(j\omega\) (imaginary axis) | Dirichlet / \(\int\lvert f\rvert dt<\infty\) | steady-state frequency content, spectra, Bode |
| Laplace \(X(s)\) | \(s=\sigma+j\omega\) (whole plane) | ROC in s-plane | transients, \(G(s)\), Routh, initial/final value |
| DTFT \(X(e^{j\Omega})\) | \(e^{j\Omega}\) (unit circle) | sequence absolutely summable | discrete spectra, ideal filters, periodicity |
| z \(X(z)\) | \(z=re^{j\Omega}\) (whole plane) | ROC \(\lvert z\rvert>r\) | difference equations, pulse TF \(G(z)\), Jury test |

## 5. One transform is a slice of another / 谁是谁的截面

\[
\begin{aligned}
F(j\omega)&=F(s)\Big|_{s=j\omega} &&\text{Fourier}=\text{Laplace on the }j\omega\text{ axis}\\[2pt]
X(e^{j\Omega})&=X(z)\Big|_{z=e^{j\Omega}} &&\text{DTFT}=\text{z on the unit circle}\\[2pt]
z&=e^{sT},\qquad s=\frac{1}{T}\ln z &&\text{sampling bridge}\\[2pt]
\Omega&=\omega T &&\text{normalised frequency}
\end{aligned}
\]

**Pattern**：上排永远是下排在"边界"上的取值——连续世界的边界是**虚轴**，离散世界的边界是**单位圆**。

## 6. How to pick the right cell / 考试怎么选格子

| 题目里出现 | 该用的变换 |
| --- | --- |
| 微分方程、\(G(s)\)、Bode、Routh、超调与调节时间 | Laplace |
| 稳态正弦输入、频率响应、滤波器指标 | Fourier |
| 差分方程、\(G(z)\)、脉冲传递函数 | z |
| 序列的频谱、周期性、理想低通 | DTFT |
| 采样周期 \(T\)、零阶保持器、混叠 | 先用 z（\(z=e^{sT}\)），再用 \(\Omega=\omega T\) 换算 |

## 7. Common pitfalls / 易错点

1. **不要用一根轴解释四个变换。** "拉普拉斯用 \(j\omega\)"是错的，那是傅里叶；拉普拉斯是 \(s=\sigma+j\omega\)。同理"z 变换用 \(e^{j\Omega}\)"也错，那是 DTFT。
2. **\(2\pi\) 周期是离散性带来的，不是相位带来的。** 连续信号也转圈，但你能连续观测、能数圈，所以 \(\omega\) 唯一；采样后圈数看不见，\(\Omega\) 才被折进 \((-\pi,\pi]\)。
3. **实信号还有第二层折叠**：\(\cos((2\pi-\Omega)n)=\cos(\Omega n)\)，正负频率不可分，所以只需 \(\lvert\Omega\rvert\le\pi\)。
4. **边界必须在 ROC 内**，否则 \(\;F(j\omega)=F(s)\big|_{s=j\omega}\) 不成立（例：\(2^n\) 的 DTFT 不存在，但 z 变换在 \(\lvert z\rvert>2\) 上存在）。
5. **连续判左半平面，离散判单位圆内**，两者由 \(z=e^{sT}\) 一一对应，不要混用。

## 8. Answer sentences

- "The Fourier transform is the Laplace transform evaluated on the imaginary axis, \(F(j\omega)=F(s)\big|_{s=j\omega}\), provided the ROC includes that axis."
- "The DTFT is the z-transform evaluated on the unit circle, \(X(e^{j\Omega})=X(z)\big|_{z=e^{j\Omega}}\)."
- "Because the sampling operation is many-to-one, the discrete spectrum is periodic in \(2\pi\) and frequencies above \(f_s/2\) fold back — this is aliasing."
- "Laplace and z transforms differ from Fourier only by an adjustable damping factor \(e^{-\sigma t}\) (or radius \(r^{-\lvert n\rvert}\)), which extends convergence to growing signals and makes pole-based stability tests possible."

## 9. Self-check

Fill in the four cells, then answer: for \(x[n]=0.5^n u[n]\), which cells can represent it?

Answer: \(X(z)=\dfrac{z}{z-0.5}\), pole at \(0.5\). ROC \(\lvert z\rvert>0.5\) **includes** the unit circle ⇒ **all four cells work**: z exists, DTFT exists, and its Fourier/Laplace counterpart exists too. If the pole were at \(2\), only the **z cell** would survive (ROC \(\lvert z\rvert>2\) excludes the circle) — DTFT would not exist.

## Related

- [[自动控制原理整体框架]] —— 这些变换在整门课里的位置
- [[TSGSHS：T(s)、G(s)、H(s)三个传递函数]] —— \(G(s)\) 为什么活在拉普拉斯域
- [[信号处理整体流程]] —— 采样、混叠、重建的物理过程
- [[四种变换的常见变换对：傅里叶、拉普拉斯、DTFT、z]] —— 四种变换各自的常见变换对表与性质对照
- [[终值定理与傅里叶：s趋于0还是虚轴]] —— 为什么稳定才配用傅里叶、为什么终值定理看 s→0 而不是 jω 轴
- [[给电路图写方程：全部题型与方法]] —— 同一张电路图在 DC / 相量 / s 域三套元件模型下的方程
- 待建：采样控制系统 / 脉冲传递函数 / 离散稳定性判据
