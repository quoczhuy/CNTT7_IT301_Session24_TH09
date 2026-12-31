"""Nghiên cứu mở rộng: phân tích chi tiết lời gọi hàm của slow_ranks và fast_ranks bằng cProfile và pstats."""
import cProfile
import pstats
import random
from xep_hang_tai_xe import slow_ranks, fast_ranks


def profile_func(name, func, counts):
    print(f"=== cProfile: {name} (n={len(counts)}) ===")
    profiler = cProfile.Profile()
    profiler.enable()
    func(counts)
    profiler.disable()
    stats = pstats.Stats(profiler).sort_stats("tottime")
    stats.print_stats(5)


def main():
    rng = random.Random(24)
    counts = [rng.randint(0, 2000) for _ in range(3000)]
    profile_func("slow_ranks", slow_ranks, counts)
    profile_func("fast_ranks", fast_ranks, counts)


if __name__ == "__main__":
    main()
