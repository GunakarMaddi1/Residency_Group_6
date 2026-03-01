import time
import random
from Group6_Phase2 import InventorySystem as Phase2System
from Group6_Phase3 import InventorySystem as Phase3System


def build_dataset(system, n):
    for i in range(n):
        pid = f"P{i}"
        name = f"Item{i}"
        qty = random.randint(0, 200)
        price = round(random.uniform(5, 500), 2)
        reorder = random.randint(5, 30)
        category = random.choice(["Electronics", "Accessories", "Sports", "Home"])
        system.add_product(pid, name, qty, price, reorder, category)


def run_transactions(system, n, ops):
    for _ in range(ops):
        pid = f"P{random.randint(0, n - 1)}"
        change = random.randint(-5, 10)
        try:
            system.update_quantity(pid, change)
        except Exception:
            pass

    # Force sorted reporting
    system.get_sorted_inventory_view(limit=50)

    # Force reorder extraction
    for _ in range(20):
        system.get_next_reorder()


def benchmark(system_class, n, ops):
    system = system_class()

    start = time.perf_counter()
    build_dataset(system, n)
    run_transactions(system, n, ops)
    end = time.perf_counter()

    return end - start


def main():
    random.seed(42)

    sizes = [1000, 10000, 50000, 100000]
    ops = 50000

    print("\n===== Phase 2 vs Phase 3 Comparison =====\n")

    for n in sizes:
        t2 = benchmark(Phase2System, n, ops)
        t3 = benchmark(Phase3System, n, ops)

        print(f"Dataset size: {n}")
        print(f"Phase 2 time: {t2:.4f} seconds")
        print(f"Phase 3 time: {t3:.4f} seconds")
        print(f"Improvement: {(t2 - t3)/t2 * 100:.2f}% faster\n")


if __name__ == "__main__":
    main()