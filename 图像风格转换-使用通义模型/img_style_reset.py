import requests
from config import model_list,api_key
import os
import time
def get_taskid(img_url,code):
    headers = {
        'X-DashScope-Async': 'enable',
        'Authorization': 'Bearer ' + api_key,
        'Content-Type': 'application/json',
    }

    json_data = {
        'model': 'wanx-style-repaint-v1',
        'input': {
            'image_url': img_url,
            'style_index': code,
        },
    }

    response = requests.post(
        'https://dashscope.aliyuncs.com/api/v1/services/aigc/image-generation/generation',
        headers=headers,
        json=json_data,
    )
    task_id = response.json()['output']['task_id']
    print(task_id)
    return task_id

def get_new_img(img_url,code):
    task_id = get_taskid(img_url,code)
    headers = {
        'Authorization': 'Bearer ' + api_key,
    }

    response = requests.get(f'https://dashscope.aliyuncs.com/api/v1/tasks/{task_id}', headers=headers)
    if response.json()['output']['task_status']  == 'SUCCEEDED':
        print(response.json()['output']['results'])
        return
    else:
        time.sleep(100)
        response = requests.get(f'https://dashscope.aliyuncs.com/api/v1/tasks/{task_id}', headers=headers)
        print(response.json())
        return response.json()['output']['results']

img_url = 'https://i.imgur.com/vR68yh6.jpeg'

code_dic={'复古漫画':0,'3D童话':1,'二次元':2,'小清新':3,'未来科技':4,"国画古风":5,'将军百战':6,'炫彩卡通':7,'清雅国风':8,"喜迎新年":9}
for key,value in code_dic.items():
    url = get_new_img(img_url,value)
    print(key,':',url)
# if __name__ == '__main__':
#     get_new_img(img_url,0)
#     pass
