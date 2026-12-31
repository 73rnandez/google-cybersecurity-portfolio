# Automated IP Allow-List Updater in Python

## Project Description
At a healthcare organization, access to a restricted subnetwork containing sensitive patient records is controlled by an IP allow-list file (`allow_list.txt`). Manually editing this file whenever employees change roles or leave the organization introduces human error and security risk.

I developed a Python script ([`update_allow_list.py`](update_allow_list.py)) that automatically reads `allow_list.txt`, cross-references it against a `remove_list` of revoked IP addresses, removes any unauthorized entries, and writes the updated list back to disk.

---

## Step-by-Step Algorithm Walkthrough

### 1. Open and Read `allow_list.txt`
Using a `with` context manager ensures the file is automatically closed after reading, preventing resource leaks:
```python
import_file = "allow_list.txt"

with open(import_file, "r") as file:
    ip_addresses = file.read()
```

### 2. Convert the String into a List
Splitting the raw text string by whitespace converts each IP address into an individual list element for accurate comparison:
```python
ip_addresses = ip_addresses.split()
```

### 3. Remove Revoked IP Addresses
Iterating over a copy of the list (`ip_addresses[:]`) while checking membership in `remove_list` safely deletes every revoked IP without skipping adjacent items:
```python
for element in ip_addresses[:]:
    if element in remove_list:
        ip_addresses.remove(element)
```

### 4. Rewrite the Updated Allow-List
Joining the cleaned list back into a newline-separated string and opening the file in write mode (`"w"`) overwrites the outdated file with the current authorized IP list:
```python
ip_addresses = "\n".join(ip_addresses)

with open(import_file, "w") as file:
    file.write(ip_addresses)
```
