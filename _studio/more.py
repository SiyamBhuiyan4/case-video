import time
from fetch_001 import commons_file
for t, n in [("File:Lake Berryessa, California, looking northeast from Oak Shore.jpg", "berryessa.jpg"), ("File:Vallejo, California.jpg", "vallejo.jpg")]:
    try: commons_file(t, n)
    except Exception as e: print(n, e)
