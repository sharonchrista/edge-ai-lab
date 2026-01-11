import platform
import time
print("Edge AI Lab -Day 1 Sanity Check")
print("System:", platform.system())
print("Processor:", platform.processor())

for i in range(5):
	print("Edge system is alive... {i}")
	time.sleep(1)
