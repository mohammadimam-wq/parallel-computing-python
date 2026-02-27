from multiprocessing import Process, Queue
import time

# ==============================
# SERIAL COMPUTING
# ==============================
def serial_sum(start, end):
    total = 0
    print("=== Serial Computation ===")
    step = 1
    for i in range(start, end + 1):
        total += i
        print(f"Step {step}: {i}, total = {total}")
        step += 1
    print("Final Serial Sum =", total)
    return total


# ==============================
# PARALLEL COMPUTING
# ==============================
def partial_sum(start, end, q, pid):
    s = sum(range(start, end + 1))
    print(f"Process {pid}: sum({start} to {end}) = {s}")
    q.put(s)


def parallel_sum(start, end):
    print("\n=== Parallel Computation ===")

    q = Queue()
    mid = (start + end) // 2

    p1 = Process(target=partial_sum, args=(start, mid, q, 1))
    p2 = Process(target=partial_sum, args=(mid + 1, end, q, 2))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    total = q.get() + q.get()
    print("Final Parallel Sum =", total)
    return total


# ==============================
# MAIN PROGRAM
# ==============================
if __name__ == "__main__":
    start_num = 5
    end_num = 10

    start_time = time.time()
    serial_sum(start_num, end_num)
    end_time = time.time()
    print(f"Serial Time: {end_time - start_time:.3f}")

    start_time = time.time()
    parallel_sum(start_num, end_num)
    end_time = time.time()
    print(f"Parallel Time: {end_time - start_time:.3f}")