# Qubit State and the Hadamard Gate
### qubit 状态与 H 门（卡片）

**One-liner / 一句话**：A qubit is two amplitudes; measurement turns them into probabilities by squaring; the Hadamard gate replaces them by their sum and difference, scaled by \(1/\sqrt2\).

---

## 1. State = two amplitudes

Write the state as a pair \((a, b)\):

| State | Pair | Meaning |
| --- | --- | --- |
| \(|0\rangle\) | \((1,\ 0)\) | certainly 0 |
| \(|1\rangle\) | \((0,\ 1)\) | certainly 1 |
| \(|+\rangle\) | \((0.707,\ 0.707)\) | equally likely |

Normalization rule: \(|a|^2+|b|^2=1\).

中文：把 qubit 想成一个盒子两格，第一格是“0 的份量”，第二格是“1 的份量”，两格平方加起来必须等于 1。

## 2. Measurement (Born rule)

\[
P(0)=|a|^2,\qquad P(1)=|b|^2
\]

After measurement the state collapses to the observed outcome.

中文：测量就是按平方抽奖，抽完状态就定死，原来的份量信息没了。

## 3. The Hadamard rule

\[
a'=\frac{a+b}{\sqrt2},\qquad b'=\frac{a-b}{\sqrt2}
\]

Three worked cases:

| Input | Output | What happened |
| --- | --- | --- |
| \((1,0)\) | \((0.707,\ 0.707)\) | certainty → superposition |
| \((0.707,0.707)\) | \((1,\ 0)\) | superposition → certainty |
| \((0,1)\) | \((0.707,\ -0.707)\) | same probabilities, flipped sign |

中文：H 就是“把两格换成和与差，各除以 1.414”。不用背矩阵，记这条规则就够。

## 4. Why the minus sign matters

The negative amplitude gives the same probability, \((-0.707)^2=0.5\), but it makes amplitudes **cancel** the next time they are mixed. That cancellation is interference, and it is what real algorithms exploit.

中文：负号不改变这一次的测量结果，但会改变下一次乘门之后的抵消或加强——这就是“干涉”，量子算法真正干活的地方。

## 5. Three things to memorize

1. \(|a|^2+|b|^2=1\).
2. Measurement samples by the square of each amplitude.
3. \(H=\left(\dfrac{a+b}{\sqrt2},\ \dfrac{a-b}{\sqrt2}\right)\), and \(H^2=I\) (twice H = nothing).

## 6. Self-check

Compute \(H(0.6,\ 0.8)\).

Answer: \(\left(\dfrac{1.4}{1.414},\ \dfrac{-0.2}{1.414}\right)\approx(0.990,\ -0.141)\). Check: \(0.990^2+0.141^2=1\).

## Related

- [[以赛代练·第一步 刷题建立手感（12月–2月）]] —— 这一步的知识点来源
- 下一步：CNOT 与纠缠（两个 qubit 怎么被绑在一起）
