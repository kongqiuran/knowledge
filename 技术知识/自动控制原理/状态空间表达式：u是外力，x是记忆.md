# State Space: \(u\) Pushes from Outside, \(x\) Remembers Inside
### 状态空间表达式：u 是外力，x 是记忆（含"同一个系统的几种模型"）

**One-liner / 一句话**：A state-space model **breaks one \(n\)-th order ODE into \(n\) first-order ODEs**. \(u\) is the outside input (independent), \(\mathbf x\) is the internal state vector (carries history and initial conditions), \(y\) is whatever you choose to look at.

中文：状态空间表达式不是新学问，就是"高阶微分方程拆成一阶方程组"的行向量写法。\(u\) 从外面推，\(x\) 在里面记账，\(y\) 被挑出来看。

---

## 1. The model and its four matrices

\[
\underbrace{\dot{\mathbf x}=A\mathbf x+B u}_{\text{state equation 状态方程}},
\qquad
\underbrace{y=C\mathbf x+D u}_{\text{output equation 输出方程}}
\]

| Symbol | Name | Job | Size |
| --- | --- | --- | --- |
| \(\mathbf x\) | state vector 状态向量 | 系统的"记忆"；给定 \(\mathbf x(0)\) 和 \(u(t)\) 就唯一决定未来 | \(n\times1\) |
| \(A\) | system matrix 系统矩阵 | 极点与稳定性：\(\det(sI-A)=0\) 就是特征方程 | \(n\times n\) |
| \(B\) | input matrix 输入矩阵 | \(u\) 从哪几个通道进来 | \(n\times m\) |
| \(C\) | output matrix 输出矩阵 | 哪些状态被"看到" | \(p\times n\) |
| \(D\) | feedthrough 直接传递 | \(u\) 不经过动态直接到 \(y\) 的那一路，通常 \(0\) | \(p\times m\) |

**Order and state count match**: \(n\) 阶系统 \(\Rightarrow\) \(n\) 个状态变量 \(\Rightarrow\) 需要 \(n\) 个初始条件。先求导一次就要一个初值，所以阶数就是"最少要几个初值"。

整条方程只有**一阶导数**，这是它和传递函数最大的形式差别：写成 \(\dot{\mathbf x}=\dots\) 的形式，计算机才能一步一步往前推。

## 2. \(u\) vs. \(x\): the three-layer difference

| | \(u\) (input 输入) | \(\mathbf x\) (state 状态) |
| --- | --- | --- |
| Where from | 系统外部，由你施加 | 系统内部，由方程算出 |
| Role in maths | 自变量（说它是"自变量"因为它不受系统约束） | 因变量，被 \(u\) 和自身历史推动 |
| Initial value | **没有初值这一说**，它是一整段函数 \(u(t)\) | **必须有** \(\mathbf x(0)\)，解 ODE 的起点 |
| Count | \(m\) 个（输入通道数） | \(n\) 个（系统阶数） |
| Where in the equation | 等号右边，被 \(B\) 送进来 | 出现在 \(\dot{\mathbf x}\) 和 \(y=C\mathbf x\) 里 |

Side-by-side in the exam problem:

\[
\dot x_1=x_2,\qquad \dot x_2=-2x_1-3x_2+u,\qquad y=x_1
\]

- \(u\) 只进第二个方程（因为 \(B=\begin{bmatrix}0\\1\end{bmatrix}\)）——它是**推手**。
- \(x_1,x_2\) 互相推动 —— 它们是**记账的**。给同一个 \(u(t)\)，不同 \(\mathbf x(0)\) 得到不同 \(y(t)\)；反过来 \(u\) 自己不带任何历史。
- \(C=\begin{bmatrix}1&0\end{bmatrix}\) 只把 \(x_1\) 送出去，所以 \(x_2\) 你看不到但确实存在。

**Water-tank analogy / 水箱类比**：\(u\) 是进水阀开度（你控制），\(x\) 是水位（系统的记忆），\(y\) 是水位计读数。阀门开度不能当"初始水位"，那是 \(x(0)\) 的事。

## 3. "Several models" 的完整版在另一张卡

ODE、\(G(s)\)、\(G(j\omega)\)、状态空间、方框图不是不同的课，而是同一个系统的不同语言（外部描述 vs 内部描述）。完整对照表、换算路线、以及"一个系统六种写法"的演示见 [[同一系统的几种描述：方程、传递函数、状态空间、方框图]]。

A1 只需要这三条：

\[
G(s)=C(sI-A)^{-1}B+D,\qquad \text{denominator}=\det(sI-A),\qquad \text{poles}=\operatorname{eig}(A)
\]

## 4. Worked example — the mock-exam A1

\[
\dot{\mathbf x}=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}\mathbf x+\begin{bmatrix}0\\1\end{bmatrix}u,
\qquad y=\begin{bmatrix}1&0\end{bmatrix}\mathbf x
\]

**Step 1 — expand the matrices** (this is the part that is usually skipped):

\[
\dot x_1=x_2,\qquad \dot x_2=-2x_1-3x_2+u,\qquad y=x_1
\]

**Step 2 — eliminate the states**: \(y=x_1\Rightarrow\dot y=x_2\Rightarrow\ddot y=\dot x_2=-2y-3\dot y+u\):

\[
\ddot y+3\dot y+2y=u\quad\xrightarrow{\ \mathcal L\ }\quad (s^2+3s+2)Y=U
\]

\[
G(s)=\frac{1}{s^2+3s+2}
\]

**Step 3 — the formula route** \(G=C(sI-A)^{-1}B+D\):

\[
sI-A=\begin{bmatrix}s&-1\\2&s+3\end{bmatrix},\qquad
\det(sI-A)=s(s+3)+2=s^2+3s+2
\]

\[
(sI-A)^{-1}=\frac{1}{\Delta}\begin{bmatrix}s+3&1\\-2&s\end{bmatrix}
\Rightarrow (sI-A)^{-1}B=\frac{1}{\Delta}\begin{bmatrix}1\\s\end{bmatrix}
\]

\(C=[1\ \ 0]\) takes only the first entry \(\Rightarrow G(s)=\dfrac{1}{s^2+3s+2}\).

**Step 4 — canonical-form shortcut** (this shape appears constantly):

\[
A=\begin{bmatrix}0&1\\-a_0&-a_1\end{bmatrix},\ B=\begin{bmatrix}0\\1\end{bmatrix},\ C=[b_0\ \ b_1],\ D=0
\Rightarrow
G(s)=\frac{b_1 s+b_0}{s^2+a_1 s+a_0}
\]

Here \(a_0=2,a_1=3,b_0=1,b_1=0\) \(\Rightarrow\) \(G=\dfrac{1}{s^2+3s+2}\), answer A.

| Wrong option | What went wrong |
| --- | --- |
| \(s/\Delta\) | used the wrong row of \((sI-A)^{-1}B\) (as if \(C=[0,1]\)) |
| \(1/(s^2-3s+2)\) | sign slip in \(\det\): \(s(s+3)-(-1)(2)\) |
| \((s+3)/\Delta\) | took the \((1,1)\) entry of the adjugate, forgot \(B=[0;1]\) |

## 5. Why keep the state space at all

- **Internal information**: 传递函数只描述端口关系，看不到内部；零输入响应（初值引起的响应）只能用状态空间表达。
- **Numerical simulation**: 全是一阶导数，程序每步只做线性代数。
- **MIMO**: 多输入多输出只是 \(B,C\) 多几列几行，不用改形式。
- **Pole check**: \(A\) 的特征值就是 \(G(s)\) 的极点；\(\det(sI-A)=0\) 与 \(1+GH=0\) 是同一个特征方程。
- **Modern control**: 状态反馈、极点配置、观测器、能控能观，全部建立在这个形式上。

## 6. Answer sentence

> The system has two states \(x_1=y,\ x_2=\dot y\). Eliminating the states gives \(\ddot y+3\dot y+2y=u\), hence \(G(s)=Y(s)/U(s)=1/(s^2+3s+2)\). Equivalently \(G(s)=C(sI-A)^{-1}B+D\) with \(\det(sI-A)=s^2+3s+2\), which confirms the same denominator.

## 7. Pitfalls

- **\(x\) 不等于输出**：只有被 \(C\) 选中的那些状态才出现在 \(y\) 里。
- **维度要对**：\(A\) 是 \(n\times n\)，\(B\) 的**行数**必须等于 \(n\)（行数跟状态走，列数跟输入走）。
- **分母永远是 \(\det(sI-A)\)**：不是 \(A\) 的行列式，也不是"特征方程写反"。
- **\(u\) 不是单位阶跃**：有的书用 \(u(t)\) 表示 \(1(t)\)，看到 \(\dot x=Ax+Bu\) 时它是输入信号。
- **\(D\neq0\) 时 \(G(s)\) 不是严格真分式**（分子分母同阶），此时才有直接传递项。
- **状态变量不唯一**：换一组坐标（相似变换）\(A,B,C\) 都变，但 \(G(s)\) 不变。

## Related

- [[同一系统的几种描述：方程、传递函数、状态空间、方框图]] —— 七种描述、换算路线、一个系统六种写法（带图）
- [[自动控制原理整体框架]] —— 整门课的主线，状态空间是"建模"那一层
- [[TSGSHS：T(s)、G(s)、H(s)三个传递函数]] —— 传递函数的三种身份
- [[首一、尾一、多项式：各配哪个增益]] —— 从 \(G(s)\) 读增益前先认形式
- [[时域判稳：Routh 第一列]] —— \(A\) 的特征值 \(\Leftrightarrow\) Routh 表第一列
- [[根轨迹绘制：八条规则与手绘顺序]] —— \(K\) 变时极点怎么走
- [[时域快速性：快慢看极点实部]] —— 极点实部决定 \(t_s\)
- [[阻尼与稳定：振不振还是发不散]] —— 复极点的实部虚部各管什么
- [[给电路图写方程：全部题型与方法]] —— 状态方程的物理来源：RLC 电路图上怎么选 \(v_C\)、\(i_L\) 列方程
