# UCS751: Modeling and Simulation — Assignment 2 Solutions

**Student Name:** BIPASHA SHARMA  
**Roll Number:** 102303388

---

## Question 1: (M, N) Periodic Review Inventory System

M = 12, N = 4 days, start with 12 units, lost sales. Review days: 4, 8, 12. Order quantity = M − ending inventory on the review day. An order placed at the end of day d with lead time L arrives at the start of day d + L + 1.

**Assumptions (stated clearly):**
1. No order is outstanding at any review point (the day-4 order arrives on day 6, the day-8 order on day 11), so inventory position = on-hand stock and the order quantity is M − ending inventory.
2. Holding cost is charged on each day's ending inventory.
3. **Day-12 order, ordering cost:** the order is *placed* at the end of day 12, which is inside the 12-day period, so its ₹120 **is included** in the ordering cost.
4. **Day-12 order, arrival:** with L = 0 it arrives at the beginning of day 12 + 0 + 1 = **day 13**, which is **outside** the simulation period. It therefore has no effect on any inventory, demand, holding or shortage figure.

**Why this is reasonable:** the cost of an order is incurred when it is placed (a review decision made within the period), while stock only helps when it arrives. The question asks for the cost of the 12 days and says to simulate three review cycles, and the third cycle ends with a review on day 12. Counting that review's order keeps all three cycles consistent. Its arrival after day 12 cannot change anything inside the period.

### (a) Simulation table

| Day | Order Received | Beginning Inv. | Demand | Ending Inv. | Lost Sales | Order Placed (Qty, L) | Arrives |
|---|---|---|---|---|---|---|---|
| 1  | 0  | 12 | 4 | 8 | 0 | — | — |
| 2  | 0  | 8  | 2 | 6 | 0 | — | — |
| 3  | 0  | 6  | 3 | 3 | 0 | — | — |
| 4  | 0  | 3  | 2 | 1 | 0 | 11 units, L = 1 | Day 6 |
| 5  | 0  | 1  | 3 | 0 | 2 | — | — |
| 6  | 11 | 11 | 4 | 7 | 0 | — | — |
| 7  | 0  | 7  | 1 | 6 | 0 | — | — |
| 8  | 0  | 6  | 2 | 4 | 0 | 8 units, L = 2 | Day 11 |
| 9  | 0  | 4  | 5 | 0 | 1 | — | — |
| 10 | 0  | 0  | 3 | 0 | 3 | — | — |
| 11 | 8  | 8  | 2 | 6 | 0 | — | — |
| 12 | 0  | 6  | 1 | 5 | 0 | 7 units, L = 0 | Day 13 |

### (b) Measures

- Sum of ending inventories = 8 + 6 + 3 + 1 + 0 + 7 + 6 + 4 + 0 + 0 + 6 + 5 = **46**
- **Average ending inventory** = 46 / 12 = **3.83 units/day**
- Total demand = 4+2+3+2+3+4+1+2+5+3+2+1 = **32**; total lost = 2 + 1 + 3 = **6**
- **Service level** = (32 − 6) / 32 = 26 / 32 = **0.8125 (81.25%)**

**Cost:**

| Component | Calculation | Cost |
|---|---|---|
| Ordering | 3 orders × ₹120 | ₹360 |
| Holding | 46 unit-days × ₹3 | ₹138 |
| Shortage | 6 units × ₹25 | ₹150 |
| **Total** | | **₹648** |

**Adopted assumption (consistent with the table above):** 3 orders were placed (days 4, 8 and 12), so ordering cost = 3 × ₹120 = ₹360 and the total is **₹648**.

*Alternative reading:* if your professor wants only orders that arrive within the 12 days, the day-12 order is dropped, ordering cost = 2 × ₹120 = ₹240 and the total becomes ₹528. Holding and shortage costs do not change, because the day-12 order arrives on day 13.

### (c) Disadvantages vs inherent limitations of simulation

**Disadvantages** are practical drawbacks. They depend on how the study is done and can be reduced with more time, money, skill or better tools.
- Building and validating a model is expensive and time-consuming.
- Needs specialised skill and good input data.
- Output is random, so it is easy to misread a single run; it needs proper statistical analysis.
- Detailed animation and output can give a false sense of accuracy.

**Inherent limitations** come from the nature of the method itself and remain whatever the effort.
- It only **evaluates** the scenarios we try (what-if); it does not give an optimal solution by itself.
- Results are statistical **estimates** with sampling error, not exact answers.
- Results are only as good as the model assumptions and input distributions (garbage in, garbage out).
- A model can never be proven fully valid; it is only an abstraction of the real system.

---

## Question 2: Testing a Pseudo-Random Number Generator

Data (N = 20): 0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82, 0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28

### (a) Chi-square uniformity test

- **H₀:** the numbers are Uniform(0, 1). **H₁:** they are not.
- Expected count per interval Eᵢ = N/n = 20/4 = 5.

| Interval | Numbers | Oᵢ | Eᵢ | (Oᵢ − Eᵢ)²/Eᵢ |
|---|---|---|---|---|
| [0.00, 0.25) | 0.23, 0.14, 0.19 | 3 | 5 | 4/5 = 0.8 |
| [0.25, 0.50) | 0.32, 0.45, 0.38, 0.42, 0.28 | 5 | 5 | 0 |
| [0.50, 0.75) | 0.58, 0.74, 0.61, 0.67, 0.50, 0.71, 0.63 | 7 | 5 | 4/5 = 0.8 |
| [0.75, 1.00] | 0.89, 0.82, 0.91, 0.85, 0.77 | 5 | 5 | 0 |
| **Total** | | 20 | 20 | **χ²₀ = 1.6** |

χ²₀ = 1.6 < χ²(0.05, 3) = 7.815 → **fail to reject H₀**. No evidence against uniformity.

### (b) Runs up and down test

Compare each number with the previous one (19 signs):

| Pair | + / − | Pair | + / − |
|---|---|---|---|
| 0.32→0.58 | + | 0.91→0.50 | − |
| 0.58→0.74 | + | 0.50→0.38 | − |
| 0.74→0.89 | + | 0.38→0.71 | + |
| 0.89→0.45 | − | 0.71→0.85 | + |
| 0.45→0.61 | + | 0.85→0.42 | − |
| 0.61→0.23 | − | 0.42→0.19 | − |
| 0.23→0.14 | − | 0.19→0.63 | + |
| 0.14→0.67 | + | 0.63→0.77 | + |
| 0.67→0.82 | + | 0.77→0.28 | − |
| 0.82→0.91 | + | | |

Sequence: `+ + + − + − − + + + − − + + − − + + −`

Runs: (+++) (−) (+) (−−) (+++) (−−) (++) (−−) (++) (−) → **a = 10**

- **H₀:** the numbers are independent.
- μₐ = (2N − 1)/3 = 39/3 = **13**
- σₐ² = (16N − 29)/90 = (320 − 29)/90 = 291/90 = 3.2333, σₐ = 1.798
- **Z₀ = (a − μₐ)/σₐ = (10 − 13)/1.798 = −1.668**

|Z₀| = 1.668 < 1.96 → **fail to reject H₀**. No evidence of dependence (though the value is fairly close to the limit).

### (c) Failing to reject H₀ is not proof of randomness

- A hypothesis test can only find evidence **against** H₀. "Fail to reject" means "not enough evidence", not "H₀ is true". (Absence of evidence is not evidence of absence.)
- With N = 20 the tests have **low power**, so many non-random patterns would pass.
- Each test checks only one property (uniformity or up/down independence). A generator can pass both and still fail others (e.g. correlation in higher dimensions, short period). Also, the generator is deterministic, so it is *pseudo*-random by design.

**MT19937 advantage over classical LCGs:** a very long period of 2¹⁹⁹³⁷ − 1 (LCGs with m = 2³¹ have period at most about 2 billion) and good equidistribution in up to 623 dimensions, so it avoids the planar structure seen in LCGs such as RANDU.

---

## Question 3: Non-Uniform Variates

U = {0.25, 0.60, 0.45, 0.72, 0.90, 0.55}

### (a) Box–Muller

Z₁ = √(−2 ln U₁) · cos(2πU₂),  Z₂ = √(−2 ln U₁) · sin(2πU₂)

- U₁ = 0.25: −2 ln(0.25) = 2.7726, so R = √2.7726 = 1.6651
- U₂ = 0.60: angle = 2π(0.6) = 3.7699 rad = 216°. cos 216° = −0.8090, sin 216° = −0.5878
- **Z₁ = 1.6651 × (−0.8090) = −1.3471**
- **Z₂ = 1.6651 × (−0.5878) = −0.9787**

Scaling to N(μ = 50, σ² = 64), so σ = 8: X = μ + σZ
- **X₁ = 50 + 8(−1.3471) = 39.22**
- **X₂ = 50 + 8(−0.9787) = 42.17**

### (b) Poisson (α = 1.5, e^(−α) = 0.2231)

Multiply uniforms until the product drops below e^(−α); N is the number of uniforms used minus 1.

| Step | U used | Product P | P < 0.2231? | n |
|---|---|---|---|---|
| Start | — | 1 | — | 0 |
| 1 | U(3) = 0.45 | 0.4500 | No | 1 |
| 2 | U(4) = 0.72 | 0.3240 | No | 2 |
| 3 | U(5) = 0.90 | 0.2916 | No | 3 |
| 4 | U(6) = 0.55 | 0.1604 | **Yes** | stop |

**N = 3 arrivals** in the hour (the product fell below the threshold on the 4th uniform, so N = 4 − 1 = 3).

### (c) Weibull and Erlang

**Weibull inverse transform:** F(x) = 1 − exp[−(x/α)^β]. Put U = F(X):

U = 1 − exp[−(X/α)^β] → exp[−(X/α)^β] = 1 − U → (X/α)^β = −ln(1 − U)

  **X = α · [−ln(1 − U)]^(1/β)**

(Since 1 − U is also Uniform(0,1), we can use −ln U instead.)

**Erlang-k by convolution:** an Erlang-k variate with rate λ per phase is the sum of k independent Exponential(λ) variates:

X = Σᵢ₌₁ᵏ [−(1/λ) ln Uᵢ] = −(1/λ) ln(U₁ · U₂ ⋯ U_k)

Because ln a + ln b = ln(ab), we multiply the k uniforms first and take **only one logarithm**, which is faster than k logarithms. Mean = k/λ.

---

## Question 4: Automata, Petri Nets, Traffic

### (a) Moore machine for the ticket machine

**Problem facts:** the pass costs ₹20; the machine accepts only ₹5 and ₹10 coins; states record the total amount inserted so far.

**How the machine reaches ₹20:** by any combination of coins that adds to 20, for example 5+5+5+5, 5+5+10, 5+10+5, 10+5+5 or 10+10. When the total is exactly ₹20, the machine dispenses the pass and returns no change.

**What happens at ₹25:** the total can jump past 20 only from ₹15 with a ₹10 coin (for example 5+10+10, 10+5+10, 5+5+5+10). The machine reaches ₹25, dispenses the pass and returns **₹5 change**. (From ₹15 a ₹5 coin gives exactly ₹20.) No other state can reach ₹25, because from ₹10 the largest total is ₹20.

**Formal definition** (a Moore machine needs an output alphabet and an output function, with output depending on the state only):

**M = (Q, Σ, δ, q₀, F), with output alphabet Δ and output function λ : Q → Δ**

- Q = {q0, q5, q10, q15, q20, q25} (subscript = ₹ inserted so far)
- Σ = {₹5, ₹10}
- q₀ = q0
- F = {q20, q25} (states where the pass is dispensed)
- Δ = {"no pass", "pass, change ₹0", "pass, change ₹5"}
- δ : Q × Σ → Q and λ : Q → Δ are given in the tables below.

**State-transition table δ:**

| State | on ₹5 | on ₹10 |
|---|---|---|
| q0  | q5  | q10 |
| q5  | q10 | q15 |
| q10 | q15 | q20 |
| q15 | q20 | q25 |
| q20 (final) | q5 | q10 |
| q25 (final) | q5 | q10 |

**Output table λ (Moore: depends only on the state):**

| State | Total inserted | Pass dispensed? | Change returned |
|---|---|---|---|
| q0  | ₹0  | No  | ₹0 |
| q5  | ₹5  | No  | ₹0 |
| q10 | ₹10 | No  | ₹0 |
| q15 | ₹15 | No  | ₹0 |
| q20 | ₹20 | **Yes** | ₹0 |
| q25 | ₹25 | **Yes** | **₹5** |

**Reset behaviour (assumption):** q20 and q25 are the only states where a pass is given. Right after dispensing the pass (and any change), the machine resets and is ready for a new customer. So the next coin starts a new transaction, which gives δ(q20, c) = δ(q25, c) = δ(q0, c) for c ∈ {₹5, ₹10}. The question does not describe what happens after dispensing, so this is our interpretation. It keeps δ defined for every (state, coin) pair, so the machine is a complete DFA.

### (b) Petri net properties

- **k-Boundedness:** a place p is k-bounded if M(p) ≤ k in every reachable marking. The net is k-bounded if all places are. **Safe** = 1-bounded (every place holds at most one token).
- **Liveness:** a transition t is live if from every reachable marking we can reach a marking where t is enabled. The net is live if all transitions are live (no part of the system can "die").
- **Deadlock:** a reachable marking in which **no** transition is enabled; the system is stuck. (A live net is deadlock-free.)

**Concurrency vs conflict:**
- *Concurrency:* two enabled transitions use **different** input tokens/places, so they can fire in any order or at the same time without affecting each other.
- *Conflict:* two enabled transitions share an input place that does not have enough tokens for both. Firing one **disables** the other, so a choice must be made.

### (c) Nagel–Schreckenberg update

12 cells (0–11), periodic, v_max = 4, p = 0.25. Vehicles: A at cell 1 (v = 3), B at cell 5 (v = 2), C at cell 9 (v = 4).

**Gaps (empty cells ahead):** A: cells 2–4 → 3. B: cells 6–8 → 3. C: cells 10, 11, 0 → 3 (next car A at cell 1, wrapping around).

| Step | Rule | A | B | C |
|---|---|---|---|---|
| Start | — | v = 3 | v = 2 | v = 4 |
| 1 Acceleration | v → min(v + 1, 4) | 4 | 3 | 4 |
| 2 Braking | v → min(v, gap = 3) | 3 | 3 | 3 |
| 3 Randomisation | B dawdles: v → max(v − 1, 0) | 3 | **2** | 3 |
| 4 Motion | x → (x + v) mod 12 | 1 → **4** | 5 → **7** | 9 → **0** |

New state: vehicles at cells 4, 7, 0 with speeds 3, 2, 3. No collision.

**Why randomisation is essential:** without it the model is deterministic. Cars settle into either free flow or a uniformly spaced stable pattern, so jams never appear spontaneously. A random slowdown of one car forces the car behind it to brake, which can force the next one to brake, and so on. This creates a wave of braking that moves **backwards** against the traffic and lasts after the original cause has gone. That is a phantom jam, which appears with no accident or bottleneck.

---

## Question 5: Batch Means, Variance Reduction, V&V

### (a) 95% CI by batch means

Batch means: 3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1 (k = 8)

- Mean: X̄ = 24.8 / 8 = **3.1**
- Deviations (X̄ᵢ − 3.1): 0, −0.4, 0.3, −0.2, 0.5, −0.3, 0.1, 0 → squares: 0, 0.16, 0.09, 0.04, 0.25, 0.09, 0.01, 0 = **0.64**
- s² = 0.64 / 7 = 0.09143, s = 0.3024
- Standard error = s/√8 = 0.3024 / 2.8284 = 0.1069
- Half-width = t(7, 0.975) × SE = 2.365 × 0.1069 = 0.2528

**95% CI: 3.1 ± 0.253 = (2.85, 3.35) minutes.**

### (b) Antithetic variates

**Proof.** Var(X⁽¹⁾) = Var(X⁽²⁾) = σ², Cov(X⁽¹⁾, X⁽²⁾) = ρσ².

Var[(X⁽¹⁾ + X⁽²⁾)/2] = ¼ [Var(X⁽¹⁾) + Var(X⁽²⁾) + 2 Cov(X⁽¹⁾, X⁽²⁾)]
 = ¼ [σ² + σ² + 2ρσ²]
 = ¼ · 2σ²(1 + ρ)
 = **(σ²/2)(1 + ρ)** ∎

Two independent runs (ρ = 0) give σ²/2, so AV helps exactly when ρ < 0. If ρ = −1 the variance is 0.

**Condition:** AV is guaranteed to reduce variance when the response X = g(U₁, …, U_m) is a **monotone function of each random input** (all in the same direction, e.g. all non-decreasing). Then X(U) and X(1 − U) are negatively correlated (ρ ≤ 0), so the pair average has variance ≤ σ²/2. For non-monotone responses, ρ could be positive and AV could even increase the variance.

### (c) Verification vs validation

| | Verification | Validation |
|---|---|---|
| Question | "Did we build the model **right**?" | "Did we build the **right** model?" |
| Checks | Code/implementation matches the conceptual model | Model behaviour matches the real system for the intended purpose |

**Verification techniques:**
1. Code walkthrough and debugging, tracing events step by step.
2. Testing with simple cases where the answer is known (e.g. an M/M/1 queue against its formula, or constant inputs).

**Validation techniques:**
1. Comparing simulation output with real-system data (statistical tests or confidence intervals).
2. Face validation with domain experts, plus sensitivity analysis on key inputs.
