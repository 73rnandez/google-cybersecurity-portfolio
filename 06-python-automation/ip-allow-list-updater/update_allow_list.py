"""
Automated IP Allow-List Updater
Reads an IP allow-list file, removes IP addresses present in a revocation list,
and overwrites the allow-list file with the updated entries.
"""


def update_file(import_file: str, remove_list: list[str]) -> None:
    # Read existing allow-list contents safely using a context manager
    with open(import_file, "r", encoding="utf-8") as file:
        ip_addresses = file.read()

    # Convert whitespace-separated string into a list of individual IP addresses
    ip_addresses = ip_addresses.split()

    # Remove any IP address that appears in remove_list
    for element in ip_addresses[:]:
        if element in remove_list:
            ip_addresses.remove(element)

    # Convert updated list back into a newline-delimited string and save
    updated_ips = "\n".join(ip_addresses)
    with open(import_file, "w", encoding="utf-8") as file:
        file.write(updated_ips)


if __name__ == "__main__":
    ALLOW_LIST_FILE = "allow_list.txt"
    REVOKED_IPS = [
        "192.168.97.225",
        "192.168.158.170",
        "192.168.201.40",
        "192.168.58.57",
    ]
    # update_file(ALLOW_LIST_FILE, REVOKED_IPS)
