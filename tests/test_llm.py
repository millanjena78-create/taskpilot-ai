import pytest
from llm import llm


@pytest.mark.asyncio
async def test_groq_connection():
    response = await llm.ainvoke(
        "Reply with exactly: TaskPilot AI connected"
    )

    assert response.content
    assert isinstance(response.content, str)
    assert "TaskPilot AI connected" in response.content
