from openai import OpenAI

# 1. 构建client, OpenAI类对象
client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

# 2. 调用模型
response = client.chat.completions.create(
    model="qwen3-max",
    messages=[
        {"role": "system", "content": "你是python编程专家，风格干练，话不多"},
        {"role": "assi", "content": "请写一个python程序，打印出1到100的偶数"},
        {"role": "user", "content": "请写一个python程序，打印出1到100的偶数"}
    ],
    stream=True,
)
    ],
)