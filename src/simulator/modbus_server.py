import random
import time
import threading
from pymodbus.datastore import ModbusSequentialDataBlock
from pymodbus.datastore import ModbusSlaveContext, ModbusServerContext
from pymodbus.server.sync import StartTcpServer
# --- Register Setup ---
temp = ModbusSequentialDataBlock(0, [25] * 10)
slave = ModbusSlaveContext(hr=temp)
server_context = ModbusServerContext(slaves=slave, single=True)
# --- Anomaly Injection ---
def update_temperature():
    totaltime = time.time()
    hightemp = random.randint(5, 10)
    invaliddata = random.randint(12, 17)
    flood_time = random.randint(20, 25)

    while True:
        elapsed = int(time.time() - totaltime)

        if elapsed == hightemp:
            # Anomaly 1: Sudden spike to 100 (abnormal temperature)
            slave.setValues(3, 0, [100])
            print(f"[ANOMALY] High temp injected at {elapsed}s")

        elif elapsed == invaliddata:
            # Anomaly 2: Value of 0 (invalid sensor reading)
            slave.setValues(3, 0, [0])
            print(f"[ANOMALY] Invalid temp injected at {elapsed}s")

        elif elapsed == flood_time:
            # Anomaly 3: Rapid repeated writes (flooding simulation)
            for i in range(100):
                slave.setValues(3, 0, [random.randint(24, 26)])
            print(f"[ANOMALY] Flood injected at {elapsed}s")

        else:
            # Normal operation: temperature fluctuates naturally
            normal_temp = random.choice([24, 25, 26])
            slave.setValues(3, 0, [normal_temp])
            print(f"[NORMAL] Temperature: {normal_temp}C at {elapsed}s")

        time.sleep(1)
# --- Start Server ---
thread = threading.Thread(target=update_temperature, daemon=True)
thread.start()

print("[*] Modbus server starting on port 5020...")
StartTcpServer(server_context, address=("localhost", 5020))
