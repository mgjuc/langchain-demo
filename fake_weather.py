from langchain_core.tools import tool
from langchain.agents import create_agent
# 尝试路径 A (社区标准路径)
from langchain_community.chat_models.tongyi import ChatTongyi


# 推荐使用 ChatTongyi，它是目前维护最稳的版本，底层同样调用 DashScope
model = ChatTongyi(
    model="qwen-max",
)


# 2. 定义自定义工具 (New Syntax)
@tool
def get_weather(city: str):
    """查询指定城市的实时天气情况。"""
    # 这里是模拟返回，实际可对接 API
    if "北京" in city:
        return "晴天，25°C"
    return "多云，20°C"


tools = [get_weather]

# 3. 创建 Agent 执行器 (代替旧版的 AgentExecutor)
# 在最新版中，create_react_agent 会自动处理 Prompt 和 Tool Calling 逻辑
agent_executor = create_agent(model, tools)


# 4. 执行并流式输出结果
def run_agent(query: str):
    inputs = {"messages": [("user", query)]}
    for event in agent_executor.stream(inputs, stream_mode="values"):
        # 获取最后一条消息
        last_message = event["messages"][-1]

        # 区分输出类型（助手回复 or 工具调用）
        if last_message.type == "ai" and last_message.content:
            print(f"Qwen: {last_message.content}")
        elif last_message.type == "tool":
            print(f"工具返回: {last_message.content}")


# 测试
run_agent("北京今天天气怎么样？")