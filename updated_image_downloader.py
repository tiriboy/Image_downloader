import urllib.request
import urllib.error
import urllib.parse
import re
import os
import sys
import random
import html

def main(url):
    headers = {"User-Agent": "Mozilla/5.0"}

    image_url_pattern = r'<img[^>]+src=["\']([^"\']+)["\']'

    
    try:
        req = urllib.request.Request(url, headers=headers)
        url_content = urllib.request.urlopen(req)
    except Exception as e:
        return f"Problem opening URL: {e}"

    content_inside_url = url_content.read().decode(errors='ignore')
    content_info = url_content.info()

    if content_info.get_content_type() != 'text/html':
        return "Content type is not text/html."

    image_urls = re.findall(image_url_pattern, content_inside_url)

    
    while True:
        path = input('Enter path where images will be downloaded: ')
        if os.path.isdir(path):
            break
        if int(input("Directory doesn't exist. Press 1 to retry: ")) != 1:
            return "Stopped."

    print(f"Found {len(image_urls)} raw <img> URLs. Filtering...")

    downloaded = 0

    for raw_url in image_urls:

        if not raw_url.strip():
            continue

        full_url = urllib.parse.urljoin(url, raw_url)

        
        full_url = html.unescape(full_url)

    
        if not re.search(r'.jpg|jpeg|png|gif|webp|bmp|svg', full_url, re.I):
            continue


        ext = re.search(r'.jpg|jpeg|png|gif|webp|bmp|svg', full_url, re.I)

        filename = str(random.randint(10000000, 99999999)) + ext.group()
        save_path = os.path.join(path, filename)

        try:
            req = urllib.request.Request(full_url, headers=headers)
            with urllib.request.urlopen(req) as response:
                data = response.read()
            with open(save_path, "wb") as f:
                f.write(data)

            print("Downloaded:", full_url)
            downloaded += 1

        except Exception as e:
            print("Failed:", full_url, "Reason:", e)

    return f"Downloaded {downloaded} images to {path}"


if __name__ == '__main__':
    if len(sys.argv) > 1:
        print(main(sys.argv[1]))
    else:
        url = input('Enter url: ')
        print(main(url))
