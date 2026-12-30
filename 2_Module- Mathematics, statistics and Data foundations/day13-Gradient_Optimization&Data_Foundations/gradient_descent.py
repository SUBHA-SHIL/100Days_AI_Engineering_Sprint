# 1. Implement the loss function L(w) = (w - 5)^2
def compute_loss(w):
    return (w - 5) ** 2

# 2. Implement its derivative L'(w) = 2(w - 5)
def compute_gradient(w):
    return 2 * (w - 5)

# 3. Implement gradient descent from scratch
def gradient_descent(learning_rate, epochs=100, initial_w=0.0):
    w = initial_w
    for _ in range(epochs):
        grad = compute_gradient(w)
        w = w - learning_rate * grad
    return w, compute_loss(w)

# 4 & 5. Start with w = 0 and test learning rates
learning_rates = [0.01, 0.1, 0.5, 1.1]
epochs = 100

# 6. Print the final weight and loss for each experiment
print(f"Results after {epochs} iterations (starting at w = 0):\n")
for lr in learning_rates:
    final_w, final_loss = gradient_descent(learning_rate=lr, epochs=epochs, initial_w=0.0)
    print(f"Learning Rate: {lr:<4} | Final Weight (w): {final_w:<22.6f} | Final Loss: {final_loss:.6e}")
