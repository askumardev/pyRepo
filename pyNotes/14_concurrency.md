# 14. Concurrency and Parallelism

## Concepts

- Processes versus threads
- Global Interpreter Lock
- `threading`
- `multiprocessing`
- `concurrent.futures`
- `asyncio`, coroutines, tasks
- `async` and `await`
- Locks, semaphores, queues
- Race conditions and deadlocks
- CPU-bound versus I/O-bound work

## Example

```python
import asyncio

async def main():
    await asyncio.sleep(0.1)
    print("Complete")

asyncio.run(main())
```

## Practice

- Download files concurrently
- Create an async API client
- Synchronize shared resources
