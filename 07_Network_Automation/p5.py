from netmiko import ConnectHandler
device = {
    "device_type":"cisco_ios",
    "host":"192.168.1.1",
    "username":"admin",
    "password":"your_password",
    "secret":"enable_password"
}
connection = ConnectHandler(**device)
connection.enable()
output = connection.send_command("show ip interface brief")
print(output)
connection.disconnect()

