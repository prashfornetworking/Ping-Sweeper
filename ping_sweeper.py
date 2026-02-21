import subprocess

# Define the network range to scan
network = "192.168.1."

print("Starting Ping Sweep...")
print("-" * 30)

for i in range(1, 255):
    ip = network + str(i)
    result = subprocess.run(
        ["ping", "-c", "1", "-W", "1", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    if result.returncode == 0:
        print(f"{ip} is UP ✅")
    else:
        print(f"{ip} is DOWN ❌")

print("-" * 30)
print("Ping Sweep Complete!")
