from drawing_tools import get_picture_from_response
import os
import threading
# 加载data中的图片
images = []
os.makedirs("./data", exist_ok=True)
for filename in os.listdir("./data"):
    if filename.endswith(".png") or filename.endswith(".jpg") or filename.endswith(".jpeg"):
        print(f"Loaded image: {filename}")
        images.append(filename)

print(f"Total images loaded: {len(images)}")

if __name__ == "__main__":
    # 图片占位符为<image>
    used_images = ["./data/sample1.png", ]  # 替换为实际图片路径
    prompt = "test<image>" # 这里的prompt可以根据需要进行修改，<image>会被替换为used_images中的图片进行处理
    threading_num = 3 # 线程数量
    threads = []
    for _ in range(threading_num):
        thread = threading.Thread(target=get_picture_from_response, args=(prompt, used_images))
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    print("All threads completed.")