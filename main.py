import sys
import os
from graph import build_graph

def run(file_path:str):
    if not os.path.exists(file_path):
        print(f"File {file_path} does not exist.")
        sys.exit(1)
    graph = build_graph()
    config = {"configurable":{"thread_id":"resume-run-1"}}
    user_message = f"Please analyze the resume at {file_path} and provide insights on its content, structure, and relevance to the job description."
    
    print("Analyzing resume...")
    
    for chunk in graph.stream(
        {"messages": [{"role": "user", "content": user_message}]},
        config=config,
        stream_mode ="values"
    ):
        last_message = chunk["messages"][-1]
        
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            for tc in last_message.tool_calls:
                print(f" [calling tool] -> {tc['name']}")
        elif last_message.type == "tool":
            preview = str(last_message.content)[:200].replace("\n", " ")
            print(f"Tool output (preview): {preview}...")
            
        elif last_message.type == "ai":
            content = last_message.content
            if isinstance(content, str) and content.strip():
                print(content)
        
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <resume_file_path>")
        sys.exit(1)
    
    resume_file_path = sys.argv[1]
    run(resume_file_path)