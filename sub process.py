import subprocess     #this runs : pin -n 1 google.com
                      # -n 1 = ping once only

result = subprocess.run(["ping", "-n", "1", "google.com"],
                        capture_output=True,
                        text=True)
print(result.returncode)  # 0 = success = up, 1 = fail = down

