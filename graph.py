from pathlib import Path
from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

from tools import extract_resume_text, classify_resume, extract_key_skills ,score_candidate

SYSTEM_PROMPT = Path("prompt2.md").read_text()

def build_graph():
    llm =  ChatOllama(model="gemma4:31b-cloud",temperature=0,num_gpu=1)
    
    tools = [
        extract_resume_text,
        classify_resume,
        extract_key_skills,
        score_candidate
    ]
    
    graph = create_react_agent(
        model=llm,
        tools=tools,
        prompt= SYSTEM_PROMPT,
        # memory_saver=MemorySaver(),
        # verbose=True,
        
    )
    return graph