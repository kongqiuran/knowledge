# The Four Field Vectors: E, D, B and H
### 四个场量：E、D、B、H（卡片）

**One-liner / 一句话**：Four vectors in **two pairs** — (E, D) is the electric pair, (B, H) is the magnetic pair. **E and B are the "real" force fields** you can feel and measure; **D and H are the "bookkeeping" fields** that absorb what the medium does, so the equations only count **free** charge and **free** current.

中文：电磁场只有四个基本场量，按「电／磁」成两对：\(\mathbf{E},\mathbf{D}\) 一对，\(\mathbf{B},\mathbf{H}\) 一对。\(\mathbf{E},\mathbf{B}\) 是真正对电荷、电流施力的场；\(\mathbf{D},\mathbf{H}\) 是引入介质之后为了「只数自由电荷、自由电流」而定义的辅助量。真空里没有介质，两对就合并成一对。

---

## 1. The four at a glance

| Symbol | English name | 中文名 | Unit | Definition / key relation | What it counts |
| --- | --- | --- | --- | --- | --- |
| \(\mathbf{E}\) | electric field intensity | 电场强度 | V/m (= N/C) | \(\mathbf{F}=q\mathbf{E}\)；\(\mathbf{E}=-\nabla\varphi\) | 单位正电荷受到的力 |
| \(\mathbf{D}\) | electric flux density (electric displacement) | 电位移、电通密度 | C/m² | \(\mathbf{D}=\varepsilon_0\mathbf{E}+\mathbf{P}\)；\(\mathbf{D}=\varepsilon\mathbf{E}\)（线性各向同性） | 只数**自由电荷**：\(\nabla\cdot\mathbf{D}=\rho_{\text{free}}\) |
| \(\mathbf{B}\) | magnetic flux density (magnetic induction) | 磁感应强度、磁通密度 | T = Wb/m² | \(d\mathbf{F}=I\,d\mathbf{l}\times\mathbf{B}\)；\(\Phi=\int_S\mathbf{B}\cdot d\mathbf{s}\) | 洛伦兹力与磁通；\(\nabla\cdot\mathbf{B}=0\) |
| \(\mathbf{H}\) | magnetic field intensity | 磁场强度 | A/m | \(\mathbf{H}=\dfrac{\mathbf{B}}{\mu_0}-\mathbf{M}\)；\(\mathbf{B}=\mu\mathbf{H}\)（线性各向同性） | 只数**自由电流**：\(\oint_C\mathbf{H}\cdot d\mathbf{l}=I_{\text{free}}\) |

**Naming warning / 命名坑**：英文里 \(\mathbf{B}\) 叫 *magnetic flux density*（磁通密度/磁感应强度），\(\mathbf{H}\) 反而叫 *magnetic field intensity*（磁场强度）；中文「磁感应强度」对应 B、「磁场强度」对应 H。看英文卷子时按符号认，不按 "intensity" 猜。

Compare the electric pair: \(\mathbf{E}\) 叫 electric field intensity，\(\mathbf{D}\) 叫 electric flux density — **B 和 D 都叫 flux density，E 和 H 都叫 intensity**，两对完全平行。

## 2. The electric pair: E and D

### 2.1 What E is

- Defines the force on a charge: \(\mathbf{F}=q\mathbf{E}\). This is the operational definition — if you can measure the force, you have measured E.
- Conservative in electrostatics: \(\nabla\times\mathbf{E}=0\) ⇒ \(\mathbf{E}=-\nabla\varphi\); potential difference \(U_{12}=\int_1^2\mathbf{E}\cdot d\mathbf{l}\) (V).
- Point charge: \(\mathbf{E}=\mathbf{a}_R\dfrac{q}{4\pi\varepsilon R^2}\) — depends on the medium through \(\varepsilon\).
- Time-varying: \(\nabla\times\mathbf{E}=-\partial\mathbf{B}/\partial t\) (Faraday), so E gains a rotational part from a changing B.

### 2.2 What D is, and why we need it

Put a dielectric in an electric field: molecules polarize, producing **bound (polarization) charge** \(\rho_p\). Inside the material the sources are **free charge + bound charge**:

\[
\nabla\cdot\mathbf{E}=\frac{\rho_{\text{free}}+\rho_p}{\varepsilon_0}
\]

The bound charge is hard to know directly, but polarization is described by \(\mathbf{P}\) with \(\rho_p=-\nabla\cdot\mathbf{P}\). Move it to the left:

\[
\nabla\cdot(\varepsilon_0\mathbf{E}+\mathbf{P})=\rho_{\text{free}}
\quad\Longrightarrow\quad
\nabla\cdot\mathbf{D}=\rho_{\text{free}},\qquad \mathbf{D}\equiv\varepsilon_0\mathbf{E}+\mathbf{P}
\]

- Unit: C/m² ("charge per unit area" — flux density), the number of field lines per unit area picture.
- In a **linear, isotropic** medium \(\mathbf{P}=\chi_e\varepsilon_0\mathbf{E}\), so
  \[
  \mathbf{D}=\varepsilon_0(1+\chi_e)\mathbf{E}=\varepsilon_0\varepsilon_r\mathbf{E}=\varepsilon\mathbf{E}
  \]
  with relative permittivity \(\varepsilon_r=1+\chi_e\), usually \(1\lesssim\varepsilon_r<10\) for dielectrics.
- Gauss's law is easiest in D: \(\oint_S\mathbf{D}\cdot d\mathbf{s}=Q_{\text{free}}\). **If the problem gives only free charge and high symmetry, solve for D first, then get E = D/ε.**

### 2.3 E vs D in one example

A point charge \(q\) at the centre of a dielectric sphere of radius \(a\) (whole space filled with \(\varepsilon=\varepsilon_r\varepsilon_0\)):

| Quantity | Outside / at distance \(R>a\) | Depends on medium? |
| --- | --- | --- |
| \(\mathbf{D}\) | \(\mathbf{a}_R\dfrac{q}{4\pi R^2}\) | **No** — determined by free charge alone |
| \(\mathbf{E}\) | \(\mathbf{a}_R\dfrac{q}{4\pi\varepsilon_0\varepsilon_r R^2}\) | **Yes** — divided by \(\varepsilon_r\) |
| \(\mathbf{P}\) | \(\mathbf{D}-\varepsilon_0\mathbf{E}=\left(1-\dfrac1{\varepsilon_r}\right)\mathbf{D}\) | only in the dielectric |

一句话：**D 只看自由电荷，和介质无关；E 要除以 \(\varepsilon_r\)。**

## 3. The magnetic pair: B and H

### 3.1 What B is

- Force on a moving charge: \(\mathbf{F}=q\mathbf{v}\times\mathbf{B}\); on a current element: \(d\mathbf{F}=I\,d\mathbf{l}\times\mathbf{B}\). Again the operational definition.
- Magnetic flux through a surface: \(\Phi=\int_S\mathbf{B}\cdot d\mathbf{s}\) (Wb); for a coil \(\Psi=N\Phi\) (flux linkage).
- Always solenoidal: \(\nabla\cdot\mathbf{B}=0\) (no magnetic monopole) ⇒ \(\mathbf{B}=\nabla\times\mathbf{A}\).
- Point charge moving: \(\mathbf{B}=\dfrac{\mu_0}{4\pi}\dfrac{q\mathbf{v}\times\mathbf{a}_R}{R^2}\) (Biot–Savart); it depends on \(\mu\), not on \(\varepsilon\).

### 3.2 What H is, and why we need it

In a magnetic material, atomic currents magnetize it: magnetization \(\mathbf{M}\) (A/m) creates bound currents \(\mathbf{J}_m=\nabla\times\mathbf{M}\), \(\mathbf{J}_{ms}=\mathbf{M}\times\mathbf{a}_n\). Ampere's law counts total current (free + bound):

\[
\frac{1}{\mu_0}\nabla\times\mathbf{B}=\mathbf{J}_{\text{free}}+\mathbf{J}_m
=\mathbf{J}_{\text{free}}+\nabla\times\mathbf{M}
\quad\Longrightarrow\quad
\nabla\times\left(\frac{\mathbf{B}}{\mu_0}-\mathbf{M}\right)=\mathbf{J}_{\text{free}}
\]

so define

\[
\mathbf{H}\equiv\frac{\mathbf{B}}{\mu_0}-\mathbf{M},\qquad
\nabla\times\mathbf{H}=\mathbf{J}_{\text{free}},\qquad
\oint_C\mathbf{H}\cdot d\mathbf{l}=I_{\text{free}}
\]

- Unit: A/m ("current per unit length" — from \(\oint\mathbf{H}\cdot d\mathbf{l}=I\)).
- In a **linear, isotropic** medium \(\mathbf{M}=\chi_m\mathbf{H}\), so
  \[
  \mathbf{B}=\mu_0(\mathbf{H}+\mathbf{M})=\mu_0(1+\chi_m)\mathbf{H}=\mu_0\mu_r\mathbf{H}=\mu\mathbf{H}
  \]
  with \(\mu_r=1+\chi_m\): diamagnetic \(\chi_m<0\) (\(\mu_r\approx1\)), paramagnetic \(\chi_m>0\) small, ferromagnetic \(\mu_r\gg1\) and nonlinear.
- Ampere's law is easiest in H: use symmetry to get **H**, then **B = μH**. In free space \(\mu_r=1\) so numerically \(\mathbf{B}=\mu_0\mathbf{H}\).

### 3.3 What changes between free space and a medium

| | Free space | Linear medium |
| --- | --- | --- |
| Electric | \(\mathbf{D}=\varepsilon_0\mathbf{E}\) | \(\mathbf{D}=\varepsilon_0\varepsilon_r\mathbf{E}\) |
| Magnetic | \(\mathbf{B}=\mu_0\mathbf{H}\) | \(\mathbf{B}=\mu_0\mu_r\mathbf{H}\) |
| What "source" means | \(\rho,\mathbf{J}\) are total (no bound charge/current) | \(\rho_{\text{free}},\mathbf{J}_{\text{free}}\) only |

So the sentence "in free space, replace \(\mathbf{D}\to\varepsilon_0\mathbf{E}\), \(\mathbf{H}\to\mathbf{B}/\mu_0\)" is just **setting \(\varepsilon_r=\mu_r=1\)**.

## 4. Side by side: the whole family

| 量 | 类别 | 符号 | 单位 | 方程里的角色 | 介质里怎么变 |
| --- | --- | --- | --- | --- | --- |
| 电荷密度 | source | \(\rho\) | C/m³ | \(\nabla\cdot\mathbf{D}=\rho_{\text{free}}\) 的源 | 分自由/束缚 |
| 电流密度 | source | \(\mathbf{J}\) | A/m² | \(\nabla\times\mathbf{H}=\mathbf{J}_{\text{free}}+\partial\mathbf{D}/\partial t\) 的源 | 分自由/束缚（束缚即磁化电流） |
| 电场强度 | field | \(\mathbf{E}\) | V/m | \(\mathbf{F}=q\mathbf{E}\)；\(\nabla\times\mathbf{E}=-\partial\mathbf{B}/\partial t\) | \(\mathbf{E}=\mathbf{D}/\varepsilon\)，被削弱 \(\varepsilon_r\) 倍 |
| 电通密度 | field | \(\mathbf{D}\) | C/m² | \(\nabla\cdot\mathbf{D}=\rho_{\text{free}}\) | 只由自由电荷决定 |
| 磁感应强度 | field | \(\mathbf{B}\) | T | \(\nabla\cdot\mathbf{B}=0\)；\(\mathbf{F}=q\mathbf{v}\times\mathbf{B}\) | \(\mathbf{B}=\mu\mathbf{H}\)，被增强 \(\mu_r\) 倍 |
| 磁场强度 | field | \(\mathbf{H}\) | A/m | \(\nabla\times\mathbf{H}=\mathbf{J}_{\text{free}}+\partial\mathbf{D}/\partial t\) | 只由自由电流决定 |

## 5. Four traps (易错点)

1. **Which one is "force" and which is "flux"?** \(\mathbf{E}\) and \(\mathbf{B}\) are force fields (appear in \(\mathbf{F}=q\mathbf{E}\) and \(q\mathbf{v}\times\mathbf{B}\)); \(\mathbf{D}\) and \(\mathbf{H}\) are flux-density / auxiliary fields (appear in Gauss's law and Ampere's law in the simplest form).
2. **In a medium, Gauss's law with \(\mathbf{E}\) is wrong if you forget bound charge**: use \(\nabla\cdot\mathbf{D}=\rho_{\text{free}}\) (or \(\nabla\cdot\mathbf{E}=(\rho_{\text{free}}+\rho_p)/\varepsilon_0\)).
3. **\(\mathbf{D}\) and \(\mathbf{E}\) are not always parallel**: in anisotropic crystals \(\varepsilon\) is a tensor; this course only uses linear isotropic media where \(\mathbf{D}=\varepsilon\mathbf{E}\) with a scalar \(\varepsilon_r\).
4. **Units tell you who is who**: \(\mathbf{E}\sim\) V/m, \(\mathbf{D}\sim\) C/m², \(\mathbf{B}\sim\) T, \(\mathbf{H}\sim\) A/m. If an equation has mismatched units, you picked the wrong vector.

## 6. Answer sentences for the exam

- "The electric field intensity \(\mathbf{E}\) is defined as the force per unit charge, \(\mathbf{E}=\mathbf{F}/q\), and its unit is V/m."
- "The electric flux density is defined as \(\mathbf{D}=\varepsilon_0\mathbf{E}+\mathbf{P}\); in a linear isotropic medium \(\mathbf{D}=\varepsilon\mathbf{E}\), and its unit is C/m²."
- "The magnetic flux density \(\mathbf{B}\) is related to the magnetic field intensity \(\mathbf{H}\) by \(\mathbf{B}=\mu\mathbf{H}\) in a linear isotropic medium, and \(\nabla\cdot\mathbf{B}=0\) shows that there are no magnetic monopoles."
- "In a homogeneous linear isotropic medium \(\mathbf{D}\) depends only on the free charge, while \(\mathbf{E}=\mathbf{D}/\varepsilon\) is reduced by the factor \(\varepsilon_r\)."

## 7. Self-check

1. A point charge \(q=2\ \text{nC}\) is at the centre of a dielectric sphere with \(\varepsilon_r=4\). Find \(\mathbf{D}\) and \(\mathbf{E}\) at \(R=0.5\ \text{m}\). Answer: \(D=\dfrac{2\times10^{-9}}{4\pi(0.5)^2}=6.37\times10^{-10}\ \text{C/m}^2\) (same as in vacuum); \(E=D/(4\varepsilon_0)=17.97\ \text{V/m}\).
2. A long solenoid has \(n=1000\) turns/m and carries \(I=2\ \text{A}\) in air. Find H inside. Answer: \(H=nI=2000\ \text{A/m}\), \(B=\mu_0H=2.51\ \text{mT}\).
3. Fill the blank: in free space \(\mathbf{D}=\) ___ and \(\mathbf{H}=\) ___. Answer: \(\varepsilon_0\mathbf{E}\); \(\mathbf{B}/\mu_0\).

## Related

- [[真空的常数：ε0、μ0、c 与 η0]] —— 真空中 \(\mathbf{D}=\varepsilon_0\mathbf{E}\)、\(\mathbf{B}=\mu_0\mathbf{H}\) 里的两个常数是什么、怎么互相推出 \(c\) 和 \(\eta_0\)
- [[麦克斯韦方程组：四个方程、两对关系]] —— 这四个场量组成的四个方程、散度/旋度与源量 \(\rho,\mathbf{J}\) 的关系
- [[电磁场与电磁波大纲]] —— 各章中四个场量分别在第几章登场（E 在 CH3，D 在 CH3，B 在 CH6，H 在 CH6）以及用到的公式