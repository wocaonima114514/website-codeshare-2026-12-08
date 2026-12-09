'''
from ollama import chat
model='deepseek-r1:7b'
message=[]
def getResponse(user,message):
    print("\n\n\n\n\n")
    print("Thinking...")
    response = chat(model=model, messages=message)
    print("\n\n\n\n\n")
    C =response.message.content
    print(C)



while(True):
    user = input("")
    temp_dict = {"role":"user","content":user}
    message.append(temp_dict)
    getResponse(user,message)
'''

from ollama import chat

model = 'deepseek-r1:7b'

# 创建一个空列表，用来保存对话历史
messages = []

def getResponse(user, messages):
    print("\nThinking...\n")

    # 保存用户当前的消息
    messages.append({
        'role': 'user',
        'content': user})

    # 将完整的对话历史发送给 AI
    response = chat(
        model=model,
        messages=messages
    )

    # 获取 AI 的回答
    answer = response.message.content

    # 打印 AI 的回答
    print("AI:", answer)

    # 将 AI 的回答也保存到对话历史
    messages.append({
        'role': 'assistant',
        'content': answer})


# 持续对话
while True:
    user = input("\nYou: ")
    getResponse(user, messages)

'''    
chat() 函数的 messages 参数要求的是一个列表，里面可以包含多个字典，而不是单独一个字典。

这里主要是为了支持 多轮对话
虽然目前只有一个字典，但它实际上可以存放多个消息。

例如：


python
message = [
    {'role': 'user', 'content': '你好'},
    {'role': 'assistant', 'content': '你好！有什么可以帮你？'},
    {'role': 'user', 'content': '你叫什么名字？'}
]

role

消息发送者的身份

content

消息的具体内容

常见的 role 有：

user：用户发送的消息。

assistant：AI 返回的消息。

system：给 AI 设置行为规则的消息。
'''
