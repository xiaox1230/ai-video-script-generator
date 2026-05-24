import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv()

# DeepSeek客户端
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
# 页面标题
st.title("AI短视频脚本生成器")

# 输入区域
topic = st.text_input("输入视频主题")

style = st.selectbox(
    "选择视频风格",
    ["热血", "搞笑", "悬疑", "反转"]
)

duration = st.selectbox(
    "视频时长",
    ["15秒", "30秒", "60秒"]
)

# 按钮
if st.button("生成脚本"):

    with st.spinner("AI正在生成中..."):

        prompt = f"""
你是一个顶级短视频编剧。

请根据以下要求生成完整短视频脚本：

主题：{topic}
风格：{style}
时长：{duration}

输出内容：

1. 爆款标题
2. 开头钩子
3. 分镜脚本
4. 旁白文案
5. BGM建议
6. 结尾互动
"""

        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.8
        )

        result = response.choices[0].message.content

        st.success("生成完成！")

        st.write(result)