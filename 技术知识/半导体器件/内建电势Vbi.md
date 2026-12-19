# Built-in Potential Vbi（什么是内建电势）

## 1. What \(V_{bi}\) is

\(V_{bi}\) is the **built-in potential** (also called **built-in voltage** or **contact potential**) of a PN junction in thermal equilibrium.

It is the electrostatic potential difference between the neutral n-region and the neutral p-region:

$$
V_{bi}=\varphi_N-\varphi_P>0
$$

**中文：** 内建电势就是平衡 PN 结两边中性区的电势差，N 区电势比 P 区高。

Corresponding energy:

$$
qV_{bi}=\text{total band bending}
$$

So in an energy band diagram, the total bending of \(E_c\) and \(E_v\) across the junction is \(qV_{bi}\).

Typical value for a silicon PN junction at room temperature: about \(0.6\text{–}0.9\ \text{V}\).

## 2. Where \(V_{bi}\) comes from

### 2.1 Physical picture

1. Before contact, the isolated p-region and n-region have different Fermi levels;
2. After contact, electrons diffuse from n to p and holes diffuse from p to n;
3. The diffusion leaves behind ionized impurities:
   - positive donor ions on the n-side;
   - negative acceptor ions on the p-side;
4. A space-charge region and a built-in electric field form, pointing from n to p;
5. The built-in field drives drift currents opposite to diffusion;
6. When drift exactly balances diffusion, thermal equilibrium is reached, no net current flows, and the built-in potential reaches \(V_{bi}\).

**中文：** 扩散留下空间电荷 → 建立内建电场 → 漂移抵消扩散 → 达到平衡，形成稳定的电势差 \(V_{bi}\)。

## 3. Derivation from the flat Fermi level

In thermal equilibrium, the Fermi level is constant throughout the junction.

For a non-degenerate semiconductor, the carrier concentrations are related to the Fermi level by

$$
n=N_c e^{-(E_c-E_F)/kT}
$$

$$
p=N_v e^{-(E_F-E_v)/kT}
$$

Using the intrinsic level \(E_i\):

$$
n=n_i e^{(E_F-E_i)/kT}
$$

$$
p=n_i e^{(E_i-E_F)/kT}
$$

Far inside the neutral n-region:

$$
n_{n0}\approx N_D
$$

$$
E_F-E_{i,n}=kT\ln\frac{N_D}{n_i}
$$

Far inside the neutral p-region:

$$
p_{p0}\approx N_A
$$

$$
E_{i,p}-E_F=kT\ln\frac{N_A}{n_i}
$$

Because \(E_F\) is flat, the total shift of \(E_i\) across the junction is the sum:

$$
qV_{bi}=(E_F-E_{i,n})+(E_{i,p}-E_F)
$$

$$
qV_{bi}=kT\ln\frac{N_D}{n_i}+kT\ln\frac{N_A}{n_i}
$$

Therefore:

$$
V_{bi}=\frac{kT}{q}\ln\frac{N_AN_D}{n_i^2}
$$

**中文：** 平衡时费米能级拉平；P 区与 N 区费米能级相对本征能级的位置差相加，就得到能带总弯曲 \(qV_{bi}\)。

## 4. Alternative derivation: drift–diffusion balance

At equilibrium, the net hole current is zero:

$$
J_p=q\mu_p p E-qD_p\frac{dp}{dx}=0
$$

Using the Einstein relation:

$$
\frac{D_p}{\mu_p}=\frac{kT}{q}
$$

we get

$$
E=\frac{kT}{q}\frac{1}{p}\frac{dp}{dx}
$$

Integrating across the depletion region from the p-side to the n-side gives the magnitude:

$$
V_{bi}=\frac{kT}{q}\ln\frac{p_{p0}}{p_{n0}}
$$

Similarly, for electrons:

$$
V_{bi}=\frac{kT}{q}\ln\frac{n_{n0}}{n_{p0}}
$$

Using

$$
p_{p0}\approx N_A,\qquad n_{n0}\approx N_D,
$$

$$
p_{n0}\approx\frac{n_i^2}{N_D},\qquad
n_{p0}\approx\frac{n_i^2}{N_A},
$$

both expressions reduce to

$$
V_{bi}=\frac{kT}{q}\ln\frac{N_AN_D}{n_i^2}
$$

**中文：** 平衡时扩散电流和漂移电流严格抵消；用爱因斯坦关系积分，也能得到同一个 \(V_{bi}\) 公式。

## 5. What \(V_{bi}\) depends on

- **Doping:** \(V_{bi}\) increases logarithmically with \(N_AN_D\); heavier doping gives a slightly larger \(V_{bi}\);
- **Temperature:** \(n_i\) increases strongly with temperature, so \(V_{bi}\) **decreases** as temperature rises;
- **Material:** different bandgaps give different \(n_i\), so different \(V_{bi}\);
- **Applied bias:** \(V_{bi}\) itself is an equilibrium quantity; under bias, the diffusion barrier becomes \(V_{bi}-V\) (forward) or \(V_{bi}+V_R\) (reverse).

**中文：** \(V_{bi}\) 随掺杂对数增加、随温度升高而下降；加正偏后势垒是 \(V_{bi}-V\)。

## 6. Why it cannot be measured directly with a voltmeter

If you connect a voltmeter to the two ends of an isolated PN junction, the metal–semiconductor contacts also develop contact potentials. These contact potentials cancel the junction's built-in potential in the closed measurement loop, so an ordinary voltmeter reads about zero.

\(V_{bi}\) is an internal equilibrium potential difference, not a battery voltage that can directly drive an external load.

**中文：** 用电压表测两端通常读不到 \(V_{bi}\)，因为金属接触也会产生接触电势并相互抵消。

## 7. Common pitfalls

- \(V_{bi}\) is the **electrostatic potential difference**, not the energy band bending itself; the energy band bending is \(qV_{bi}\);
- The n-region has the **higher** electrostatic potential, while the p-region has the **higher electron energy**;
- \(V_{bi}\) is a magnitude; the p-side is lower in potential than the n-side;
- \(V_{bi}\) is not a constant applied voltage and cannot supply arbitrary power to a load.

## 8. Exam sentences

- The built-in potential \(V_{bi}\) is the electrostatic potential difference between the neutral n-region and the neutral p-region in thermal equilibrium.
- The energy band bending across the junction equals \(qV_{bi}\).
- In equilibrium, the constant Fermi level gives \(V_{bi}=\dfrac{kT}{q}\ln\dfrac{N_AN_D}{n_i^2}\).
- Equivalently, \(V_{bi}=\dfrac{kT}{q}\ln\dfrac{p_{p0}}{p_{n0}}=\dfrac{kT}{q}\ln\dfrac{n_{n0}}{n_{p0}}\).
- The built-in field balances diffusion so that the net current is zero.
- \(V_{bi}\) increases logarithmically with doping and decreases with increasing temperature.

## Related notes

- [[能带图：平衡与非平衡]]
- [[为什么P区能带高N区能带低]]
- [[PN结的形成]]
- [[PN结]]
- [[非平衡状态下的能带]]