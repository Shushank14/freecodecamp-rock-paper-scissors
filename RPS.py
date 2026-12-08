def player(prev_play, opponent_history=[]):
    """
    Adaptive Rock-Paper-Scissors player for the freeCodeCamp challenge.
    Keeps opponent history between calls and predicts likely next moves.
    """
    if prev_play:
        opponent_history.append(prev_play)

    moves = ["R", "P", "S"]
    counter = {"R": "P", "P": "S", "S": "R"}

    # Short history: use a safe default while collecting observations.
    if len(opponent_history) < 2:
        return "R"

    # Detect a repeating R-P-S cycle (Quincy-style opponent).
    cycle = ["R", "P", "S"]
    if len(opponent_history) >= 6:
        recent = opponent_history[-6:]
        if all(recent[i] == cycle[(len(opponent_history) - 6 + i) % 3]
               for i in range(6)):
            return counter[cycle[len(opponent_history) % 3]]

    # Predict the next move from the opponent's most recent pattern.
    # Try longer contexts first, then fall back to shorter ones.
    prediction = None
    history = opponent_history
    for context_len in (5, 4, 3, 2, 1):
        if len(history) <= context_len:
            continue

        context = history[-context_len:]
        counts = {"R": 0, "P": 0, "S": 0}

        for i in range(len(history) - context_len):
            if history[i:i + context_len] == context:
                following = history[i + context_len]
                counts[following] += 1

        best = max(counts, key=counts.get)
        if counts[best] > 0:
            prediction = best
            break

    # If no matching sequence exists, predict the opponent's most
    # frequent recent move.
    if prediction is None:
        recent = history[-10:]
        counts = {m: recent.count(m) for m in moves}
        prediction = max(counts, key=counts.get)

    return counter[prediction]
