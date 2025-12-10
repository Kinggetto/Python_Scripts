import nmap

nm = nmap.PortScanner()
nm.scan("192.168.1.0/24", "22-80")
for host in nm.all_hosts():
    print(f"Host: {host}, State: {nm[host].state()}")
