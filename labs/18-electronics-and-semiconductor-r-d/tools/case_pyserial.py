import serial
p=serial.serial_for_url("loop://", timeout=1)
p.write(b"SEAT,3\n"); print(p.readline().decode().strip().split(","))
