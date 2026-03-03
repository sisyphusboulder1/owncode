import json
from typing import List, Dict, Any
from llm_client import LLMClient
from tools.base import Tool
from history import HistoryManager

class Agent:
    def __init__(self, llm_client: LLMClient, tools: List[Tool]):
        self.llm_client = llm_client
        self.tools = {t.name: t for t in tools}
        system_prompt = "You are a helpful, autonomous AI agent running in a terminal. You can use tools to interact with the file system and execute commands."
        self.history = HistoryManager(system_prompt=system_prompt)

    def add_user_message(self, message: str):
        self.history.add_message({"role": "user", "content": message})

    def run_step(self) -> Dict[str, Any]:
        """
        Executes one step of the agent loop.
        Sends history to LLM, parses response, executes tools if necessary, and returns the result.
        """
        # 1. Think
        openai_tools = [t.to_openai_schema() for t in self.tools.values()]
        
        response = self.llm_client.chat_completion(
            messages=self.history.get_messages(),
            tools=openai_tools
        )

        message = response["choices"][0]["message"]
        
        # Append the assistant's message to history
        self.history.add_message(message)

        # 2. Act
        if "tool_calls" in message and message["tool_calls"]:
            results = []
            for tool_call in message["tool_calls"]:
                tool_name = tool_call["function"]["name"]
                tool_args_str = tool_call["function"]["arguments"]
                tool_call_id = tool_call["id"]
                
                try:
                    tool_args = json.loads(tool_args_str)
                except json.JSONDecodeError:
                    tool_args = {}

                print(f"[Act] Executing tool {tool_name} with args: {tool_args}")
                
                # Fetch output from execution
                if tool_name in self.tools:
                    tool_output = self.tools[tool_name].execute(**tool_args)
                else:
                    tool_output = f"Error: Tool {tool_name} not found."
                
                # 3. Observe
                results.append({
                    "role": "tool",
                    "tool_call_id": tool_call_id,
                    "name": tool_name,
                    "content": tool_output
                })
            
            self.history.extend_messages(results)
            # Indicate we should run another step to let the LLM process the tool output
            return {"status": "tool_calls", "results": results}
        
        # The LLM just returned a text response
        return {"status": "message", "content": message.get("content")}

    def chat_loop(self, user_prompt: str):
        """
        Loops the agent execution until the agent responds with a final text message.
        """
        self.add_user_message(user_prompt)
        
        while True:
            result = self.run_step()
            if result["status"] == "message":
                return result["content"]
            # Otherwise it's "tool_calls" and it will loop again
