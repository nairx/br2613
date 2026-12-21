import subprocess

result = subprocess.run(
    ["ping","-n","4","broadridge.sharepoint.com"],
    capture_output=True,
    text=True
)

print(result.stdout)