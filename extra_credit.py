#  IP Address Converter

def decimal_to_binary(n):
    if n == 0: return '0'
    if n == 1: return '1'
    next, digit = divmod(n, 2)
    return decimal_to_binary(next) + str(digit)

def binary_to_decimal(b:str):
    if b == '': return 0
    place = len(b) - 1
    return 2**place * int(b[0]) + binary_to_decimal(b.removeprefix(b[0]))


def is_valid_part(part):
    try:
        i_part = int(part)
        if part[0] == '0'  and not i_part == 0: return False
        return 0 <= i_part < 256
    except ValueError as ve:
        return False

def is_valid_ip(ip:str):
   parts = ip.split('.')
   if len(parts) != 4:return False
   for part in parts:
        if not is_valid_part(part):return False
   return True


def is_valid_binary_ip(ip: str):
    """Validates a binary IPv4 address."""
    parts = ip.split('.')
    if len(parts) != 4:return False
    for part in parts:
        if len(part) != 8:return False
        if not all(bit in '01' for bit in part):return False
    return True


def ip_to_binary(ip: str):
    """conversion of decimal IPv4 to binary IPv4."""
    if not is_valid_ip(ip):
        return "Invalid IP address"
    parts = ip.split('.')
    return _ip_to_binary_parts(parts)


def _ip_to_binary_parts(parts):
    """converts list of decimal parts to dotted binary string."""
    if parts == []:
        return ''
    binary = decimal_to_binary(int(parts[0])).zfill(8)
    rest = _ip_to_binary_parts(parts[1:])
    return binary if rest == '' else binary + '.' + rest


def binary_to_ip(binary_ip: str):
    """conversion of binary IPv4 to decimal IPv4."""
    if not is_valid_binary_ip(binary_ip):
        return "Invalid Binary IP address"
    parts = binary_ip.split('.')
    return _binary_to_ip_parts(parts)


def _binary_to_ip_parts(parts):
    """converts list of 8-bit binary parts to dotted decimal string."""
    if parts == []:
        return ''
    decimal = str(binary_to_decimal(parts[0]))
    rest = _binary_to_ip_parts(parts[1:])
    return decimal if rest == '' else decimal + '.' + rest

def ip_convert(ip: str):
    """Detects whether input is decimal IP or binary IP and converts."""
    if is_valid_ip(ip):
        return ip_to_binary(ip)
    if is_valid_binary_ip(ip):
        return binary_to_ip(ip)
    return "Invalid IP format"

def main():
    print("IP Address Converter")
    print("Enter a decimal IPv4 address (ex: 192.168.1.1)")
    print("OR a binary IPv4 address (ex: 11000000.10101000.00000001.00000001)")

    user_input = input("\nEnter IP to convert: ").strip()
    result = ip_convert(user_input)

    print("\nConverted Result:")
    print(result)

if __name__ == "__main__":
        main()