import os
import sys
from bisect import bisect_right


def dp_capacity(items, W):
    # dp[w] = max value with capacity exactly w (or at most w, monotone).
    # Slice list-comprehension: dp[wi:] = max(dp[wi:], dp[:-wi] + vi).
    dp = [0] * (W + 1)
    for wi, vi in items:
        # zip(dp[wi:], dp) pairs dp[w] with dp[w-wi] for w >= wi.
        dp[wi:] = [a if a >= b + vi else b + vi
                   for a, b in zip(dp[wi:], dp)]
    return dp[W]


def dp_value(items, W, total_v):
    # dp[v] = min weight to reach value v; answer is max v with dp[v] <= W.
    INF = 10 ** 30
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for wi, vi in items:
        dp[vi:] = [a if a <= b + wi else b + wi
                   for a, b in zip(dp[vi:], dp)]
    # Largest v with dp[v] <= W.
    for v in range(total_v, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def meet_in_middle(items, W):
    n = len(items)
    half = n // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        # Pareto-pruned list of (weight, value), weight ascending,
        # value strictly increasing.
        subs = [(0, 0)]
        for wi, vi in part:
            new = [(w + wi, v + vi) for w, v in subs if w + wi <= W]
            merged = subs + new
            merged.sort()
            pruned = []
            best = -1
            for w, v in merged:
                if v > best:
                    pruned.append((w, v))
                    best = v
            subs = pruned
        return subs

    left_subs = subsets(left)
    right_subs = subsets(right)
    r_weights = [w for w, _ in right_subs]
    r_values = [v for _, v in right_subs]
    best = 0
    for w, v in left_subs:
        rem = W - w
        i = bisect_right(r_weights, rem) - 1
        if i >= 0:
            total = v + r_values[i]
            if total > best:
                best = total
    return best


def solve_case(items, W):
    # items: usable items with value > 0, weight <= W.
    if not items:
        return 0
    total_w = 0
    total_v = 0
    for wi, vi in items:
        total_w += wi
        total_v += vi
    if total_w <= W:
        return total_v
    n = len(items)
    cap_cost = n * W
    val_cost = n * total_v
    if n <= 30 and cap_cost > 200000 and val_cost > 200000:
        return meet_in_middle(items, W)
    if cap_cost <= val_cost:
        return dp_capacity(items, W)
    return dp_value(items, W, total_v)


def main():
    # Grading: exactly one *.in file under /input, answer to /output/<id>.out.
    # Local use: an optional path argument, otherwise stdin.
    in_path = None
    out_path = None
    # The grader mounts the case input at /input and the output at /output
    # (in a container), and under the process driver the same mounts are
    # named by MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR instead.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = os.listdir(in_dir)
        in_names = [nm for nm in names if nm.endswith(".in")]
        if in_names:
            in_name = in_names[0]
            in_path = os.path.join(in_dir, in_name)
            out_id = in_name[:-3]
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, out_id + ".out")
    except OSError:
        pass
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
    elif len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    if not data:
        if out_path is not None:
            with open(out_path, "w") as f:
                f.write("")
        return
    nums = list(map(int, data.split()))
    t = nums[0]
    idx = 1
    out_lines = []
    for _ in range(t):
        if idx + 1 >= len(nums):
            break
        n_in = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        for _ in range(n_in):
            if idx + 1 >= len(nums):
                break
            w = nums[idx]
            v = nums[idx + 1]
            idx += 2
            if w <= W and v > 0:
                items.append((w, v))
        out_lines.append(str(solve_case(items, W)))
    text = "\n".join(out_lines)
    if out_lines:
        text += "\n"
    if out_path is not None:
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
