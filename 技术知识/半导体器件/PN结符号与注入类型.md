# PN Junction Notation and Injection Types（PN结符号与注入类型）

## 1. The superscript “+” means heavily doped

The superscript “+” in \(p^+\) or \(n^+\) means **heavily doped**. It does **not** mean a positive terminal or forward bias.

**中文提示：** 上标“+”只表示重掺杂，不是接正极。

| Notation | Meaning |
|---|---|
| P | p-type region, ordinary doping |
| N | n-type region, ordinary doping |
| P⁺ | heavily doped p-type region |
| N⁺ | heavily doped n-type region |
| PN | a p–n junction, general term |
| P⁺N | p-side heavily doped, n-side more lightly doped |
| PN⁺ | n-side heavily doped, p-side more lightly doped |
| P⁺N⁺ | both sides heavily doped |

Two expressions must be kept separate:

- **\(p^+\)**: a heavily doped p-type region;
- **“P connected to the positive terminal”**: forward bias, i.e. the p-region is connected to the positive terminal of the supply.

## 2. Junction notation and injection

### 2.1 P⁺N junction

- p-side heavily doped, n-side ordinary or lightly doped;
- strongly asymmetric junction;
- under forward bias, holes from the p⁺ region are injected into the n-region;
- electron injection from the n-region into the p⁺ region is negligible;
- called **single-sided injection** (or **one-sided injection**);
- dominant injected carriers: **holes**.

### 2.2 PN⁺ junction

- n-side heavily doped, p-side ordinary or lightly doped;
- also a strongly asymmetric junction;
- under forward bias, electrons from the n⁺ region are injected into the p-region;
- hole injection from the p-region is negligible;
- also called **single-sided injection**;
- dominant injected carriers: **electrons**;
- it is the left–right mirror image of a P⁺N junction.

### 2.3 Ordinary PN junction

- If both sides have comparable doping, both sides inject noticeably;
- this is called **double-sided injection** (or **two-sided injection**);
- if the doping concentrations differ greatly, it can also show single-sided injection;
- “PN” is only a general name; whether the injection is single-sided depends on the **doping ratio**.

### 2.4 A single P or N region

A single p-type or n-type region is not a junction, so it makes no sense to speak of injection in it.

### 2.5 P⁺N⁺ junction

- both sides are heavily doped;
- it is not necessarily single-sided injection; it depends on which side is heavier;
- the depletion layer is extremely thin, so tunneling can occur;
- often discussed in tunnel diodes, Zener diodes, and ohmic contacts.

**中文提示：** 是否单边注入看“掺杂比”，不是只看字母；P⁺N 注空穴，PN⁺ 注电子。

## 3. Minority injection, majority injection, single-sided injection, high-level injection

| Term | Meaning |
|---|---|
| Minority-carrier injection | Majority carriers cross the forward-biased junction and become minority carriers in the neutral region on the other side. |
| “Majority-carrier injection” | Not a standard independent category. From the source side the carrier is a majority carrier; from the receiving side it is a minority carrier. |
| Single-sided injection | Injection comes mainly from one side because of asymmetric doping. |
| Double-sided injection | Both sides have comparable doping and both inject significantly. |
| Low-level injection | The injected minority concentration is much smaller than the majority concentration, so the majority plateau is almost unchanged. |
| High-level injection | The injected carrier concentration is comparable to the majority concentration; conductivity modulation occurs. |

Useful English sentence:

> Majority carriers are injected across the junction and become excess minority carriers in the neutral region on the other side.

**中文提示：** single-sided injection 说的是“只主要从一边注入”；并不等于“少子注入”，也不等于“小注入”。

## 4. Exam sentences

- The “+” superscript denotes heavy doping, not positive polarity.
- In a p⁺n junction, the p-side is heavily doped while the n-side is more lightly doped, so under forward bias the injection is essentially single-sided.
- In a p⁺n junction, holes are injected from the p⁺ region into the n-region, while electron injection from the n-region is negligible.
- In a pn⁺ junction, electrons are injected from the n⁺ region into the p-region.
- For a nearly symmetric pn junction, both sides inject significantly, which is called double-sided injection.
- “P connected to the positive terminal” refers to forward bias, not to the “+” superscript in p⁺.

## Related notes

- [[两边同时掺杂变重]]
- [[单边掺杂变重]]
- [[PN结正偏与反偏]]
- [[能带图：平衡与非平衡]]