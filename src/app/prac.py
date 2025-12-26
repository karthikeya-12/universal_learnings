from time import perf_counter

start = perf_counter()
print("Hello")
end = perf_counter()
print(f"{end - start:.6f}")
