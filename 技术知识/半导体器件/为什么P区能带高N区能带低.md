# Why the P-side Bands Lie Higher than the N-side（为什么P区能带高、N区能带低）

## 1. What “higher” and “lower” mean

The vertical axis of an energy band diagram is **electron energy**, not electrostatic potential.

- Higher bands mean higher electron energy;
- “The p-side bands are higher” means that, in equilibrium, \(E_c\) and \(E_v\) on the p-side lie above those on the n-side;
- The total band bending equals the built-in potential energy:

$$
\Delta E=qV_{bi}
$$

**中文提示：** 能带图纵轴是电子能量，不是电势；“能带高”指的是电子能量高。

## 2. Direct viewpoint: the Fermi level must be flat

In thermal equilibrium, the whole junction has **one Fermi level \(E_F\)**, and it must be horizontal.

Doping determines where \(E_F\) sits relative to the bands:

- **p-type:** many holes, so \(E_F\) lies close to \(E_v\);
- **n-type:** many electrons, so \(E_F\) lies close to \(E_c\).

To keep the same \(E_F\) flat while satisfying both conditions:

- the p-side \(E_c\) and \(E_v\) must be shifted upward;
- the n-side bands must be lower.

Therefore, across the junction the bands bend downward from the p-side to the n-side: **p-side high, n-side low**.

**中文提示：** 一条费米能级要同时“在 P 区靠近价带、在 N 区靠近导带”，只能把 P 区能带整体抬高、N 区压低。

## 3. Physical origin: charge transfer and built-in field

1. Electrons are abundant in the n-region and holes in the p-region. After contact, electrons diffuse from n to p and holes diffuse from p to n;
2. Diffusion leaves behind immobile ionized impurities:
   - on the n-side near the junction: **positive donor ions**;
   - on the p-side near the junction: **negative acceptor ions**;
3. Thus a space-charge region forms: **n-side positive, p-side negative**;
4. It produces a built-in electric field pointing from the n-region to the p-region;
5. The electric field points from high potential to low potential, so

$$
\varphi_N>\varphi_P
$$

6. The electron potential energy is

$$
U=-q\varphi
$$

Since the n-region has higher electrostatic potential, electrons there have **lower potential energy**; the p-region has lower potential, so electrons there have **higher potential energy**.

The band edges follow electron energy:

$$
E_c(x)=E_{c0}-q\varphi(x)
$$

$$
E_v(x)=E_{v0}-q\varphi(x)
$$

Therefore the p-side \(E_c\) and \(E_v\) lie above those on the n-side by

$$
E_{c,P}-E_{c,N}=qV_{bi}
$$

**中文提示：** 电子能带高 ≠ 电势高；对电子来说，能带高对应电势低。

## 4. One-line causal chain

**Electrons diffuse from n to p → positive donors are left on the n-side and negative acceptors on the p-side → the built-in electric field points from n to p → the n-side has higher electrostatic potential but lower electron energy → the p-side bands are higher.**

English sentence:

*Electrons diffuse from n to p, leaving positive donor ions on the n-side and negative acceptor ions on the p-side. The resulting built-in electric field points from n to p, making the electrostatic potential higher on the n-side. Since electron energy is \(-q\varphi\), the bands on the p-side lie higher than those on the n-side.*

## 5. What about holes?

Hole energy behaves oppositely to electron energy:

- on the electron band diagram, the p-side \(E_v\) is higher, which corresponds to **lower hole energy**;
- holes tend to stay in the p-region, where their energy is lower;
- the built-in field pushes holes back toward the p-region, opposite to hole diffusion, until balance is reached.

Keywords: **holes move to lower hole energy**, **hole diffusion is balanced by drift**.

## 6. Common pitfalls

- **High bands ≠ high electrostatic potential**; for electrons, high bands mean low potential;
- The **p-side of the depletion region carries negative charge**; the n-side carries positive charge;
- **Band bending direction:** downward from p to n;
- **Built-in field direction:** from n to p;
- **Fermi level:** flat in equilibrium; it is \(E_c\) and \(E_v\) that bend;
- Under forward bias, the applied voltage weakens the built-in field and reduces the bending to \(q(V_{bi}-V)\).

**中文提示：** 耗尽层 P 侧是负的受主离子，N 侧是正的施主离子，不要记反。

## 7. Exam sentences

- The vertical axis of an energy band diagram represents electron energy, not electrostatic potential.
- In thermal equilibrium, the Fermi level is constant throughout the junction and lies close to the valence band on the p-side and close to the conduction band on the n-side.
- Because electrons diffuse from the n-region to the p-region, positive donor ions are left on the n-side and negative acceptor ions on the p-side.
- The built-in electric field points from the n-region to the p-region, so the electrostatic potential is higher on the n-side.
- Since the electron potential energy is \(-q\varphi\), the conduction and valence band edges on the p-side are higher than those on the n-side by \(qV_{bi}\).
- The energy bands bend downward from the p-side to the n-side.

## Related notes

- [[能带坡与浓度差：漂移和扩散为何抵消]] —— 电子与空穴的漂移、扩散方向及动态平衡
- [[内建电势Vbi]] —— What Vbi is and where it comes from
- [[能带图：平衡与非平衡]]
- [[非平衡状态下的能带]]
- [[PN结的形成]]
- [[PN结]]