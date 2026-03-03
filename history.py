from typing import List, Dict, Any

class HistoryManager:
    def __init__(self, system_prompt: str, max_messages: int = 20):
        self.system_prompt = system_prompt
        self.max_messages = max_messages
        self.messages: List[Dict[str, Any]] = [
            {"role": "system", "content": system_prompt}
        ]

    def add_message(self, message: Dict[str, Any]):
        self.messages.append(message)
        self._truncate()

    def extend_messages(self, messages: List[Dict[str, Any]]):
        self.messages.extend(messages)
        self._truncate()

    def get_messages(self) -> List[Dict[str, Any]]:
        return self.messages

    def _truncate(self):
        """
        Truncate history to fit within max_messages while always preserving the system prompt.
        Ensures we don't accidentally split a tool call and its corresponding tool response.
        """
        if len(self.messages) <= self.max_messages + 1:
            return
            
        system_msg = self.messages[0]
        recent_msgs = self.messages[-(self.max_messages):]
        
        # We need to make sure the oldest kept message is not a "tool" role
        # because a tool role must follow a tool_call from the assistant.
        # If the first recent message is a tool response, drop messages until it's not.
        while len(recent_msgs) > 0 and recent_msgs[0].get("role") == "tool":
            recent_msgs.pop(0)
            
        self.messages = [system_msg] + recent_msgs
