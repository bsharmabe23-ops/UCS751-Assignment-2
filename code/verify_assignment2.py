"""Quick checks for UCS751 Assignment 2 (run: python verify_assignment2.py)."""
import math, statistics as st

# Q1: (M,N) inventory
M = 12
dem = [4,2,3,2,3,4,1,2,5,3,2,1]
lead = {4:1, 8:2, 12:0}
arrivals, inv, ends, lost, orders = {}, 12, [], 0, 0
for d in range(1, 13):
    inv += arrivals.get(d, 0)
    sold = min(inv, dem[d-1]); lost += dem[d-1] - sold
    inv -= sold; ends.append(inv)
    if d in lead:
        q = M - inv; orders += 1
        arrivals[d + lead[d] + 1] = arrivals.get(d + lead[d] + 1, 0) + q
        print("day", d, "order", q, "arrives day", d + lead[d] + 1)
print("ends", ends, "avg", sum(ends)/12, "lost", lost,
      "service", (sum(dem)-lost)/sum(dem),
      "cost", 120*orders + 3*sum(ends) + 25*lost)

# Q2
x = [0.32,0.58,0.74,0.89,0.45,0.61,0.23,0.14,0.67,0.82,0.91,0.50,0.38,0.71,0.85,0.42,0.19,0.63,0.77,0.28]
obs = [sum(lo <= v < hi for v in x) for lo, hi in [(0,.25),(.25,.5),(.5,.75),(.75,1.01)]]
print("counts", obs, "chi2", sum((o-5)**2/5 for o in obs))
signs = ['+' if b > a else '-' for a, b in zip(x, x[1:])]
runs = 1 + sum(signs[i] != signs[i-1] for i in range(1, len(signs)))
N = 20; mu = (2*N-1)/3; var = (16*N-29)/90
print("".join(signs), "runs", runs, "Z", (runs-mu)/math.sqrt(var))

# Q3
U1, U2 = 0.25, 0.60
r = math.sqrt(-2*math.log(U1))
z1, z2 = r*math.cos(2*math.pi*U2), r*math.sin(2*math.pi*U2)
print("Z", z1, z2, "X", 50+8*z1, 50+8*z2)
P, n = 1, 0
for u in [0.45, 0.72, 0.90, 0.55]:
    P *= u
    if P < math.exp(-1.5):
        print("Poisson N =", n); break
    n += 1

# Q4c: Nagel-Schreckenberg
L, vmax = 12, 4
pos, vel = [1, 5, 9], [3, 2, 4]
new_v = []
for i in range(3):
    gap = (pos[(i+1) % 3] - pos[i] - 1) % L
    v = min(min(vel[i]+1, vmax), gap)
    if i == 1: v = max(v-1, 0)
    new_v.append(v)
print("new speeds", new_v, "new pos", [(p+v) % L for p, v in zip(pos, new_v)])

# Q5a
b = [3.1,2.7,3.4,2.9,3.6,2.8,3.2,3.1]
m, s = st.mean(b), st.stdev(b); hw = 2.365*s/math.sqrt(8)
print("mean", m, "s", s, "CI", m-hw, m+hw)

# ---- Checks against the written solutions ----
assert ends == [8, 6, 3, 1, 0, 7, 6, 4, 0, 0, 6, 5]
assert lost == 6 and sum(dem) == 32 and orders == 3
assert abs(sum(ends)/12 - 46/12) < 1e-12 and (sum(dem)-lost)/sum(dem) == 0.8125
assert 120*orders + 3*sum(ends) + 25*lost == 648
assert obs == [3, 5, 7, 5] and sum((o-5)**2/5 for o in obs) == 1.6 < 7.815
assert "".join(signs) == "+++-+--+++--++--++-" and runs == 10
assert abs((runs-mu)/math.sqrt(var) + 1.6684) < 1e-3 and abs((runs-mu)/math.sqrt(var)) < 1.96
assert abs(z1 + 1.3471) < 1e-4 and abs(z2 + 0.9787) < 1e-4
assert round(50 + 8*z1, 2) == 39.22 and round(50 + 8*z2, 2) == 42.17
assert new_v == [3, 2, 3] and [(p+v) % L for p, v in zip(pos, new_v)] == [4, 7, 0]
assert abs(hw - 0.2528) < 1e-3 and round(m - hw, 2) == 2.85 and round(m + hw, 2) == 3.35
print("All Assignment 2 checks passed.")

# ---- Extra check: Poisson result (N = 3) ----
P, n = 1, 0
for u in [0.45, 0.72, 0.90, 0.55]:
    P *= u
    if P < math.exp(-1.5):
        break
    n += 1
assert n == 3
print("Extra Assignment 2 checks passed.")
