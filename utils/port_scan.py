from socket import create_connection
from utils.SmartThread import thread



def PortScan(address, smartThread: thread = False):
    res = []
    for port in range(2 ** 16):
        try:
            create_connection((address, port), 0.1)
            res.append(port)
            if smartThread:
                smartThread.results.append(port)
        except:
            ...


if __name__ == "__main__":
    port_thread = thread(PortScan, ("209.85.233.198",))
    port_thread.start()
    last = ""
    while True:
        try:
            if last != port_thread.results[-1]:
                print(port_thread.results[-1])
                last = port_thread.results[-1]
        except: ...