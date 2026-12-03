import numpy as np

def policy_gradient_loss(log_probs: list, rewards: list, gamma: float) -> float:
    """
    Returns the REINFORCE loss with a mean-return baseline.
    """
    T = len(log_probs)
    probs = np.array(log_probs)
    r = np.array(rewards)

    G = np.zeros(T)
    G[T-1] = r[T-1]
    for i in range(T-2,-1,-1):
        G[i] = r[i] + gamma * G[i+1]

    G_bar = G.mean()
    A = G - G_bar

    return -(probs * A).mean()