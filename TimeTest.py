# demonstrate time functions
import time

# Wall clock time
today = time.time()
print("Today is ", today, " seconds since The Beginning of Time")
todayDate = time.ctime()
print("Today is ", todayDate)


# processor time
start = time.perf_counter()
for n in range(1_000_000):
    continue
endit = time.perf_counter()
diff = endit - start

print("Processor time ", diff, "seconds")


