import paramiko
hostname = "102.168.1.10"
username = "your_username"
password = "your_password"
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.RejectPolicy())
ssh.connect(hostname=hostname,username=username,password=password,timeout=10)
stdin, stdout,stderr = ssh.exec_command("hostname")
print(stdout.read().decode())
ssh.close()