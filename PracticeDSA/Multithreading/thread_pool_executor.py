from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def download(url):
    print(f"Starting download: {url}")
    time.sleep(2)
    print(f"Completed download: {url}")


urls = ["url1", "url2", "url3"]

with ThreadPoolExecutor(max_workers=2) as executor:
    futures = [executor.submit(download, url) for url in urls]

for future in as_completed(futures):
    print(f"Result: {future.result()}")

print("All downloads completed successfully.")
