from openai import OpenAI

def test_openai_stream():
    # 1. 构建client, OpenAI类对象
    client = OpenAI(
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    )

    # 2. 调用模型
    response = client.chat.completions.create(
        model="qwen3-max",
        messages=[
            {"role": "system", "content": "你是python编程专家，话很多"},
            {"role": "assistant", "content": "我是pythono编程专家，话很多，你要问什么？"},
            {"role": "user", "content": "请写一个python程序，打印出1到100的偶数"}
        ],
        stream=True,    # 开启流式输出功能
    )

    # 输出结果
    # print(response.choices[0].message.content)
    for chunk in response:
        print(chunk.choices[0].delta.content,
              end=" ",   # 每一段之间以空格隔开
              flush=True    # 刷新缓冲期，即时输出
              )

if __name__ == "__main__":
    test_openai_stream()