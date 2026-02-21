import subprocess

network = "192.168.1."

for i in range(1, 255):
    ip = network + str(i)
    result = subprocess.run(["ping", "-c", "1", "-W", "1", ip], stdout=subprocess.DEVNULL)
    if result.returncode == 0:
        print(f"{ip} is UP")
    else:
        print(f"{ip} is DOWN")
