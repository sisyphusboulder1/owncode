from typing import Dict, Any, Callable, List
import json

class Tool:
    def __init__(
        self, 
        name: str, 
        description: str, 
        parameters: Dict[str, Any], 
        execute_fn: Callable[..., Any]
    ):
        self.name = name
        self.description = description
        self.parameters = parameters
        self.execute_fn = execute_fn

    def to_openai_schema(self) -> Dict[str, Any]:
        """
        Convert the tool's definition to the JSON schema format expected by OpenAI-compatible APIs.
        """
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": {
                    "type": "object",
                    "properties": self.parameters,
                    # Simplified: assuming all parameters are required
                    "required": list(self.parameters.keys()) 
                }
            }
        }

    def execute(self, **kwargs) -> str:
        """
        Execute the tool with the given arguments. Returns the output as a string.
        """
        try:
            result = self.execute_fn(**kwargs)
            return json.dumps(result) if isinstance(result, (dict, list)) else str(result)
        except Exception as e:
            return f"Error executing tool {self.name}: {str(e)}"
