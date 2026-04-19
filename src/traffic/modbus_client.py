import time
from pymodbus.client.sync import ModbusTcpClient

client = ModbusTcpClient('localhost', port=5025)
client.connect()

print("[*] Client connected. Reading temperature...")

while True:
    response = client.read_holding_registers(0, 1, unit=1)
    if not response.isError():
        temp = response.registers[0]
        print(f"[READ] Temperature: {temp}C")
    else:
        print("[ERROR] Failed to read register")
    time.sleep(1)

client.close()
