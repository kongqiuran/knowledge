# Why the Hadamard Gate Looks Like This
### H 门为什么是 \((a\pm b)/\sqrt2\)（卡片）

**One-liner / 一句话**：\(H\) is a 180° rotation about the 45° axis — geometrically a mirror in state space, algebraically a two-point Fourier transform (butterfly), and the \(\sqrt2\) exists only to keep the arrow's length at 1.

---

## 1. Where \(\sqrt2\) comes from

A qubit state is a unit arrow: \(|a|^2+|b|^2=1\). Every gate is a rotation, so it must preserve length.

Rotating "straight up" \((1,0)\) to the 45° direction naturally gives \((1,1)\), but that has length \(\sqrt2\). Dividing by \(\sqrt2\) restores length 1:

\[
\frac{1}{\sqrt2}(1,1)=(0.707,\ 0.707),\qquad 0.707^2+0.707^2=1
\]

So \(\sqrt2\) is just the hypotenuse of a 45° right triangle. Every unitary gate has columns of length 1 for the same reason.

中文：√2 不是玄学，是“转动不能改变箭头长度”逼出来的归一化因子；不然概率和会变成 2。

## 2. "Sum and difference" = butterfly

\[
a'=\frac{a+b}{\sqrt2},\qquad b'=\frac{a-b}{\sqrt2}
\]

One addition, one subtraction, one normalization — exactly the 2-point DFT butterfly from signal processing, with twiddle factors equal to ±1.

中文：这就是信号处理课里蝶形运算的最简版，只有 ±1、没有旋转因子。

## 3. H is a 180° rotation about the 45° axis

- Naive view: "up" rotates to 45° → certainty becomes superposition.
- Rotate again: total 360° → back to start, hence \(H^2=I\).
- The 45° axis is chosen because it keeps entries real and \(\pm1\) while staying unitary.

中文：H 绕过 \((1,0,1)\) 方向的轴转 180°，所以打两次回到原样。

## 4. H is a change of basis

\(H|0\rangle=|+\rangle\), \(H|1\rangle=|-\rangle\). Measuring Z right after an H is equivalent to measuring X before it. Most "look at the problem from another angle" tricks in quantum algorithms are exactly this.

中文：H 换的是“观测坐标系”，Z 基底 ↔ X 基底，这是干涉类算法的入口。

## 5. One gate, three readings

| View | Statement | Use |
| --- | --- | --- |
| Geometry | 180° rotation about 45° axis | why \(H^2=I\) |
| Signal processing | 2-point DFT butterfly | why it shows up in QFT |
| Linear algebra | change of basis \(Z\leftrightarrow X\) | why it creates interference |

Stacking \(H\) on \(n\) qubits gives the Walsh–Hadamard transform; the quantum Fourier transform is its generalization with phase factors.

中文：n 个 H 并排就是 Walsh–Hadamard 变换，QFT 是它的推广版本——所以 H 在算法里几乎无处不见。

## 6. Three things to memorize

1. \(\sqrt2\) = length-preserving normalization.
2. \(H\) = sum/difference = butterfly = 2-point DFT.
3. \(H\) rotates 180° about the 45° axis, so \(H^2=I\).

## 7. Self-check

Design intuition: if a gate maps \((1,0)\) to \((0.6,\ 0.8)\), why is that legal?

Answer: because \(0.6^2+0.8^2=1\) — the arrow keeps its length. Any pair on the unit circle is a legal state.

## Related

- [[Qubit 状态与 H 门]] —— 规则本身与三个算例
- [[以赛代练·第一步 刷题建立手感（12月–2月）]] —— 知识点出处
- 下一步：CNOT 与纠缠
