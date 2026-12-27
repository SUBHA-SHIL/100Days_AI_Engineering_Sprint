
# 1. Basic probability
favourable = 3
total = 6

probability = favourable / total
print("Probability:", probability)


# 2. Sample space and events
sample_space = [1, 2, 3, 4, 5, 6]
even_numbers = [2, 4, 6]

print("Sample space:", sample_space)
print("Even number probability:", len(even_numbers) / len(sample_space))


# 3. Independent events
p_heads = 0.5
p_heads_twice = p_heads * p_heads

print("Probability of two heads:", p_heads_twice)


# 4. Conditional probability
both = 8
python_students = 18

conditional_probability = both / python_students
print("Conditional probability:", conditional_probability)


# 5. Bayes' theorem
p_spam = 0.2
p_offer_given_spam = 0.8
p_offer_given_not_spam = 0.1

p_not_spam = 1 - p_spam

p_offer = (
    p_offer_given_spam * p_spam
    + p_offer_given_not_spam * p_not_spam
)

p_spam_given_offer = (
    p_offer_given_spam * p_spam
) / p_offer

print("Spam probability given offer:", p_spam_given_offer)