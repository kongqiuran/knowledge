# 为什么 P 区能带高、N 区能带低 / Why the P-side Bands Lie Higher than the N-side

> 英文关键词：**energy band diagram**, **electron energy**, **conduction band edge E<sub>c</sub>**, **valence band edge E<sub>v</sub>**, **Fermi level E<sub>F</sub>**, **built-in potential V<sub>bi</sub>**, **space-charge region**, **built-in electric field**.

## 一、先说清楚“高”和“低”指什么 / What “higher” and “lower” mean

能带图的纵轴是**电子能量 / electron energy**，不是静电势。

- 图上能带越高，表示电子的能量越高；
- “P 区能带高、N 区能带低”指的是：平衡时 P 区的 E<sub>c</sub> 和 E<sub>v</sub> 在图上位于 N 区之上；
- 能带弯曲的总高度就是内建电势对应的能量：

$$
\Delta E = qV_{bi}
$$

## 二、最直接的理解：一条费米能级必须拉平 / Flat Fermi level viewpoint

热平衡时，整个 PN 结只有**一个费米能级 E<sub>F</sub>**，而且它必须是一条水平线。

但两边掺杂决定的费米能级位置不同：

- **P 型**：空穴多，费米能级靠近价带顶 E<sub>v</sub>；
- **N 型**：电子多，费米能级靠近导带底 E<sub>c</sub>。

现在要求同一个 E<sub>F</sub> 同时满足：

- 在 P 区靠近 E<sub>v</sub>；
- 在 N 区靠近 E<sub>c</sub>。

唯一的办法就是：**把 P 区的 E<sub>c</sub>、E<sub>v</sub> 整体抬高，N 区的能带放低**，这样中间结区发生向下弯曲。于是一眼看过去就是 P 区高、N 区低。

## 三、根本原因：电荷转移和内建电场 / Charge transfer and built-in field

步骤可以这样想：

1. N 区电子很多，P 区空穴很多，两边接触后，电子从 N 区向 P 区扩散，空穴从 P 区向 N 区扩散；
2. 扩散走后留下不能移动的电离杂质：
   - N 侧靠近结区留下带正电的施主离子；
   - P 侧靠近结区留下带负电的受主离子；
3. 所以耗尽层里形成空间电荷区：**N 侧带正电，P 侧带负电**；
4. 这个电荷分布产生内建电场，方向从 N 区指向 P 区；
5. 电场方向从高电势指向低电势，因此：

$$
\varphi_N>\varphi_P
$$

6. 电子的电势能是：

$$
U=-q\varphi
$$

N 区电势高，所以电子的电势能低；P 区电势低，所以电子的电势能高。

能带边就是电子的能量，因此：

$$
E_c(x)=E_{c0}-q\varphi(x)
$$

$$
E_v(x)=E_{v0}-q\varphi(x)
$$

所以 P 区的 E<sub>c</sub>、E<sub>v</sub> 比 N 区高，高度差为：

$$
E_{c,P}-E_{c,N}=qV_{bi}
$$

## 四、一句话因果链 / One-line causal chain

**电子从 N 扩散到 P → N 侧留下正电荷、P 侧留下负电荷 → 内建电场由 N 指向 P → N 区电势高、电子能量低 → P 区能带高、N 区能带低。**

英文表达：

*Electrons diffuse from n to p, leaving positive donor ions on the n-side and negative acceptor ions on the p-side. The resulting built-in electric field points from n to p, making the electrostatic potential higher on the n-side. Since electron energy is −qφ, the bands on the p-side lie higher than on the n-side.*

## 五、空穴怎么看 / What about holes

空穴的能量与电子相反，大致可以理解为：

- 电子能带图上 P 区 E<sub>v</sub> 高，对应**空穴能量低**；
- 空穴倾向于待在能量更低的 P 区；
- 内建电场把空穴往 P 区推，与扩散方向相反，最终达到平衡。

关键词：**holes move to lower hole energy**, **hole diffusion is balanced by drift**.

## 六、容易记反的地方 / Common pitfalls

- **能带高 ≠ 电势高**：对电子来说正好相反，能带高表示电势低；
- **P 区在耗尽层里带负电**，不是带正电；带正电的是 N 侧耗尽层；
- **能带弯曲方向**：从 P 到 N 能带向下弯；
- **内建电场方向**：从 N 指向 P；
- **费米能级**：平衡时 EF 平直，不是弯的；弯的是 E<sub>c</sub>、E<sub>v</sub>；
- **正偏时**：外加电压削弱内建电场，能带弯曲减小到 q(V<sub>bi</sub> − V)，但不会改变“P 高 N 低”的平衡结构本身。

## 七、英文答题句式 / Exam sentences

- The vertical axis of an energy band diagram represents electron energy, not electrostatic potential.
- In thermal equilibrium, the Fermi level is constant throughout the junction and lies close to the valence band on the p-side and close to the conduction band on the n-side.
- Because electrons diffuse from the n-region to the p-region, positive donor ions are left on the n-side and negative acceptor ions on the p-side.
- The built-in electric field points from the n-region to the p-region, so the electrostatic potential is higher on the n-side.
- Since the electron potential energy is −qφ, the conduction and valence band edges on the p-side are higher than those on the n-side by qV<sub>bi</sub>.
- The energy bands bend downward from the p-side to the n-side.

## 相关笔记 / Related notes

- [[能带图：平衡与非平衡]]
- [[非平衡状态下的能带]]
- [[PN结的形成]]
- [[PN结]]