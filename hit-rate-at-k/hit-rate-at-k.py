def hit_rate_at_k(recommendations: list, ground_truth: list, k: int) -> float:
    """
    Returns the fraction of users with a relevant item in their first k recommendations.
    """
    T = len(recommendations)

    count = 0
    for i in range(T):
        g = ground_truth[i][0]
        for j in range(k):
            if recommendations[i][j] == g:
                count += 1
                break

    return count / T