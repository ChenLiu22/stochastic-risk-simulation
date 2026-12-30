# %%
# Setup: use the original seed for Part 1.
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
plt.rcParams.update({"figure.dpi": 120, "axes.titlesize": 12,
                     "axes.labelsize": 11, "text.color": "black",
                     "axes.titlecolor": "black"})

# %%
# Part 2, Question 3(a): simulate all arrivals in [0, 1].
# A separate seed keeps Part 2 independent of Part 1 code changes.
rng = np.random.default_rng(42)
lam = 5

def simulate_arrivals(rate, horizon, rng):
    arrivals = []
    t = rng.exponential(scale=1/rate)
    while t <= horizon:
        arrivals.append(t)
        t += rng.exponential(scale=1/rate)
    return np.array(arrivals)

arrivals_1 = simulate_arrivals(lam, 1, rng)
print("Arrival times in [0, 1]:", np.round(arrivals_1, 6))
print("N(1) =", len(arrivals_1))

# %%
# Part 2, Question 3(b): use the arrivals from Q3(a).
times_1 = np.r_[0, arrivals_1, 1]
counts_1 = np.r_[0, np.arange(1, len(arrivals_1) + 1), len(arrivals_1)]

plt.figure(figsize=(9, 4))
plt.step(times_1, counts_1, where="post")
plt.xlabel("Time t")
plt.ylabel("N(t)")
plt.title("Part 2, Q3(b): Poisson process, rate = 5")
plt.xlim(0, 1)
plt.yticks(range(len(arrivals_1) + 1))
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

# %%
# Part 2, Question 5: keep the Q3 arrival times.
claims_1 = rng.exponential(scale=1, size=len(arrivals_1))
cumulative_1 = np.r_[0, np.cumsum(claims_1)]
costs_1 = np.r_[cumulative_1, cumulative_1[-1]]

plt.figure(figsize=(9, 4))
plt.step(times_1, costs_1, where="post")
plt.xlabel("Time t")
plt.ylabel("C(t)")
plt.title("Part 2, Q5: compound Poisson process")
plt.xlim(0, 1)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("Arrival time    Claim amount")
for s, j in zip(arrivals_1, claims_1):
    print(f"{s:12.6f}    {j:12.6f}")
print(f"C(1) = {cumulative_1[-1]:.6f}")

# %%
# Part 2, Question 7(a): simulate one claim path on [0, 10].
# The same arrays are reused in Q7(b).
u, horizon = 5, 10
arrivals_10 = simulate_arrivals(lam, horizon, rng)
claims_10 = rng.exponential(scale=1, size=len(arrivals_10))
cumulative_10 = np.cumsum(claims_10)

# Include both sides of each jump; no time grid is needed.
def reserve_path(c):
    before = u + c*arrivals_10 - np.r_[0, cumulative_10[:-1]] if len(arrivals_10) else np.array([])
    after = u + c*arrivals_10 - cumulative_10
    total = cumulative_10[-1] if len(cumulative_10) else 0
    times = np.r_[0, np.repeat(arrivals_10, 2), horizon]
    values = np.r_[u, np.column_stack((before, after)).ravel(), u + c*horizon - total]
    return times, values, after

t_3, r_3, after_3 = reserve_path(3)
plt.figure(figsize=(10, 4))
plt.plot(t_3, r_3, label="c = 3")
plt.axhline(0, color="black", linestyle="--")
plt.xlabel("Time t")
plt.ylabel("R(t)")
plt.title("Part 2, Q7(a): reserve process")
plt.xlim(0, horizon)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

# %%
# Part 2, Question 7(b): compare premium rates using the same claims.
t_7, r_7, after_7 = reserve_path(7)
plt.figure(figsize=(10, 4))
plt.plot(t_3, r_3, label="c = 3")
plt.plot(t_7, r_7, label="c = 7")
plt.axhline(0, color="black", linestyle="--", label="Ruin boundary")
plt.xlabel("Time t")
plt.ylabel("R(t)")
plt.title("Part 2, Q7(b): same arrivals and claims")
plt.xlim(0, horizon)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("Number of claims:", len(arrivals_10))
for c, after, path in [(3, after_3, r_3), (7, after_7, r_7)]:
    negative = np.flatnonzero(after < 0)
    print(f"c = {c}: R(10) = {path[-1]:.6f}; minimum reserve = {path.min():.6f}")
    if len(negative):
        i = negative[0]
        print(f"Ruin occurs at t = {arrivals_10[i]:.6f}; reserve = {after[i]:.6f}.")
    else:
        print("No ruin occurs on [0, 10] for this simulated path.")
