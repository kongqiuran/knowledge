# Common Transform Pairs: Fourier · Laplace · DTFT · z

### 四种变换的常见变换对（连续两张 + 离散两张，一张表查完）

**One-liner / 一句话**：There are only **two** pair tables — one for **continuous time** (Laplace, with Fourier as its \(s=j\omega\) slice) and one for **discrete time** (z, with DTFT as its \(z=e^{j\Omega}\) slice). Find the row in the right table, then just change the variable to move between the two columns.

中文：**变换对只有两张表**——连续一张（拉普拉斯 ↔ 傅里叶），离散一张（z ↔ DTFT）。同一行里换一下变量就是另一个变换。

---

## 0. The map of the four tables

| | Continuous time | Discrete time |
| --- | --- | --- |
| **Full-plane transform** (ROC must be quoted) | **Laplace** \(F(s)=\int_0^\infty f(t)e^{-st}dt\) | **z** \(X(z)=\sum_{n=-\infty}^{\infty}x[n]z^{-n}\) |
| **Boundary slice** (exists ⇔ boundary inside ROC) | **Fourier** \(F(j\omega)=F(s)\big|_{s=j\omega}\) | **DTFT** \(X(e^{j\Omega})=X(z)\big|_{z=e^{j\Omega}}\) |

\[
F(j\omega)=F(s)\Big|_{s=j\omega},\qquad
X(e^{j\Omega})=X(z)\Big|_{z=e^{j\Omega}},\qquad
z=e^{sT},\quad \Omega=\omega T
\]

**Golden rule / 铁律**：every row carries an **ROC**. Fourier / DTFT only exist when the \(j\omega\) axis (or unit circle) lies **inside** that ROC — i.e. the signal does not grow.

---

## 1. Continuous-time pairs — Laplace, with the Fourier column

\(\omega_0\) = oscillation frequency, \(a>0\) unless stated. The Fourier column is just \(s=j\omega\) (valid only when all poles are in the **left** half-plane; poles on the axis give the \(\delta\) terms shown).

| \(f(t)\quad(t\ge 0)\) | \(F(s)\) | ROC (Laplace) | \(F(j\omega)\) (Fourier, if it exists) |
| --- | --- | --- | --- |
| \(\delta(t)\) | \(1\) | all \(s\) | \(1\) |
| \(\delta(t-T)\) | \(e^{-sT}\) | all \(s\) | \(e^{-j\omega T}\) |
| \(u(t)\) | \(\dfrac{1}{s}\) | \(\operatorname{Re}s>0\) | \(\dfrac{1}{j\omega}+\pi\delta(\omega)\) |
| \(t\) | \(\dfrac{1}{s^{2}}\) | \(\operatorname{Re}s>0\) | — |
| \(t^{n}\) | \(\dfrac{n!}{s^{n+1}}\) | \(\operatorname{Re}s>0\) | — |
| \(e^{-at}\) | \(\dfrac{1}{s+a}\) | \(\operatorname{Re}s>-a\) | \(\dfrac{1}{a+j\omega}\ (a>0)\) |
| \(t\,e^{-at}\) | \(\dfrac{1}{(s+a)^{2}}\) | \(\operatorname{Re}s>-a\) | — |
| \(t^{n}e^{-at}\) | \(\dfrac{n!}{(s+a)^{n+1}}\) | \(\operatorname{Re}s>-a\) | — |
| \(\sin\omega_0 t\) | \(\dfrac{\omega_0}{s^{2}+\omega_0^{2}}\) | \(\operatorname{Re}s>0\) | \(\dfrac{\pi}{j}\big[\delta(\omega-\omega_0)-\delta(\omega+\omega_0)\big]\) |
| \(\cos\omega_0 t\) | \(\dfrac{s}{s^{2}+\omega_0^{2}}\) | \(\operatorname{Re}s>0\) | \(\pi\big[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)\big]\) |
| \(e^{-at}\sin\omega_0 t\) | \(\dfrac{\omega_0}{(s+a)^{2}+\omega_0^{2}}\) | \(\operatorname{Re}s>-a\) | \(\dfrac{\omega_0}{(a+j\omega)^2+\omega_0^2}\) |
| \(e^{-at}\cos\omega_0 t\) | \(\dfrac{s+a}{(s+a)^{2}+\omega_0^{2}}\) | \(\operatorname{Re}s>-a\) | \(\dfrac{a+j\omega}{(a+j\omega)^2+\omega_0^2}\) |
| \(1-e^{-at}\) | \(\dfrac{a}{s(s+a)}\) | \(\operatorname{Re}s>0\) | — |
| \(\operatorname{rect}(t/T)\) *(pulse, \(t\) all real)* | — | — | \(T\,\dfrac{\sin(\omega T/2)}{\omega T/2}\) |

**How to read**：pole at \(s=-a\) ⇔ time factor \(e^{-at}\); complex pair \(s=-a\pm j\omega_0\) ⇔ \(e^{-at}\sin\) or \(e^{-at}\cos\). 中文：**极点位置就是波形形状**——实极点给指数衰减，共轭复极点给衰减振荡。

---

## 2. Discrete-time pairs — z-transform, with the DTFT column

\(u[n]\) = unit step. The DTFT column is \(z=e^{j\Omega}\) and needs \(|z|=1\) inside the ROC (i.e. all poles **inside** the unit circle) unless a \(\delta\)-comb appears.

| \(x[n]\) | \(X(z)\) | ROC (z) | \(X(e^{j\Omega})\) (DTFT, if it exists) |
| --- | --- | --- | --- |
| \(\delta[n]\) | \(1\) | all \(z\) | \(1\) |
| \(\delta[n-k]\) | \(z^{-k}\) | all \(z\ne 0\) | \(e^{-j\Omega k}\) |
| \(u[n]\) | \(\dfrac{1}{1-z^{-1}}=\dfrac{z}{z-1}\) | \(\lvert z\rvert>1\) | \(\dfrac{1}{1-e^{-j\Omega}}+\pi\sum_k\delta(\Omega-2\pi k)\) |
| \(a^{n}u[n]\) | \(\dfrac{1}{1-az^{-1}}=\dfrac{z}{z-a}\) | \(\lvert z\rvert>\lvert a\rvert\) | \(\dfrac{1}{1-ae^{-j\Omega}}\ (\lvert a\rvert<1)\) |
| \(-a^{n}u[-n-1]\) | \(\dfrac{z}{z-a}\) | \(\lvert z\rvert<\lvert a\rvert\) | does not exist (unless \(\lvert a\rvert>1\)) |
| \(n\,a^{n}u[n]\) | \(\dfrac{az}{(z-a)^{2}}\) | \(\lvert z\rvert>\lvert a\rvert\) | — |
| \((n+1)a^{n}u[n]\) | \(\dfrac{z^{2}}{(z-a)^{2}}\) | \(\lvert z\rvert>\lvert a\rvert\) | — |
| \(\cos(\Omega_0 n)\,u[n]\) | \(\dfrac{1-z^{-1}\cos\Omega_0}{1-2z^{-1}\cos\Omega_0+z^{-2}}\) | \(\lvert z\rvert>1\) | \(\pi\sum_k\big[\delta(\Omega-\Omega_0-2\pi k)+\delta(\Omega+\Omega_0-2\pi k)\big]\) |
| \(\sin(\Omega_0 n)\,u[n]\) | \(\dfrac{z^{-1}\sin\Omega_0}{1-2z^{-1}\cos\Omega_0+z^{-2}}\) | \(\lvert z\rvert>1\) | \(\dfrac{\pi}{j}\sum_k\big[\delta(\Omega-\Omega_0-2\pi k)-\delta(\Omega+\Omega_0-2\pi k)\big]\) |
| \(a^{n}\cos(\Omega_0 n)\,u[n]\) | \(\dfrac{1-az^{-1}\cos\Omega_0}{1-2az^{-1}\cos\Omega_0+a^{2}z^{-2}}\) | \(\lvert z\rvert>\lvert a\rvert\) | \(\dfrac{1-a e^{-j\Omega}\cos\Omega_0}{1-2a e^{-j\Omega}\cos\Omega_0+a^{2}e^{-j2\Omega}}\ (\lvert a\rvert<1)\) |
| \(a^{n}\sin(\Omega_0 n)\,u[n]\) | \(\dfrac{az^{-1}\sin\Omega_0}{1-2az^{-1}\cos\Omega_0+a^{2}z^{-2}}\) | \(\lvert z\rvert>\lvert a\rvert\) | \(\dfrac{a e^{-j\Omega}\sin\Omega_0}{1-2a e^{-j\Omega}\cos\Omega_0+a^{2}e^{-j2\Omega}}\ (\lvert a\rvert<1)\) |

**Same two rows, opposite sides / 同一个式子，两种信号**：the rows \(\;a^nu[n]\;\) and \(\;-a^nu[-n-1]\;\) have the **identical** \(X(z)=\dfrac{z}{z-a}\) — only the ROC differs. 中文：**z 变换的式子和 ROC 要成对写**，只写式子不算答对。

**Read the pair backwards**：pole at \(z=a\) inside the unit circle ⇔ decaying \(a^{n}\); pole at \(z=1\) ⇔ step; pole on the unit circle ⇔ constant-amplitude sinusoid.

---

## 3. Properties side by side

| Property | Laplace (continuous) | z (discrete) |
| --- | --- | --- |
| Linearity | \(af+bg\;\leftrightarrow\;aF+bG\) | same |
| Derivative / Difference | \(\mathcal L\{\dot f\}=sF(s)-f(0^-)\) | \(\mathcal Z\{x[n]-x[n-1]\}=(1-z^{-1})X(z)\) *(zero initial)* |
| Second derivative | \(\mathcal L\{\ddot f\}=s^{2}F-sf(0^-)-\dot f(0^-)\) | \(\mathcal Z\{x[n]-2x[n-1]+x[n-2]\}=(1-z^{-1})^2X(z)\) |
| Time shift | \(\mathcal L\{f(t-T)u(t-T)\}=e^{-sT}F(s)\) | \(\mathcal Z\{x[n-k]\}=z^{-k}X(z)\) |
| Damping / scaling | \(\mathcal L\{e^{-at}f\}=F(s+a)\) | \(\mathcal Z\{a^{n}x[n]\}=X(z/a)\) |
| Multiply by \(t\) / \(n\) | \(\mathcal L\{t f\}=-\dfrac{dF}{ds}\) | \(\mathcal Z\{n x[n]\}=-z\dfrac{dX}{dz}\) |
| Convolution | \(\mathcal L\{f*g\}=F(s)G(s)\) | \(\mathcal Z\{x*y\}=X(z)Y(z)\) |
| Modulation | \(\mathcal L\{e^{j\omega_0 t}f\}=F(s-j\omega_0)\) | \(\mathcal Z\{e^{j\Omega_0 n}x[n]\}=X(e^{-j\Omega_0}z)\) |
| Initial value | \(f(0^+)=\lim\limits_{s\to\infty}sF(s)\) | \(x[0]=\lim\limits_{z\to\infty}X(z)\) |
| Final value | \(f(\infty)=\lim\limits_{s\to0}sF(s)\) | \(x[\infty]=\lim\limits_{z\to1}(z-1)X(z)\) |

**When the limits are legal / 什么时候能用**：

- Laplace final value: only if \(sF(s)\) has all poles in the open left half-plane (except possibly a simple pole at \(s=0\)).
- z final value: only if \((z-1)X(z)\) has all poles strictly inside the unit circle.
- 中文：**终值定理不是万能钥匙**——先确认极点位置，再代极限。

**Fourier / DTFT properties** are the same table with \(s=j\omega\) or \(z=e^{j\Omega}\), except that "shift" becomes phase factor and "product in time ⇔ convolution in frequency" (periodic for DTFT).

---

## 4. How to jump between the four tables

| From → To | Recipe | Condition |
| --- | --- | --- |
| Laplace → Fourier | put \(s=j\omega\) | ROC contains the \(j\omega\) axis (poles in LHP) |
| z → DTFT | put \(z=e^{j\Omega}\) | ROC contains \(\lvert z\rvert=1\) (poles inside unit circle) |
| continuous → discrete | replace \(s\) by \(\dfrac{1}{T}\ln z\) *(exact)*, or use the table in reverse | sampling, \(z=e^{sT}\) |
| unit step ↔ impulse | \(u(t)=\int\delta\,dt\Rightarrow \div s\); \(\;u[n]=\sum\delta[n-k]\Rightarrow \div(1-z^{-1})\) | — |

中文：**连续和离散不能直接代**——不能在 \(1/(s+a)\) 里把 \(s\) 换成 \(z\)。必须经过 \(z=e^{sT}\)，或者按第 2 节离散表逐行对照。

---

## 5. Recognition table — what the pole tells you

| Pole location | Continuous \(f(t)\) | Discrete \(x[n]\) |
| --- | --- | --- |
| real, left half / inside circle | \(e^{-at}\) | \(a^{n}\) |
| at origin / \(z=1\) | constant \(u(t)\) | step \(u[n]\) |
| imaginary axis \(\pm j\omega_0\) / on unit circle | \(\sin\omega_0 t,\ \cos\omega_0 t\) | \(\sin\Omega_0 n,\ \cos\Omega_0 n\) |
| complex \(-a\pm j\omega_0\) / \(re^{\pm j\Omega_0}\), \(r<1\) | \(e^{-at}\sin(\omega_0 t)\) | \(r^{n}\sin(\Omega_0 n)\) |
| repeated pole | \(t\,e^{-at}\) | \(n\,a^{n}\) |

---

## 6. Pitfalls

1. **Writing \(F(s)\) without its ROC** — the same \(z/(z-a)\) is two different signals on the two sides of the circle.
2. **Using the continuous pair in a discrete problem** — \(1/(s+a)\) and \(z/(z-a)\) are cousins, not the same object; bridging needs \(z=e^{sT}\).
3. **Applying the final value theorem to an unstable system** — check poles first, then take the limit.
4. **Forgetting \(\delta\) terms in Fourier of \(u(t)\), \(\sin\), \(\cos\)** — they are not ordinary functions; if the question asks for "exists", say the ROC does not include the axis.
5. **Missing the minus sign of \(-a^{n}u[-n-1]\)** — its transform is still \(z/(z-a)\), with ROC \(\lvert z\rvert<a\).
6. **\(\Omega\) vs \(\omega\)** — continuous \(\omega\) rad/s, discrete \(\Omega=\omega T\) rad/sample; the \(2\pi\) periodicity belongs to \(\Omega\) only.

---

## 7. Answer sentences

- "Taking the Laplace transform with zero initial conditions, \(\mathcal{L}\{e^{-at}\}=\dfrac{1}{s+a}\), ROC \(\operatorname{Re}s>-a\)."
- "Since all poles are inside the unit circle, the ROC contains \(\lvert z\rvert=1\) and the DTFT exists: \(X(e^{j\Omega})=\dfrac{1}{1-ae^{-j\Omega}}\)."
- "The Fourier transform follows from the Laplace transform on the imaginary axis, \(F(j\omega)=F(s)\big|_{s=j\omega}\), valid because the ROC includes that axis."
- "The z-transform pair \(a^{n}u[n]\leftrightarrow \dfrac{z}{z-a}\) requires \(\lvert z\rvert>\lvert a\rvert\)."
- "By the final value theorem, \(x[\infty]=\lim_{z\to1}(z-1)X(z)\), applicable since the remaining pole is strictly inside the unit circle."

---

## Related

- [[傅里叶、拉普拉斯、DTFT、z 变换的区分方式]] —— 四种变换的 2×2 格子与变量
- [[复数角度换算：arctan 主值、tan 周期与象限补角]] —— 极点、零点的辐角怎么算
- [[自动控制原理整体框架]] —— 这些变换在整门课里的位置
- [[信号处理整体流程]] —— 采样、混叠、重建里 z 变换的位置