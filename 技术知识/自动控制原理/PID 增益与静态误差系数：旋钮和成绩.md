# PID Gains vs Static Error Constants: Knobs vs Grades
### PID 增益与静态误差系数：旋钮和成绩（卡片）

**One-liner / 一句话**：\(K_P,K_I,K_D\) 是控制器里你拧的**旋钮**；\(K_p,K_v,K_a\) 是开环系统在三种测试输入下的**成绩**。字母都带 K，但不是同一个东西。

---

## 1. Side by side

| | PID gains 控制器增益 | static error constants 静态误差系数 |
| --- | --- | --- |
| Whose property 属于谁 | controller \(C(s)\) | open loop \(G(s)\) |
| Symbols | \(K_P,\ K_I,\ K_D\) | \(K_p,\ K_v,\ K_a\) |
| Meaning | proportional / integral / derivative action | position / velocity / acceleration error constant |
| Definition | \(C(s)=K_P+\dfrac{K_I}{s}+K_D s\) | \(K_p=\lim G,\ K_v=\lim sG,\ K_a=\lim s^2G\) |
| How many "active" | three actions work **at once** | three all defined; one finite, the other two \(0\) or \(\infty\) |
| Role | **means 手段** | **grades 成绩** |

中文：PID 三个同时存在，是因为它们本就是三种并列的运算；误差系数三个是同一开环的三种读数。

## 2. What each PID term does to accuracy

| Term | In open loop | Type changes? | Effect on \(e_{ss}\) |
| --- | --- | --- | --- |
| P: \(K_P\) | multiplies the gain | no | shrinks a finite error（如 \(\frac{1}{1+K_P}\)），**cannot make it 0** |
| I: \(K_I/s\) | adds one integrator | **yes, +1** | wipes out one order of error（step → 0 …） |
| D: \(K_D s\) | adds a zero | no | almost no effect on steady-state error（improves transient / stability） |

中文：**只有 I 改变型别**，让误差从有限变成 0；P 只把残差按比例压小；D 管动态、不管稳态。

## 3. Example

Plant \(G_0=\dfrac{1}{s+1}\)（Type 0）.

**P only**: \(G=\dfrac{K_P}{s+1}\) ⇒ Type 0，unit step error \(=\dfrac{1}{1+K_P}\)，永远有残差。

**Full PID**: \(C(s)=K_P+\dfrac{K_I}{s}+K_D s\)

\[
G=C\,G_0=\frac{K_D s^2+K_P s+K_I}{s(s+1)}
\]

- denominator has \(s\) ⇒ **Type 1** ⇒ step error \(=0\)
- velocity constant:

\[
K_v=\lim_{s\to0}sG=\lim_{s\to0}\frac{K_D s^2+K_P s+K_I}{s+1}=K_I
\]

- so unit ramp error \(=1/K_I\)，由积分增益 \(K_I\) 决定
- D term changes neither type nor \(K_v\) ⇒ no help on steady-state accuracy

## 4. One-line summary

> **PID = means 手段；error constants = grades 成绩。** I 改型别，P 缩残差，D 管动态；\(K_p,K_v,K_a\) 不是旋钮。

## 5. Answer sentence

> Do not confuse the proportional gain \(K_P\) of the PID controller with the position error constant \(K_p\): the former is a design parameter in \(C(s)\), the latter is a property of the open-loop transfer function \(G(s)H(s)\).

## Related

- [[时域准确度：三种跟住能力与三个误差系数]] —— 三种跟住能力与 \(K_p,K_v,K_a\) 全表
- [[误差传递函数：从方框图读出 E=R(1+G)]] —— \(E=R/(1+G)\) 与终值定理
- [[首一、尾一、多项式：各配哪个增益]] —— 误差系数里那个有限值 = 尾一 \(K_0\)
- [[时域、频域与根轨迹三种方法]] —— 三种视角的分工
- [[控制器与系统：方框图上谁是谁]] —— 方框图上 C(s)、G(s) 各在哪（带图）
- [[自动控制原理整体框架]] —— 整门课的主线
- [[校正：lead、lag、PID、反馈、前馈与复合]] —— P/I/D 在频域校正里的位置：PI≈lag、PD≈lead、PID≈lag-lead，含例 3 不稳定对象整定
- [[PID 校正例题：从指标到三个增益]] —— 同一对象的完整设计例题：极点配置出三个增益 + 零点吃阻尼的仿真回看