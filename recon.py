import os

def host_discovery(target):
    print("[+] Checking if host is alive...")

    response = os.system(f"ping -c 1 {target} > /dev/null")

    if response == 0:
        print("[+] Host is Alive")
        return True
    else:
        print("[-] Host is Down")
        return False
