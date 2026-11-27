import requests
from cid import client_id
import re
import imageio_ffmpeg
import subprocess

API_URL = 'https://api-v2.soundcloud.com'


HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'
    }

# 1 запрос (вытаскиваем ссылку на скачку трека)
q = input('> ')
params1 = {
    'client_id': client_id,
    'q': q,
    'limit': 5
}

response1 = requests.get(API_URL + '/search/tracks', params=params1, headers=HEADERS)

if response1.status_code == 200:
    data = response1.json()
    raw_title = data["collection"][0]["title"]
    pattern = r'[\\/:*?"<>|]'
    title = re.sub(pattern, '_', raw_title)
    url_to_download = data["collection"][0]["media"]["transcodings"][0]["url"]
    
    print(title)
else:
    print(response1.status_code)


# 2 запрос (берем прямую ссылку на скачку)
params2 = {
    'client_id': client_id
}

response2 = requests.get(url_to_download, params=params2, headers=HEADERS)

if response2.status_code == 200:
    data = response2.json()
    final_url = data['url']
    print(final_url)
else:
    print(response2.status_code)


# 3 запрос (забираем все куски файла)
response3 = requests.get(final_url, headers=HEADERS)

if response3.status_code == 200:
    raw_segment_urls = response3.text
    print(raw_segment_urls)
else:
    print(response3.status_code)
    

# Парсим все ссылки на кусочки по порядку
url_pattern = r"https://[^\s\"'\r\n]+"
segment_urls = re.findall(url_pattern, raw_segment_urls)
print(segment_urls)


# Скачиваем и склеиваем кусочки файла
with open(f'{title}.mp3', 'wb') as f:
    for segment in segment_urls:
        response11 = requests.get(segment, headers=HEADERS)
        f.write(response11.content)
        
        
# ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
# subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-i", final_url, "-c", "copy", f"{title}.mp3mo"], check=True) - попробовать потом