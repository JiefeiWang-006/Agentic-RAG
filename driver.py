import agentic_rag
from langchain_core.messages import AIMessage, ToolMessage, HumanMessage
config = {"configurable": {"thread_id": "test_session"}}
while True:
    user_input = input("Your input：")
    if user_input == "exit":
        break
    result = agentic_rag.graph.invoke({ "messages": [HumanMessage(content=user_input)],
                        "session_id": "test_session",
                        "docs": [],
                       "retry_count": 0
       },
                         config = config)
    
    print(result["messages"][-1].content)
