# Compensator Design: Lead, Lag, PID, Feedback, Feedforward and Compound
### 校正：lead、lag、PID、反馈、前馈与复合（卡片）

**One-liner / 一句话**：When the original loop is not good enough (PM too small, \(e_{ss}\) too big, or too slow), reshape it with a compensator: **series lead/lag/lag-lead in \(G_c(s)\)**, **PID on the error**, **minor-loop feedback around one block**, **feedforward for reference/disturbance**, or **compound = feedback + feedforward**.

中文：校正 = 改开环频率特性。串联（lead / lag / lag-lead / PID）、局部反馈、前馈、复合（反馈+前馈）是同一件事的几种不同接线方式。课件（Chapter 5.3）用 \(G_c(s)\) 表示校正环节，\(C(s)\) 仍然留给输出，不要混。

---

## 1. Where \(G_c(s)\) sits — series compensation

<svg style="width:100%;max-width:860px;height:auto;display:block;margin:12px auto;" viewBox="0 0 860 210" xmlns="http://www.w3.org/2000/svg"><defs><marker id="cp1-arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#222"/></marker></defs><line x1="20" y1="95" x2="72" y2="95" stroke="#222" stroke-width="1.8" marker-end="url(#cp1-arrow)"/><circle cx="90" cy="95" r="16" fill="#fff" stroke="#222" stroke-width="1.8"/><text x="76" y="88" font-size="16" font-family="sans-serif">+</text><text x="82" y="122" font-size="18" font-family="sans-serif">−</text><line x1="106" y1="95" x2="178" y2="95" stroke="#222" stroke-width="1.8" marker-end="url(#cp1-arrow)"/><rect x="180" y="68" width="150" height="54" fill="#eef4ff" stroke="#222" stroke-width="1.8"/><text x="255" y="101" font-size="20" text-anchor="middle" font-family="sans-serif">Gc(s)</text><text x="255" y="143" font-size="13" text-anchor="middle" font-family="sans-serif">compensator</text><line x1="330" y1="95" x2="408" y2="95" stroke="#222" stroke-width="1.8" marker-end="url(#cp1-arrow)"/><rect x="410" y="68" width="150" height="54" fill="#fff" stroke="#222" stroke-width="1.8"/><text x="485" y="101" font-size="20" text-anchor="middle" font-family="sans-serif">G(s)</text><text x="485" y="143" font-size="13" text-anchor="middle" font-family="sans-serif">plant</text><line x1="560" y1="95" x2="658" y2="95" stroke="#222" stroke-width="1.8" marker-end="url(#cp1-arrow)"/><circle cx="640" cy="95" r="4" fill="#222"/><text x="670" y="101" font-size="18" font-family="sans-serif">C(s)</text><text x="18" y="80" font-size="18" font-family="sans-serif">R(s)</text><line x1="640" y1="95" x2="640" y2="175" stroke="#222" stroke-width="1.8"/><line x1="640" y1="175" x2="470" y2="175" stroke="#222" stroke-width="1.8"/><rect x="320" y="150" width="150" height="50" fill="#fff" stroke="#222" stroke-width="1.8"/><text x="395" y="181" font-size="18" text-anchor="middle" font-family="sans-serif">H(s) = 1</text><line x1="320" y1="175" x2="90" y2="175" stroke="#222" stroke-width="1.8"/><line x1="90" y1="175" x2="90" y2="113" stroke="#222" stroke-width="1.8" marker-end="url(#cp1-arrow)"/></svg>

Compensated open loop and closed loop:

\[
G_{\text{open}}(s)=G_c(s)G(s)H(s),\qquad
T(s)=\frac{G_c(s)G(s)}{1+G_c(s)G(s)H(s)}
\]

中文：加了 \(G_c\) 后，判稳、算 \(K_v\)、画 Bode 全部用新的开环 \(G_c G H\)。

| Placement | Where | Name |
| --- | --- | --- |
| Series / cascade | in the forward path before \(G(s)\) | 串联校正（考试主力） |
| Minor-loop feedback | an inner loop around one element | 反馈校正 |
| Feedforward | parallel path for input or disturbance | 前馈校正 |
| Compound | feedback + feedforward | 复合校正 |

## 2. Three standard compensators (courseware notation)

### 2.1 Phase lead 超前

\[
G_c(s)=\frac{1+\alpha Ts}{1+Ts}\quad(\alpha>1)
\qquad\text{or passive RC:}\quad
G_c(s)=\frac{1}{\alpha}\cdot\frac{1+\alpha Ts}{1+Ts}
\]

- Zero at \(\omega_z=\dfrac{1}{\alpha T}\) (lower), pole at \(\omega_p=\dfrac{1}{T}\) (higher). Zero first ⇒ phase is **lifted**.
- **Important convention**：课件把 \(\alpha\) 写在分子上（\(\alpha>1\)）；若写成 \(\frac{1+\alpha' Ts}{1+Ts}\)、\(\alpha'<1\)，则 \(\alpha'=1/\alpha\)，两者互为倒数。

\[
\omega_m=\frac{1}{T\sqrt{\alpha}},\qquad
\sin\varphi_{m}=\frac{\alpha-1}{\alpha+1}\ \Longleftrightarrow\
\alpha=\frac{1+\sin\varphi_m}{1-\sin\varphi_m}
\]

\[
\angle G_c(j\omega_m)=+\varphi_m,\qquad
|G_c(j\omega_m)|_{\text{dB}}=10\lg\alpha
\]

- \(\omega_m\) is the geometric center of the two corner frequencies \(\frac{1}{\alpha T}\) and \(\frac{1}{T}\).
- The network is a high-pass filter: at high frequency gain rises by \(20\lg\alpha\). Practical limit **\(\alpha\le 14\)**（此时 \(\varphi_m\approx60^\circ\)），再大高频噪声压不住。
- Passive RC version attenuates the gain by \(1/\alpha\); an extra amplifier with gain \(\alpha\) is needed to restore the loop gain.

### 2.2 Phase lag 滞后

\[
G_c(s)=\frac{1+Ts}{1+\beta Ts}\quad(\beta>1)
\]

- Zero at \(\omega_z=\dfrac{1}{T}\) (higher), pole at \(\omega_p=\dfrac{1}{\beta T}\) (lower). Pole first ⇒ phase is **lagged**, high-frequency gain is cut by \(1/\beta\).
- Maximum lag angle at the geometric center:

\[
\omega_m=\frac{1}{T\sqrt{\beta}},\qquad
\sin\varphi_m=\frac{\beta-1}{\beta+1}
\text{（}\varphi_m\text{ 取正数表示滞后量）}
\]

- Design placement rule: put the zero far below the new crossover so its own phase lag at \(\omega_{c}\) stays small:
  \[
  \frac{1}{T}=\left(\frac{1}{10}\sim\frac{1}{4}\right)\omega_c
  \quad\Rightarrow\quad \text{phase lag at }\omega_c<15^\circ
  \]

### 2.3 Phase lag-lead 滞后-超前

\[
G_c(s)=G_{c1}(s)G_{c2}(s)
=\frac{T_1s+1}{\beta T_1s+1}\cdot\frac{T_2s+1}{(T_2/\beta)s+1},
\qquad T_1>T_2,\ \beta>1
\]

（Active op-amp version: \(G_c(s)=-K\dfrac{T_1s+1}{\beta T_1s+1}\cdot\dfrac{T_2s+1}{(T_2/\beta)s+1}\)。\(\beta\) 由滞后网络决定，超前网络用 \(\alpha\) 参数。）

中文：滞后-超前 = 滞后网络 × 超前网络，低频抬增益保精度、中频补相位保余量，合成后就是 PID 型校正。

## 3. Lead vs lag vs lag-lead at a glance

| | Lead 超前 | Lag 滞后 | Lag-lead 滞后-超前 |
| --- | --- | --- | --- |
| \(G_c(s)\) | \(\frac{1+\alpha Ts}{1+Ts}\), \(\alpha>1\) | \(\frac{1+Ts}{1+\beta Ts}\), \(\beta>1\) | 两者相乘 |
| Bode effect | \(+10\lg\alpha\) dB and \(+\varphi_m\) around \(\omega_m\) | mid/high gain down by \(20\lg\beta\) dB | both |
| Main use | raise PM, raise \(\omega_c\) → faster | cut \(\omega_c\) → raise PM; or raise low-freq gain → smaller \(e_{ss}\) | meet accuracy **and** margin/bandwidth together |
| Cost | high-frequency noise amplified | bandwidth reduced, slower | more parameters |
| Courseware example | 5-15 | 5-16 | 5-17 |

中文：一句话——**超前用噪声换余量和速度，滞后用速度换精度和余量**。

---

## 3.5 Diagnosis first, then pick 先看症状再选药（三个新例子）

The three-band rule: **low frequency owns accuracy, mid frequency owns speed and margin, high frequency owns noise.** Read which band is wrong, then the compensator chooses itself.

- **accuracy short, margin OK** ⇒ lift the low-frequency line (raise \(K\), or lag-type integral action) — but \(\omega_c\) moves right and PM drops.
- **margin short, accuracy OK** ⇒ add mid-band phase (lead).
- **margin short *and* gain cannot be lowered** (a big \(K_v\) is required) ⇒ lag: buy margin with bandwidth.
- **lag would need a huge \(\beta\)** ⇒ lag-lead (two stages).
- **an inner variable is measurable** (speed, current, acceleration) ⇒ feedback around that block: change the plant instead of the controller.
- **a disturbance or the reference is measurable** ⇒ feedforward; add feedback on top = compound.

中文：这一节只回答"该选谁"。三个例子都用本卡前面没出现过的对象，避免和第 4–10 节的课件例题重复。

### A. Same plant, but lag instead of lead — margin bought with speed

\[
G_0(s)=\frac{10}{s(s+1)},\quad K_v=10,\quad \omega_c=3.08,\quad PM=18^\circ
\]

(第 4 节的课件例取 \(K=12\)，这里取 \(K=10\)。lead 版见 [[超前校正例题：五步设计与校验]]，lag 完整五步版见 [[滞后校正例题：五步设计与校验]]，本节只做速算对照。)

1. **Pick the new crossover from the phase curve.** With a \(6^\circ\) reserve: the phase must be \(-129^\circ\) at the new crossover.
\[
-90^\circ-\arctan\omega=-129^\circ\ \Rightarrow\ \omega_{c2}=0.81
\]
2. **Buy the gain reduction.** At that frequency \(|G_0|=9.6\), so the lag network must cut \(9.6\) times:
\[
\beta=9.6\quad(-19.6\ \text{dB})\ \Rightarrow\ \text{take }\beta=10
\]
3. **Corners.** Zero a decade below: \(\frac{1}{T}=\frac{\omega_{c2}}{10}=0.081\Rightarrow T=12.3\); pole at \(\frac{1}{\beta T}=0.0081\).
\[
G_c(s)=\frac{1+12.3s}{1+123s}
\]
4. **Check.** \(PM=180^\circ-128.3^\circ-5.3^\circ=46.4^\circ\) ✓; \(G_c(0)=1\) so \(K_v=10\) untouched ✓.

**What it cost**: \(\omega_c\) falls \(3.08\to0.79\) (×3.9 slower), settling time roughly doubles (\(7.3\to16\) s, dragged by the slow crawl pole at \(-0.087\)). 中文：lag 保住了精度和余量，花掉的是速度——这就是它和 lead 的根本差别（lead 花噪声、lag 花速度）。

### B. When a single lag stage is not enough — the \(\beta\) order-of-magnitude test

\[
G_0(s)=\frac{100}{s(s+1)},\quad K_v=100\ \Rightarrow\ K=100,\quad \omega_c\approx10,\quad PM\approx6^\circ
\]

- To reach the same \(-130^\circ\) point the crossover must fall to \(0.839\), where \(|G_0|=91.3\).
- So a single lag stage would need \(\beta=91\) — an order of magnitude past the practical limit (\(\beta\le10\sim20\), otherwise \(T\) is huge and the phase lag of the network itself eats the margin).

\[
\boxed{\ \beta\approx\lvert G_0(j\omega_{c2})\rvert\ ;\quad \beta>20\ \Rightarrow\ \text{split into two stages}\ }
\]

**Prescription**: the lag stage cuts 20–30 dB to drag \(\omega_c\) back into the mid band, the lead stage then pays the phase debt — exactly the two-stage method of §6 (Example 5-17). 中文：判据就是一句话——**\(\beta\) 是"要把幅值压低多少倍"，它等于新穿越点上原系统的幅值；超过 20 就拆两段**。

### C. PID in practice — spend the D zero on an ugly pole

\[
G_0(s)=\frac{K}{s(s+1)(s+2)},\quad K_v=\frac{K}{2}=5\ \Rightarrow\ K=10
\]

- Then \(\omega_c=1.8\) and \(\angle G_0=-193^\circ\), i.e. \(PM=-13^\circ\): **unstable as it stands**.
- Raising \(K_P\) only pushes \(\omega_c\) further right, where the phase is even worse — pure P cannot fix it.
- Use the derivative zero to **cancel the slow pole at \(-1\)**: take \(T_d=1\), \(G_c=1+s\), so
\[
G_0G_c=\frac{10(1+s)}{s(s+1)(s+2)}=\frac{10}{s(s+2)}
\]
- Then \(\omega_c=2.85\), \(\angle G=-145^\circ\), \(PM=35^\circ\) ✓, and \(M_p\) drops from a diverging response to a normal one.

中文：D 的零点别乱放，最省事的用法就是**拿它抵掉一个讨厌的极点**（这里是 \(-1\)）；抵完开环降一阶，\(\omega_c\) 右移但相位足够。若还要阶跃误差为零，再串 I——但 Routh 会多一条约束（见 §7.3）。

**Diagnosis table 症状对照**

| Symptom | Band to move | First choice |
| --- | --- | --- |
| \(e_{ss}\) big, \(PM\) fine | low | raise \(K\); if that breaks PM → lag |
| \(PM\) small, \(K_v\) fine, speed fine | mid | lead |
| \(PM\) small, \(K_v\) huge | mid + low | lag (β≤20) or lag-lead |
| overshoot big but speed OK | mid (damping) | PD / tacho feedback |
| disturbance visible at the output | — | disturbance feedforward |
| tracking error must be exactly 0 | — | input feedforward (compound) |

中文：表格只是把上面六条症状压缩成一张速查表；做题时先填"症状"那一列，答案就出来了。

---

## 4. Series lead design — the 7 steps (Example 5-15)

**Steps（课件原文顺序）**

1. From the steady-state error requirement, determine the open-loop gain \(K\).
2. Draw the uncompensated Bode plot, find \(\omega_{c1}\) and the original phase margin \(\gamma_0\).
3. Required extra phase:
   \[
   \varphi_m=\varphi_0=\gamma-\gamma_0+\varepsilon
   \]
   \(\varepsilon\): additional margin (because the crossover moves right); courseware takes it generously, \(5^\circ\sim16^\circ\).
4. \(\alpha=\dfrac{1+\sin\varphi_m}{1-\sin\varphi_m}\). Check \(\alpha\le14\).
5. On the uncompensated Bode plot find the frequency where the magnitude equals \(-10\lg\alpha\) dB; set it as the new crossover \(\omega_{c2}=\omega_m\).
6. Two corner frequencies of the lead network:
   \[
   \omega_1=\frac{1}{\alpha T}=\frac{\omega_m}{\sqrt{\alpha}},\qquad
   \omega_2=\frac{1}{T}=\omega_m\sqrt{\alpha}
   \]
7. Multiply the total gain by \(\alpha\) (to cancel the passive attenuation), draw the compensated Bode plot, verify PM. If PM is short, increase \(\varepsilon\) and repeat from step 3.

**Example 5-15** — \(G_o(s)=\dfrac{K}{s(s+1)}\), require \(K=12\) and \(\gamma=40^\circ\).

| Step | Work |
| --- | --- |
| \(K\) | \(K=12\) |
| Uncompensated | \(\frac{12}{\omega\sqrt{\omega^2+1}}=1\Rightarrow \omega_{c1}=\sqrt{12}=3.46\) rad/s |
| \(\gamma_0\) | \(180^\circ-90^\circ-\arctan3.46=16.12^\circ<40^\circ\) |
| \(\varphi_m\) | \(40^\circ-16.12^\circ+16.12^\circ=40^\circ\) |
| \(\alpha\) | \(\frac{1+\sin40^\circ}{1-\sin40^\circ}=4.60\), \(10\lg4.60=6.63\) dB |
| \(\omega_{c2}=\omega_m\) | solve \(\frac{12}{\omega\sqrt{\omega^2+1}}=10^{-6.63/20}\Rightarrow \omega_m=5.07\) rad/s |
| Corners | \(\omega_1=\frac{5.07}{\sqrt{4.60}}=2.36\), \(\omega_2=5.07\sqrt{4.60}=10.87\) |
| Result | \(G_c(s)G_o(s)=\dfrac{12\,(s/2.36+1)}{s(s+1)(s/10.87+1)}\) |
| Check | \(\gamma_2=180^\circ-90^\circ+\arctan\frac{5.07}{2.36}-\arctan5.07-\arctan\frac{5.07}{10.87}=51.2^\circ>40^\circ\) ✓ |

**Why not \(56.12^\circ\)?** \(16.12^\circ+40^\circ=56.12^\circ\) would be the PM if the crossover stayed at \(3.46\) rad/s. But after compensation the crossover moves right to \(5.07\) rad/s, where the original plant lags more: its PM there is only \(51.2^\circ-40^\circ=11.2^\circ\). So the real PM is \(11.2^\circ+40^\circ=51.2^\circ\), still \(>40^\circ\).

中文：补相角只保证“在 \(\omega_m\) 处加满 \(\varphi_m\)”，但穿越频率从 3.46 右移到 5.07 后原系统自己又多滞后了几度，所以最终 PM 是 51.2° 而不是 56°。

---

## 5. Series lag design — the 7 steps (Example 5-16)

**Steps**

1. From \(e_{ss}\) requirement, determine \(K\).
2. Draw the uncompensated Bode plot, find \(\gamma_0\).
3. Find on the uncompensated phase curve the frequency \(\omega_{c2}\) where the phase margin equals
   \[
   \gamma_2=\gamma+\varepsilon,\qquad \varepsilon=15^\circ\sim20^\circ
   \]
   (\(\varepsilon\) reserves for the phase lag of the lag network itself). This \(\omega_{c2}\) is the crossover after compensation.
4. Let the uncompensated magnitude at \(\omega_{c2}\) equal \(20\lg\beta\); this determines \(\beta\).
5. Corner frequencies of the lag network:
   \[
   \omega_2=\frac{1}{T}=\left(\frac{1}{10}\sim\frac{1}{4}\right)\omega_{c2},
   \qquad \omega_1=\frac{1}{\beta T}
   \]
6. Draw the compensated Bode plot, verify PM.
7. Check other specs (\(\omega_c\), \(K_v\)). \(T\) should not be too large — otherwise the capacitor is too big and hard to build.

**Example 5-16** — \(G_o(s)=\dfrac{K}{s(s+1)(0.25s+1)}\), require \(K\ge5,\ \gamma\ge40^\circ,\ \omega_c\ge0.5\).

| Step | Work |
| --- | --- |
| \(K\) | \(K=5\) |
| Uncompensated | \(\omega_{c1}=\sqrt5=2.24\), \(\gamma_0=180^\circ-90^\circ-\arctan2.24-\arctan0.56=-5.19^\circ\) (unstable!) |
| Target \(\omega_{c2}\) | \(\gamma_2=40^\circ+15^\circ=55^\circ\): \(\arctan\omega+\arctan0.25\omega=35^\circ\Rightarrow \omega_{c2}=0.52\) rad/s (\(\ge0.5\) ✓) |
| \(\beta\) | at \(\omega=0.52\): \(\frac{5}{0.52}=9.62\Rightarrow\beta=9.62\), choose \(\beta=10\) |
| Corners | \(\frac{1}{T}=\frac{\omega_{c2}}{4}=0.13\Rightarrow T=7.7\); \(\frac{1}{\beta T}=0.013\Rightarrow \beta T=77\) |
| \(G_c(s)\) | \(\dfrac{7.7s+1}{77s+1}\) |
| Result | \(G_c(s)G_o(s)=\dfrac{5(7.7s+1)}{s(77s+1)(s+1)(0.25s+1)}\) |
| Check | \(\gamma=42.53^\circ>40^\circ\) ✓; lag phase at \(\omega_{c2}\): \(\arctan(4.0)-\arctan(40.0)=-12.6^\circ\), so \(\varepsilon=15^\circ\) is safe |

中文：滞后网络靠 \(-20\lg\beta\) dB 的高频衰减把穿越频率从 2.24 拉到 0.52，原来不稳的系统变得有 42° 余量；代价是 \(\omega_c\) 从 2.24 降到 0.52，慢了约 4 倍。

---

## 6. Series lag-lead design (Example 5-17)

**When to use**: the problem demands high \(K_v\) (low-frequency gain cannot be reduced), a given crossover \(\omega_c\), and a decent PM — lead supplies phase, lag pulls the mid-band gain down to keep \(\omega_c\) where the problem wants it.

**Steps**

1. Set \(K\) from steady-state accuracy; draw uncompensated Bode.
2. At the required \(\omega_{c2}\), compute the uncompensated phase; add the lead angle needed:
   \[
   \varphi_m=(\gamma-\gamma_0)+(\text{phase that the lag network will add})
   \]
   the second bracket is often taken as \(15^\circ\sim20^\circ\).
3. Design the lead network: get \(\alpha\), corners \(\frac{1}{T}=\omega_{c2}\sqrt\alpha\), \(\frac{1}{\alpha T}=\frac{\omega_{c2}}{\sqrt\alpha}\) (may shift to cancel a plant pole, see below). Record its gain \(L_{c1}=10\lg\alpha\) at \(\omega_{c2}\).
4. At \(\omega_{c2}\), the uncompensated loop has gain \(L_o\) dB (negative if below 0 dB). The lag network must cut the total by
   \[
   20\lg\beta=L_o+L_{c1}
   \]
   giving \(\beta\).
5. Lag corners: \(\omega_2=\omega_{c2}/5\) (or \(/4\)), \(\omega_1=\omega_2/\beta\).
6. Multiply \(G_{c1}G_{c2}\), draw Bode, verify PM and \(K_v\).

**Example 5-17** — \(G_o(s)=\dfrac{K}{s(0.1s+1)(0.01s+1)}\), require \(K_v\ge100,\ \gamma>40^\circ,\ \omega_c=20\).

| Step | Work |
| --- | --- |
| \(K\) | \(K=K_v=100\) |
| Uncompensated | \(\omega_{c1}=31.62\) rad/s |
| \(\gamma_0\) at \(\omega_{c2}=20\) | \(180^\circ-90^\circ-\arctan2-\arctan0.2=15^\circ<40^\circ\), short by \(25^\circ\) ⇒ need lead |
| Mid-band gain | \(L_o=40\lg\frac{\omega_{c1}}{\omega_{c2}}=40\lg\frac{31.62}{20}\approx8\) dB to be cut, but low-frequency gain fixed ⇒ need lag too |
| Lead angle | \(\varphi_m=25^\circ+15^\circ=40^\circ\Rightarrow \alpha=\frac{1+\sin40^\circ}{1-\sin40^\circ}=4.60\) |
| Lead corners | nominal \(43,\ 9.3\) rad/s; to cancel the plant pole at 10, set \(\frac{1}{\alpha T}=10\Rightarrow\frac{1}{T}=46\) |
| \(G_{c1}(s)\) | \(\dfrac{0.1s+1}{0.022s+1}\) |
| \(\beta\) | \(20\lg\beta=L_o+L_{c1}=8+6.63\approx14\) dB \(\Rightarrow\beta=5\) |
| Lag corners | \(\omega_2=\frac{\omega_{c2}}{5}=4\Rightarrow T=0.25\); \(\omega_1=\frac{\omega_2}{\beta}=0.8\Rightarrow\beta T=1.25\) |
| \(G_{c2}(s)\) | \(\dfrac{0.25s+1}{1.25s+1}\) |
| \(G_c(s)\) | \(\dfrac{(0.25s+1)(0.1s+1)}{(1.25s+1)(0.022s+1)}\) |
| Result | \(G_oG_{c1}G_{c2}\) = the four-factor form below |
| Check | \(\gamma=180^\circ-90^\circ+\arctan5-\arctan25-\arctan0.44-\arctan0.2=46^\circ>40^\circ\) ✓ |

**Pole-zero cancellation warning**: cancelling a plant pole with a compensator zero simplifies the TF, **but never cancel a RHP plant pole** — the closed loop would be internally unstable.

$$G_oG_{c1}G_{c2}=\frac{100(0.25s+1)}{s(1.25s+1)(0.022s+1)(0.01s+1)}$$

中文：例 5-17 把超前网络的零点放到对象的极点 10 上（0.1s+1 对消），补偿后开环简化成下面那四因子形式。只能对消左半平面极点。

---

## 7. PID compensation — the three knobs in the loop

The controller in series with the plant, the one actually used in industry:

\[
G_c(s)=K_P+\frac{K_I}{s}+K_D s
=\frac{K_D s^2+K_P s+K_I}{s},
\qquad
u(t)=K_Pe+K_I\int e\,dt+K_D\frac{de}{dt}
\]

### 7.1 What each term does (time domain + frequency domain)

| Term | Bode shape | Phase | Type | \(e_{ss}\) | Transient / stability | Noise |
| --- | --- | --- | --- | --- | --- | --- |
| **P** \(K_P\) | flat gain, lifts the whole curve by \(20\lg K_P\) | \(0^\circ\) | unchanged | shrinks a finite error, never makes it 0 | raises \(\omega_c\), too large → less PM, oscillates | — |
| **I** \(K_I/s\) | corner at \(1/T_i\), below it \(-20\) dB/dec | \(-90^\circ\) at low \(\omega\) | **+1** | wipes out one order of error (step → 0) | adds lag, **reduces PM**, slower | filters noise |
| **D** \(K_Ds\) | corner at \(1/T_d\), above it \(+20\) dB/dec | \(+90^\circ\) at high \(\omega\) | unchanged | no effect | adds a zero, **adds damping**, raises PM | **amplifies high-frequency noise** |

中文：P 管增益和速度，I 管型别和稳态误差（代价是压低 PM），D 管阻尼和超调（代价是噪声，而且理想的纯微分做不出来）。

### 7.2 PID = lag + lead in disguise

With integral time \(T_i=K_P/K_I\) and derivative time \(T_d=K_D/K_P\):

\[
\text{PI: }G_c=K_P\left(1+\frac{1}{T_i s}\right)=\frac{K_P(T_i s+1)}{T_i s}
\qquad
\text{PD: }G_c=K_P(1+T_d s)
\]

\[
\text{PID (ideal)}=\text{PI}\times\text{PD}\ \text{型：}\quad
G_c(s)=K_P\left(1+\frac{1}{T_i s}+T_d s\right)
\]

| PID piece | Closest courseware compensator | Why |
| --- | --- | --- |
| I (integral) | lag / type +1 | low-frequency gain up, \(e_{ss}\) down |
| D (derivative) | **lead** | zero adds positive phase and damping |
| PI | lag-type | raises type, boosts low-frequency gain |
| PD | lead-type | adds phase lead / zero, raises PM |
| PID | **lag-lead**（combined） | low-freq integral + mid/high-freq zero |

中文：课件 5.3 说滞后-超前网络“合成后就是 PID 型校正”——I 对应低频积分（滞后型），D 对应零点（超前型）。工业实现用带滤波的实用 PID，避免纯微分放大噪声：

\[
G_c(s)=K_P\left(1+\frac{1}{T_i s}+\frac{T_d s}{1+T_d s/N}\right),\qquad N=5\sim20
\]

### 7.3 Worked example (courseware Ch. 3, unstable plant)

\[
G(s)=\frac{1}{s^2-1},\qquad H=1
\]

**P only**：\(\dfrac{Y}{R}=\dfrac{K_P}{s^2-1+K_P}\)，分母缺 \(s\) 项 ⇒ Routh 一票否决 ⇒ **no \(K_P\) stabilizes it**.

**PD control**：\(G_c=K_P+K_Ds\)：

\[
\frac{Y}{R}=\frac{K_P+K_Ds}{s^2+K_Ds+(K_P-1)}
\]

Stable iff \(\boxed{K_D>0,\ K_P>1}\).

**PID control**：\(G_c=K_P+K_Ds+K_I/s\)：

\[
\frac{Y}{R}=\frac{K_Ds^2+K_Ps+K_I}{s^3+K_Ds^2+(K_P-1)s+K_I}
\]

Routh on \(s^3+K_Ds^2+(K_P-1)s+K_I=0\)：

\[
K_D>0,\quad K_P>1,\quad K_I>0,\quad \boxed{K_D(K_P-1)>K_I}
\]

With I in the loop: step reference tracking \(T(0)=\dfrac{K_I}{K_I}=1\); constant disturbance rejection \(\dfrac{Y}{N}\Big|_{s\to0}=0\) (the \(s\) in numerator).

中文：P 只改常数项，救不了缺 \(s\) 项的系统；D 补上 \(s\) 项让它稳；I 再补一个极点，把阶跃误差和被控对象处的常值扰动全部清零，代价是稳定性条件多一条 \(K_D(K_P-1)>K_I\)。

### 7.4 Courseware summary comments

- **P**：simplest to implement, but not always sufficient for stabilization.
- **D**：improves stability and time response (more control over pole locations); arbitrary pole placement only valid for 2nd-order systems — in general only the **dominant poles** can be placed; cannot be implemented directly (needs approximation) and amplifies noise.
- **I**：essential for **perfect steady-state tracking of a constant reference** and **complete rejection of a constant disturbance**.

---

## 8. Feedback compensation (minor loop)

<svg style="width:100%;max-width:860px;height:auto;display:block;margin:12px auto;" viewBox="0 0 860 210" xmlns="http://www.w3.org/2000/svg"><defs><marker id="cp2-arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#222"/></marker></defs><line x1="20" y1="95" x2="72" y2="95" stroke="#222" stroke-width="1.8" marker-end="url(#cp2-arrow)"/><circle cx="90" cy="95" r="16" fill="#fff" stroke="#222" stroke-width="1.8"/><text x="76" y="88" font-size="16" font-family="sans-serif">+</text><text x="82" y="122" font-size="18" font-family="sans-serif">−</text><line x1="106" y1="95" x2="238" y2="95" stroke="#222" stroke-width="1.8" marker-end="url(#cp2-arrow)"/><rect x="240" y="68" width="160" height="54" fill="#fff" stroke="#222" stroke-width="1.8"/><text x="320" y="101" font-size="20" text-anchor="middle" font-family="sans-serif">G2(s)</text><text x="320" y="143" font-size="13" text-anchor="middle" font-family="sans-serif">enclosed block</text><line x1="400" y1="95" x2="648" y2="95" stroke="#222" stroke-width="1.8" marker-end="url(#cp2-arrow)"/><circle cx="620" cy="95" r="4" fill="#222"/><text x="662" y="90" font-size="15" font-family="sans-serif">Y</text><text x="662" y="112" font-size="12" font-family="sans-serif">to outer loop</text><line x1="620" y1="95" x2="620" y2="175" stroke="#222" stroke-width="1.8"/><line x1="620" y1="175" x2="470" y2="175" stroke="#222" stroke-width="1.8"/><rect x="310" y="150" width="160" height="50" fill="#eef4ff" stroke="#222" stroke-width="1.8"/><text x="390" y="181" font-size="18" text-anchor="middle" font-family="sans-serif">Gc(s) = Kh·s</text><line x1="310" y1="175" x2="90" y2="175" stroke="#222" stroke-width="1.8"/><line x1="90" y1="175" x2="90" y2="113" stroke="#222" stroke-width="1.8" marker-end="url(#cp2-arrow)"/></svg>

Close an inner loop with \(G_c(s)\) around a local element \(G_2(s)\):

\[
G_{2c}(s)=\frac{G_2(s)}{1+G_2(s)G_c(s)}
\]

**Design steps（局部反馈整定）**

1. Write the inner-loop open-loop \(G_2(s)G_c(s)\) and its characteristic equation \(1+G_2G_c=0\).
2. Match it with a standard second-order form \(s^2+2\zeta\omega_ns+\omega_n^2\) (or Routh) to solve the feedback coefficient \(K_h\) for the required \(\zeta\); check \(\omega_n\) is acceptable.
3. Replace the block by \(G_{2c}(s)=\dfrac{G_2}{1+G_2G_c}\), then analyse the outer loop (Routh / root locus / Bode) as usual.

| \(G_2(s)\) | Inner feedback \(G_c(s)\) | \(G_{2c}(s)\) | Effect |
| --- | --- | --- | --- |
| \(K/s\) (integrator) | \(K_h\) | \(\dfrac{1/K_h}{s/(KK_h)+1}\) | integrator → first-order inertia |
| \(K/(Ts+1)\) (inertia) | \(K_h\) | \(\dfrac{K/(1+KK_h)}{\frac{T}{1+KK_h}s+1}\) | same type, smaller time constant |
| \(K/(Ts+1)\) | \(K_h s\) (derivative) | \(\dfrac{K/(1+KK_h)}{(T+KK_h)s+1}\) | time constant **increases** (weaker inertia) |
| \(\dfrac{K}{T^2s^2+2\xi Ts+1}\) (oscillating) | \(K_h s\) (tacho) | \(\dfrac{K}{T^2s^2+2(\xi+\frac{KK_h}{2T})Ts+1}\) | **damping \(\xi\) increases**, overshoot drops |

**Worked example — velocity feedback adds damping**

\[
G_2(s)=\frac{4}{s(s+2)},\qquad G_c(s)=K_h s\ \text{(speed feedback)}
\]

\[
G_{2c}(s)=\frac{G_2}{1+G_2K_hs}=\frac{4}{s(s+2+4K_h)}
\]

With unit outer feedback:

\[
T(s)=\frac{4}{s^2+(2+4K_h)s+4}
\Rightarrow \omega_n=2,\quad \zeta=\frac{2+4K_h}{4}=0.5+K_h
\]

Without speed feedback \(\zeta=0.5\) (25% overshoot); take \(K_h=0.5\Rightarrow\zeta=1.0\) (critically damped) and \(\omega_n=2\) stays unchanged. 中文：测速反馈只加大阻尼项、不改自然频率。

**Two more facts**

- Ideal derivative is hard to build; tachometer / speed feedback \(K_hs/(T_is+1)\) with small \(T_i\) works almost the same.
- Replacing an element: when \(|G_2(j\omega)G_c(j\omega)|\gg1\),
  \[
  G_{2c}(j\omega)\approx\frac{1}{G_c(j\omega)}
  \]
  the block behaves as \(1/G_c\), almost independent of \(G_2\) ⇒ low sensitivity to plant parameter changes.
- Example 5-19（课件）：minor-loop damping \(\zeta=0.8\), outer-loop \(\zeta=0.6\) — solve \(K_f\) from the minor-loop characteristic equation, then check outer loop.

中文：局部反馈不靠串东西，而是**把对象自己改掉**：比例反馈包围积分器 → 变惯性；测速反馈包围振荡环节 → 阻尼变大、超调变小；包围惯性环节 → 时间常数变小（惯性减弱）。

---

## 9. Feedforward compensation

**Idea**：measure the reference or the disturbance and send a correction signal directly to the plant through a **parallel path** that bypasses the feedback loop. It acts immediately (before the error shows up) and **does not change the closed-loop poles**.

### 9.1 Input feedforward (顺馈 / reference feedforward)

With \(G_1(s)\) the controller, \(G_2(s)\) the plant and feedforward \(F_r(s)\) from the reference:

\[
Y(s)=\frac{F_r(s)G_2(s)+G_1(s)G_2(s)}{1+G_1(s)G_2(s)}\,R(s)
\]

Set \(F_r(s)=\dfrac{1}{G_2(s)}\)（\(H=1\)）⇒ numerator \(=1+G_1G_2\) ⇒ \(Y(s)=R(s)\), both transient and steady-state error are zero. General \(H(s)\): \(F_r(s)=H^{-1}(s)G_2^{-1}(s)\).

### 9.2 Disturbance feedforward (扰动前馈)

Disturbance \(N(s)\) enters at the plant input; add a feedforward channel through \(F_n(s)\) with the opposite sign:

\[
Y(s)=\frac{G_2(s)\,[1-F_n(s)G_1(s)]}{1+G_1(s)G_2(s)}\,N(s)
\Rightarrow F_n(s)=\frac{1}{G_1(s)}\quad\Rightarrow\quad Y(s)\equiv0
\]

中文：前馈做的事只有一件——让“扰动/给定 → 输出”那个传递函数的**分子等于 0**（误差全补偿条件）。

**Mini example**：\(G_1=10,\ G_2=\dfrac{1}{s+1}\), unit-step disturbance \(N=1/s\).

- No feedforward: \(\dfrac{Y}{N}=\dfrac{1}{s+11}\Rightarrow y(\infty)=\dfrac{1}{11}\approx0.091\).
- Feedforward \(F_n=\dfrac{1}{G_1}=0.1\): \(1-F_nG_1=0\Rightarrow y(\infty)=0\).

**Advantages**（课件原文三条）：

1. Adding feedforward control does not affect the poles of the closed-loop transfer function.
2. It can reduce the burden of feedback control, so the feedback gain can be made smaller — easier to keep the system stable.
3. The compensation is generated through the feedforward channel **before** the disturbance reaches the output, so it is more timely than pure feedback.

**Limitations**：

1. Perfect compensation requires exact pole-zero cancellation; since \(G_1,G_2\) are proper (denominator order > numerator order), \(1/G_1\) or \(1/G_2\) is improper and cannot be realized exactly — only approximated.
2. Variations in \(G_1,G_2,F_r,F_n\) degrade the compensation; it relies on an accurate model.

中文：前馈开环、快、不改极点，但依赖模型且理想装置不可实现；所以实际总是“前馈 + 反馈”一起用。

---

## 10. Compound compensation (feedback + feedforward)

**Compound control = ordinary feedback loop (for stability and accuracy under modelling errors) + feedforward channel (for zero-error tracking or disturbance rejection).** Two standard configurations from the courseware:

| Configuration | Feedforward condition | Effect |
| --- | --- | --- |
| Input feedforward + feedback | \(F_r(s)=\dfrac{1}{G_2(s)}\)（\(H=1\)） | \(Y(s)=R(s)\): transient and steady-state error both zero |
| Disturbance feedforward + feedback | \(F_n(s)=\dfrac{1}{G_1(s)}\) | \(Y(s)\) completely independent of \(N(s)\): zero error after disturbance |
| (Ch. 3 general form) | \(F(s)=-\dfrac{1}{G_1(s)}\) in \(1+FG_1=0\) | disturbance rejection |
| (Ch. 3 general form) | \(F(s)=\dfrac{1}{H(s)G_2(s)}\) | \(\Phi_r=1/H\), tracking error \(E=0\) |

**Exam method（复合校正大题三步）**

1. Write the closed-loop transfer function from the given diagram with the unknown feedforward \(G_r(s)\) (or \(F_n(s)\)).
2. Set the numerator of the error / disturbance-to-output transfer function to zero ⇒ **error fully compensated condition**.
3. Combine with the dynamic requirement (overdamped / Routh / root locus / damping ratio / PM) to solve the remaining gain \(K\).

**Example 5-18（课件）**：first \(G'(s)=\dfrac{10K}{s(0.1s+1)(0.5s+1)}\), i.e. \(K^*=200K\) and \(G'(s)=\dfrac{K^*}{s(s+10)(s+2)}\). Require the closed loop **overdamped** and **\(e_{ss}=0\) for a ramp input** by choosing \(K\) and input feedforward \(G_r(s)\).

- Overdamped（根轨迹与实轴分离点）：\(\dfrac{dG'}{ds}=0\) gives \(3s^2+24s+20=0\), so \(s=-0.95\)（between 0 and −2）. Open-loop gain there: \(K=\dfrac{\lvert s(s+10)(s+2)\rvert}{200}\Big|_{s=-0.95}\approx0.045\).
- Ramp zero error：error transfer function, with \(R(s)=1/s^2\):

$$E(s)=\frac{s(0.1s+1)(0.5s+1)-10KG_r(s)}{s(0.1s+1)(0.5s+1)+10K}\,R(s)$$
  \[
  e_{ss}(\infty)=\lim_{s\to0}sE(s)
  =\lim_{s\to0}\frac{s(0.1s+1)(0.5s+1)-10KG_r(s)}{10K\,s}=0
  \]
  ⇒ \(G_r(s)=\tau s\) and \(10K\tau=1\Rightarrow \tau=\dfrac{1}{10K}\approx2.22\).

中文：复合校正题目里，动态要求（过阻尼/分离点）用来定 \(K\)，稳态要求（斜坡误差为 0）用来定前馈 \(G_r(s)=\tau s\)，两条线各算各的，最后合起来。

## 11. Answer sentences

- "A lead compensator \(G_c(s)=\frac{1+\alpha Ts}{1+Ts}\) (\(\alpha>1\)) contributes its maximum phase lead \(\varphi_m=\arcsin\frac{\alpha-1}{\alpha+1}\) at \(\omega_m=\frac{1}{T\sqrt\alpha}\), where its magnitude is \(10\lg\alpha\) dB."
- "To raise the phase margin from \(\gamma_0\) to \(\gamma\), set \(\varphi_m=\gamma-\gamma_0+\varepsilon\) with a safety margin \(\varepsilon\), then place \(\omega_m\) at the frequency where the uncompensated magnitude is \(-10\lg\alpha\) dB so that it becomes the new gain crossover."
- "A lag compensator cuts the mid- and high-frequency gain by \(20\lg\beta\) dB, moving the gain crossover to the frequency \(\omega_{c2}\) where the uncompensated phase margin is \(\gamma+\varepsilon\); its zero is placed at \(\omega_{c2}/10\sim\omega_{c2}/4\) to keep its own phase lag below \(15^\circ\)."
- "Negative speed feedback around an oscillating element increases the damping ratio, while proportional feedback around an integrator turns it into a first-order inertia."
- "With feedforward \(F_r(s)=1/G_2(s)\) the output reproduces the input with zero error; with disturbance feedforward \(F_n(s)=1/G_1(s)\) the disturbance is completely rejected."
- "A lead compensator increases the phase margin and bandwidth at the cost of high-frequency noise amplification; a lag compensator improves steady-state accuracy or phase margin at the cost of reduced bandwidth."
- "Adding an integral term raises the system type by one and eliminates the steady-state error to a step input, but it adds \(-90^\circ\) of phase and reduces the phase margin; the derivative term adds a zero, increases damping and the phase margin, but amplifies high-frequency noise and must be implemented with a filter."
- "For \(G=\frac{1}{s^2-1}\), proportional control alone cannot stabilize the system because the characteristic polynomial has no \(s\) term; PD control stabilizes it when \(K_D>0\) and \(K_P>1\), and PID control requires \(K_D>0\), \(K_P>1\), \(K_I>0\) and \(K_D(K_P-1)>K_I\)."
- "Speed feedback \(K_h s\) around \(G_2(s)=\frac{4}{s(s+2)}\) gives \(T(s)=\frac{4}{s^2+(2+4K_h)s+4}\), so the damping ratio becomes \(\zeta=0.5+K_h\) while \(\omega_n=2\) is unchanged."
- "With input feedforward \(F_r(s)=\frac{1}{G_2(s)}\) and \(H=1\), the numerator of \(Y/R\) becomes \(1+G_1G_2\), so \(Y(s)=R(s)\) and the error is identically zero; with disturbance feedforward \(F_n(s)=\frac{1}{G_1(s)}\), the numerator of \(Y/N\) becomes zero, so the output is completely unaffected by the disturbance."

## 12. Pitfalls

1. **\(\alpha\) 的方向**：课件 \(\alpha>1\) 在分子（\(\frac{1+\alpha Ts}{1+Ts}\)），\(\alpha=\frac{1+\sin\varphi_m}{1-\sin\varphi_m}\)；写成 \(\alpha'<1\) 在分母时 \(\alpha'=1/\alpha\)。答题先写清自己用的形式。
2. **补相角要加安全余量 \(\varepsilon\)**：超前取 \(5^\circ\sim16^\circ\)；滞后取 \(15^\circ\sim20^\circ\)（留给滞后网络自己的滞后）。不加余量做完 PM 会差几度。
3. **超前网络的拐点**：\(\omega_1=\omega_m/\sqrt\alpha\)（零点），\(\omega_2=\omega_m\sqrt\alpha\)（极点）；别写成 \(\omega_m/\alpha\) 和 \(\omega_m\alpha\)。
4. **无源网络的衰减要补**：无源超前网络带 \(1/\alpha\) 系数，最后总增益要乘回 \(\alpha\)；多数课件例题直接把总增益写成 \(K\)。
5. **\(\beta\) 是线性倍数不是 dB**：\(20\lg\beta=L_o+L_{c1}\)，先求 dB 再换算。
6. **滞后零极点顺序**：\(G_c=\frac{1+Ts}{1+\beta Ts}\) 零点在 \(\frac{1}{T}\)（高）、极点在 \(\frac{1}{\beta T}\)（低）；写反就成了超前。
7. **\(\alpha\le14\)**：\(\varphi_m\approx60^\circ\) 已是上限，噪声和实现都不允许再大。
8. **滞后网络零点别放在 \(\omega_{c2}\) 附近**：\(\frac{1}{T}=\frac{1}{10}\sim\frac{1}{4}\omega_{c2}\)，否则它自己的滞后把余量吃掉。
9. **零极点对消只能对消左半平面极点**：对消 RHP 极点会导致内部不稳定。
10. **前馈不改变闭环极点**，但要求被控对象模型精确，不能完全实现。
11. **PID ≠ 三个独立旋钮**：P 只改常数项、不补缺项；D 才补 \(s\) 项；I 补极点。三者同时在场时别漏掉 Routh 的附加条件（如 \(K_D(K_P-1)>K_I\)）。
12. **纯微分不可实现**：\(K_Ds\) 阶数上分子高于分母，实际用 \(T_ds/(1+T_ds/N)\) 近似，\(N=5\sim20\)。
13. **局部反馈要先检查内环稳定**：内环的 \(1+G_2G_c=0\) 本身不稳时，外层怎么调都没用；测速反馈是加阻尼项，不是提高 \(\omega_n\)。
14. **前馈条件的方向**：输入前馈用 \(1/G_2\)（或 \(H^{-1}G_2^{-1}\)），扰动前馈用 \(1/G_1\)（或 \(1+FG_1=0\) 的负号），两者别对调。
15. **复合校正的答案要分两段**：动态指标定增益（过阻尼/分离点/Routh/PM），稳态误差为 0 定前馈参数（如 \(G_r=\tau s\)，\(10K\tau=1\)）。

## 13. Self-check

**Q1（lead）**：\(G_o(s)=\dfrac{K}{s(s+1)}\), require \(K=12\), \(\gamma\ge45^\circ\). Use lead compensation and find \(G_c(s)\).

Hint: \(\omega_{c1}=3.46\), \(\gamma_0=16.1^\circ\), take \(\varphi_m=45^\circ-16.1^\circ+11^\circ\approx40^\circ\Rightarrow\alpha=4.60\); \(\omega_m\approx5.07\); \(\omega_1=2.36\), \(\omega_2=10.87\); \(G_c(s)\approx\dfrac{1+s/2.36}{1+s/10.87}\). Verify PM ≈ 51°.

**Q2（PID）**：\(G(s)=\dfrac{1}{s^2-1}\). Write the PID characteristic equation and the Routh stability conditions, then tell which term makes the step error zero.

Answer: \(s^3+K_Ds^2+(K_P-1)s+K_I=0\); \(K_D>0\), \(K_P>1\), \(K_I>0\), and \(K_D(K_P-1)>K_I\); the integral term (I) makes \(T(0)=1\) and rejects constant disturbance.

**Q3（feedback / feedforward）**：\(G_2(s)=\dfrac{9}{s(s+3)}\), inner speed feedback \(K_hs\), outer unity feedback. Find \(K_h\) for \(\zeta=1\).

Answer: \(T(s)=\dfrac{9}{s^2+(3+9K_h)s+9}\), so \(\omega_n=3\) and \(\zeta=\dfrac{3+9K_h}{6}=1\Rightarrow K_h=\dfrac{1}{3}\).

## Related

- [[超前与滞后对照：从结构到选药]] —— lead/lag 镜像对照表、五步分岔图、选药流程与成绩单
- [[单级校正的天花板：α、β 上限与拆两级]] —— 一级不够的时候："要补的角度 >55°~60°" 与 "要压的幅值 >20 倍" 两条上限，以及拆两级的算法
- [[超前校正例题：五步设计与校验]] —— 超前设计的完整例题：\(G_0=\dfrac{10}{s(s+1)}\)，\(PM\ge45^\circ\)，\(G_c=\dfrac{1+s/2.25}{1+s/8.31}\)
- [[滞后校正例题：五步设计与校验]] —— 滞后设计的完整例题：同一对象 \(G_c=\dfrac{1+12.3s}{1+123s}\)，\(PM=46^\circ\)
- [[滞后-超前校正例题：两级设计与校验]] —— 滞后-超前的完整例题：\(G_0=\dfrac{100}{s(s+1)(s+5)}\) 不稳定，两级设计 \(PM=49^\circ\)
- [[PID 校正例题：从指标到三个增益]] —— PID 极点配置完整例题：同一对象，\(M_p\le20\%\)、\(t_s\le2\) s、ramp \(e_{ss}=0\)
- [[自动控制原理整体框架]] —— 整门课的主线：建模 → 三视角分析 → 校正综合
- [[频域判稳：三步与五个例子]] —— 校正前先会算 PM、GM 和临界增益
- [[波特图：五种积木、四种形状、十个例子]] —— 校正的绘图基础与三频段分析
- [[PID 增益与静态误差系数：旋钮和成绩]] —— PID 三个增益对型别与 \(e_{ss}\) 的影响（稳态视角）
- [[控制器与系统：方框图上谁是谁]] —— \(C(s)\) 是输出、\(G_c(s)\) 是校正环节，别混
- [[误差传递函数：从方框图读出 E=R(1+G)]] —— 方框图上 R、E、C 与 \(G_c\) 的位置
- [[时域准确度：三种跟住能力与三个误差系数]] —— 校正第一步的 \(K\) 从 e_ss 要求来
- [[时域快速性：快慢看极点实部]] —— 零点、极点怎么影响动态
- [[时域、频域与根轨迹三种方法]] —— 同一系统的三种视角与互验