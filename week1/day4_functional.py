import time
import functools

from collections.abc import Iterator
from typing import Any
from collections.abc import Callable 
def batch_generator (data: list[int], batch_size: int) -> Iterator[list[int]]:
    for i in range(0, len(data), batch_size):
        yield data[i: i+batch_size]
def timer(func:Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        Record_start = time.perf_counter()
        runresult = func(*args, **kwargs) 
        record_end = time.perf_counter()
        elapsed_ms=(record_end- Record_start) * 1000
        print(f"{func.__name__} took {elapsed_ms:.2f} ms")
        return runresult

    return wrapper           

for batch in batch_generator(list(range(1, 12)), 3):
    print(batch)
@timer
def heavy_computation(n: int) -> int:
    return sum(i * i for i in range(n))

@timer
def process_stream(data: list[int], batch_size: int) -> list[float]:
    return [sum(batch) / len(batch) for batch in batch_generator(data, batch_size)]

print(heavy_computation(1_000_000))
print(process_stream(list(range(1, 12)), 3))

