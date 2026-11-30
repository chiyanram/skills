Replace `Thread.sleep(500)` with a `CountDownLatch` the executor counts down, and wait with `latch.await()` before the assert.
