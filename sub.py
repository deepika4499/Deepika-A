import subprocess
subprocess.run(["ls", "-l"])
subprocess.run(["ls","-l"])
command="uname"
commandArgument="-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command,commandArgument])