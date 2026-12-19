# Laplace, z and Fourier Transforms
### 拉普拉斯变换 · z 变换 · 傅里叶变换（卡片）

**One-liner / 一句话**：Same idea at three addresses — **Fourier** looks along the frequency axis \(j\omega\), **Laplace** adds a damping factor \(s=\sigma+j\omega\) so transients and growing signals can be handled, and the **z-transform** is the Laplace transform of a *sampled* signal under \(z=e^{sT}\), where the unit circle replaces the \(j\omega\) axis.

---

## 1. The three definitions

| Transform | Definition | Variable | 中文 |
| --- | --- | --- | --- |
| Fourier (continuous) | \(F(j\omega)=\displaystyle\int_{-\infty}^{\infty}f(t)e^{-j\omega t}\,dt\) | \(j\omega\) | 傅里叶变换：看频率 |
| Laplace | \(F(s)=\displaystyle\int_{0^{-}}^{\infty}f(t)e^{-st}\,dt\) | \(s=\sigma+j\omega\) | 拉普拉斯：看复频率 |
| z-transform | \(X(z)=\displaystyle\sum_{n=0}^{\infty}x[n]\,z^{-n}\) | \(z\)（\(=e^{sT}\)） | z 变换：看离散复频率 |

中文：拉普拉斯比傅里叶多了一个可调的衰减因子 \(e^{-\sigma t}\)，所以原本不收敛的信号（如 \(e^{at}\)）也能做变换——这是它能处理瞬态过程的原因。

## 2. How they are linked

\[
\text{Laplace }F(s)\ \xrightarrow{\ s=j\omega\ }\ \text{Fourier }F(j\omega)
\]

\[
\text{Laplace }F(s)\ \xrightarrow[\text{sample at }T]{\ \text{sample, }z=e^{sT}\ }\ X(z)
\]

\[
X(z)\ \xrightarrow{\ z=e^{j\omega T}\ }\ \text{DTFT}\ \xrightarrow{\ \text{sample in }\omega\ }\ \text{DFT}\ \xrightarrow{\ \text{fast algorithm}\ }\ \text{FFT}
\]

| Relation | Statement | 条件 |
| --- | --- | --- |
| Fourier = Laplace on the jω axis | \(F(j\omega)=F(s)\big\|_{s=j\omega}\) | ROC 包含虚轴 |
| z = Laplace of sampled | \(X(z)=F^*(s)=\sum f(nT)e^{-nTs}\)，令 \(z=e^{sT}\) | 采样间隔 \(T\) |
| DTFT = z on unit circle | \(X(e^{j\omega T})=X(z)\big\|_{z=e^{j\omega T}}\) | \(\|z\|=1\) 在 ROC 内 |
| DFT = sampled DTFT | \(X[k]=\sum_{n=0}^{N-1}x[n]e^{-j2\pi kn/N}\) | 有限长序列 |

中文：z 变换不是“另一种变换”，而是**拉普拉斯变换遇到采样信号后的写法**：把 \(e^{sT}\) 记成 z 而已。

## 3. s-plane ↔ z-plane mapping (\(z=e^{sT}\))

| s-plane | z-plane | 含义 |
| --- | --- | --- |
| left half-plane \(\sigma<0\) | inside unit circle \(\|z\|<1\) | 稳定极点 |
| imaginary axis \(\sigma=0\) | unit circle \(\|z\|=1\) | 稳定边界 |
| right half-plane \(\sigma>0\) | outside unit circle \(\|z\|>1\) | 不稳定极点 |
| \(\sigma=\text{const}\) line | circle of radius \(e^{\sigma T}\) | — |
| \(s\to0\) | \(z\to1\) | 直流 |
| \(s\to-\infty\) | \(z\to0\) | — |
| \(j\omega\) axis, \(\omega\to\infty\) | wraps around the unit circle every \(2\pi/T\) | **aliasing** 混叠的来源 |

**Stability boundary moves: LHP → unit circle.**

And the mapping is **many-to-one**: \(s\) and \(s+j2\pi k/T\) land on the same \(z\). That is exactly why the sampling theorem requires \(\omega_s=2\pi/T>2\omega_{\max}\).

中文：s 平面「左半平面稳定」到 z 平面就变成「单位圆内稳定」——这是离散系统所有稳定判据（Jury、双线性 w 变换）的由来。

## 4. Side-by-side comparison

| | Fourier | Laplace | z |
| --- | --- | --- | --- |
| Object | continuous signal, frequency content | continuous-time system, transient + steady state | discrete sequence / sampled-data system |
| Variable | \(j\omega\) (imaginary axis) | \(s=\sigma+j\omega\) (whole plane) | \(z=e^{sT}\) (whole plane) |
| Damping factor | none (\(\sigma=0\)) | yes, \(e^{-\sigma t}\) | built into the sampled sequence |
| Convergence | \(\int\|f\|dt<\infty\) (Dirichlet) | ROC | ROC \(\|z\|>r\) |
| Equation type | — | differential equations → transfer function | difference equations → pulse transfer function |
| Stability test | — | poles in LHP; Routh criterion | poles inside unit circle; Jury / bilinear w-transform |
| Final-value theorem | — | \(\lim_{s\to0}sF(s)\) | \(\lim_{z\to1}(z-1)X(z)\) |
| Main use | spectra, filters, frequency response | control: \(G(s)\), Bode, Routh | sampled control: \(G(z)\), discrete filters |

## 5. Pairs worth knowing

**Laplace**

| \(f(t)\) | \(F(s)\) |
| --- | --- |
| \(\delta(t)\) | \(1\) |
| \(1(t)\) unit step | \(\dfrac1s\) |
| \(t\) | \(\dfrac1{s^2}\) |
| \(e^{-at}\) | \(\dfrac1{s+a}\) |
| \(\sin\omega t\) | \(\dfrac{\omega}{s^2+\omega^2}\) |
| \(\cos\omega t\) | \(\dfrac{s}{s^2+\omega^2}\) |

**z (sampled, \(t=nT\))**

| \(x[n]\) | \(X(z)\) |
| --- | --- |
| \(\delta[n]\) | \(1\) |
| \(1[n]\) / \(u[n]\) | \(\dfrac{z}{z-1}\) |
| \(a^n\) | \(\dfrac{z}{z-a}\) |
| \(n\) | \(\dfrac{z}{(z-1)^2}\) |
| \(\sin(\omega_0 n)\) | \(\dfrac{z\sin\omega_0}{z^2-2z\cos\omega_0+1}\) |
| \(\cos(\omega_0 n)\) | \(\dfrac{z(z-\cos\omega_0)}{z^2-2z\cos\omega_0+1}\) |

中文：z 变换表就是拉氏变换表「采样后令 \(z=e^{sT}\)」的版本——比如 \(\frac1s\to\frac{z}{z-1}\)，\(\frac1{s+a}\to\frac{z}{z-e^{-aT}}\)。

## 6. Convergence matters (ROC)

- Fourier integral converges absolutely only if \(\int|f(t)|dt<\infty\) (or in the generalized sense).
- Laplace and z transforms are defined only on a **region of convergence**; two different sequences can share the same \(X(z)\) but differ in ROC.
- For a right-sided sequence, ROC is \(\|z\|>r\); the inverse z-transform is unique only when the ROC is specified.

## 7. Common pitfalls

1. **z is not "s with s replaced by z"** — the correct bridge is \(z=e^{sT}\) (and \(s=\frac1T\ln z\)). For a pulse transfer function, expand \(G(s)/s\) into partial fractions first, then look up each term (with a ZOH, multiply by \(1-z^{-1}\)).
2. **Fourier exists independently of Laplace**: \(F(j\omega)=F(s)\big|_{s=j\omega}\) only when the ROC includes the imaginary axis.
3. **Discrete frequency is periodic**: DTFT repeats every \(2\pi/T\) (or \(2\pi\) in normalized frequency) — unlike the aperiodic continuous Fourier transform.
4. **Final-value theorem** needs all poles of \((z-1)X(z)\) inside the unit circle; otherwise \(x[\infty]\) does not exist.
5. In continuous time the boundary is the **imaginary axis**; in discrete time it is the **unit circle** — never check discrete stability on the left half z-plane.

## 8. Answer sentences

- "The Fourier transform is the Laplace transform evaluated on the imaginary axis, \(F(j\omega)=F(s)\big|_{s=j\omega}\), provided the region of convergence includes the \(j\omega\) axis."
- "The z-transform is obtained from the Laplace transform of the sampled signal by substituting \(z=e^{sT}\); therefore the left half of the s-plane maps onto the interior of the unit circle."
- "A sampled-data system is stable if and only if all poles of its closed-loop pulse transfer function lie inside the unit circle."
- "Because the mapping \(z=e^{sT}\) is many-to-one, frequency components above \(\omega_s/2\) fold back into the baseband — this is aliasing."

## 9. Self-check

The sequence \(x[n]=0.5^n u[n]\). Where is its ROC? Is the corresponding discrete system stable?

Answer: \(X(z)=\dfrac{z}{z-0.5}\), ROC \(\|z\|>0.5\). The pole is at \(z=0.5\), inside the unit circle ⇒ **stable**.

## Related

- [[变换的两根轴与四个格子]] —— 把四种变换摊成 2×2 网格：连续/离散 × 衰减旋钮锁死/可调
- [[自动控制原理整体框架]] —— 整门课的主线
- [[TSGSHS：T(s)、G(s)、H(s)三个传递函数]] —— \(G(s)\)、\(T(s)\) 的来历（拉普拉斯域）
- [[信号处理整体流程]] —— 采样、混叠、重建在信号链里的位置
- 待建：采样控制系统 / 脉冲传递函数 / 离散稳定性判据