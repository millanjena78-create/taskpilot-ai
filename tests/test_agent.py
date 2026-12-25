
import pytest
from agent import agent


@pytest.mark.asyncio
async def test_agent_creates_task():

    result = await agent.ainvoke({
        "messages": [
            {
                "role": "user",
                "content": 'Create a task titled "Learn LangGraph" with description "Understand stateful workflows"'
            }
        ]
    })

    for message in result["messages"]:
        print("\nMessage type:", message.type)
        print("Content:", message.content)

        if hasattr(message, "tool_calls"):
            print("Tool calls:", message.tool_calls)

    final_response = result["messages"][-1].content

    print("\nFinal LLM Answer:")
    print(final_response)

    assert isinstance(final_response, str)
    assert final_response
