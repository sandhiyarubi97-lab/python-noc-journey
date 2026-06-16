def create_log_entry(level, message):

    #''''format a log line with time stamp'''
    import datetime
    now = datetime.datetime.now().strftime("%H:%M:%S")
    return f"{level} {now} {message}"

def is_private_ip(ip):
    #''''check if ip starts with 192.168''''
    return ip.startswith("192.168.")

#test the functions............


log1 = create_log_entry("ERROR", "disk full on server-01")
log2 = create_log_entry("INFO", "backup completed")
print(log1)
print(log2)

print(is_private_ip("192.168.1.1"))      #TRUE
print(is_private_ip("8.8.8.8"))      #FALSE