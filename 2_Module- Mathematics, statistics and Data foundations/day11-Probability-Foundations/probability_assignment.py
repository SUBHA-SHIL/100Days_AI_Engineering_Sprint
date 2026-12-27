import random

# Task 1 — Basic probability
die = [1, 2, 3, 4, 5, 6]
p_odd = len([x for x in die if x % 2 != 0]) / len(die)
p_gt_4 = len([x for x in die if x > 4]) / len(die)
p_not_6 = len([x for x in die if x != 6]) / len(die)

print("--- Task 1: Basic Probability ---")
print(f"P(Odd): {p_odd:.4f} (3/6)")
print(f"P(> 4): {p_gt_4:.4f} (2/6)")
print(f"P(Not 6): {p_not_6:.4f} (5/6)\n")

# Task 2 — Independent events
p_heads = 0.5
p_three_heads = p_heads**3

print("--- Task 2: Independent Events ---")
print(f"P(3 Heads): {p_three_heads:.4f} (1/8)\n")

# Task 3 — Dependent events (without replacement)
red, blue = 5, 3
total_balls = red + blue
p_both_red = (red / total_balls) * ((red - 1) / (total_balls - 1))

print("--- Task 3: Dependent Events ---")
print(f"P(Both Red): {p_both_red:.4f} (5/14)\n")

# Task 4 — Conditional probability: P(JS | Python) = P(JS and Python) / P(Python)
total_students = 40
p_python = 25 / total_students
p_both = 10 / total_students
p_js_given_python = p_both / p_python

print("--- Task 4: Conditional Probability ---")
print(f"P(JavaScript | Python): {p_js_given_python:.4f} (2/5)\n")

# Task 5 — Bayes' theorem: P(Spam | Discount)
p_spam = 0.30
p_not_spam = 0.70
p_discount_given_spam = 0.80
p_discount_given_not_spam = 0.20

# Law of total probability for P(Discount)
p_discount = (p_discount_given_spam * p_spam) + (
    p_discount_given_not_spam * p_not_spam
)
p_spam_given_discount = (p_discount_given_spam * p_spam) / p_discount

print("--- Task 5: Bayes' Theorem ---")
print(f"P(Spam | Discount): {p_spam_given_discount:.4f} (12/19)\n")

# Task 6 — Simulation
num_tosses = 10_000
heads_count = sum(
    1 for _ in range(num_tosses) if random.choice(["H", "T"]) == "H"
)
experimental_prob = heads_count / num_tosses
theoretical_prob = 0.5

print("--- Task 6: Simulation ---")
print(f"Experimental Probability: {experimental_prob:.4f}")
print(f"Theoretical Probability:  {theoretical_prob:.4f}")
print(
    f"Difference:               {abs(experimental_prob - theoretical_prob):.4f}"
)
