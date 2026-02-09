from pywheels import get_answer
import os
import re
import requests
import base64
import time

#################################
# 配置模型
# 参考ideasearch.cn手册配置你的api_key并置于目录下
#################################
text_model = "gpt5-nano"
picture_model = "banana"
#################################

os.makedirs("./cache", exist_ok=True)

def get_picture_from_response(response: str) -> str:
    fig = get_answer(
        response,
        images=[],
        model=picture_model,
    )
    """
        目前支持两种格式的图片输出：
    1. base64格式：![](data:image/jpeg;base64,/
    2. URL格式：![](https://example.com/image.png)
    """

    print(fig[:500])
    pattern = "!\\[image\\]\\(data:image\\/jpeg;base64,([A-Za-z0-9+/=\\n]+)\\)"
    match = re.search(pattern, fig)
    if match:
        image_base64 = match.group(1)
        # 保存
        image_data = base64.b64decode(image_base64)
        timestamp = int(time.time())
        with open(f"./cache/image_{timestamp}.png", "wb") as img_file:
            img_file.write(image_data)
        print(f"Image saved to ./cache/image_{timestamp}.png")
    else:
        print("No base64 image data found in the response.")
        pattern_url = r'!\[image\]\((https://[^\)]+)\)'
        match_url = re.search(pattern_url, fig)
        if match_url:
            image_url = match_url.group(1)
            response = requests.get(image_url)
            if response.status_code == 200:
                timestamp = int(time.time())
                with open(f"./cache/image_{timestamp}.png", "wb") as img_file:
                    img_file.write(response.content)
                print(f"Image downloaded and saved to ./cache/image_{timestamp}.png")
            else:
                print("Failed to download the image.")
        else:
            print("No image URL found in the response.")

