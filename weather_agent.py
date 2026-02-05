import os
from typing import Optional
from langchain_aws import ChatBedrock
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain.prompts import PromptTemplate
from tools import ALL_TOOLS

try:
    from langfuse.langchain import CallbackHandler
except ImportError:
    CallbackHandler = None


class WeatherAgent:
    def __init__(self, model_id: Optional[str] = None, region_name: Optional[str] = None, enable_langfuse: bool = True):
        self.model_id = model_id or os.getenv("BEDROCK_MODEL_ID", "anthropic.claude-3-sonnet-20240229-v1:0")
        self.region_name = region_name or os.getenv("AWS_REGION", "us-east-1")
        
        self.llm = ChatBedrock(model_id=self.model_id, region_name=self.region_name,
            model_kwargs={"temperature": 0.7, "max_tokens": 2048})
        
        self.chat_history = InMemoryChatMessageHistory()
        
        self.callbacks = []
        if enable_langfuse and CallbackHandler:
            handler = self._init_langfuse()
            if handler:
                self.callbacks.append(handler)
        
        self.agent_executor = self._create_agent()
    
    def _init_langfuse(self) -> Optional[CallbackHandler]:
        if not os.getenv("LANGFUSE_PUBLIC_KEY") or not os.getenv("LANGFUSE_SECRET_KEY"):
            return None
        try:
            return CallbackHandler()
        except:
            return None
    
    def _create_agent(self) -> AgentExecutor:
        template = """You are a helpful weather assistant.

Tools: {tools}

Format:
Question: the question
Thought: think about what to do
Action: [{tool_names}]
Action Input: input
Observation: result
... (repeat as needed)
Thought: I know the answer
Final Answer: the answer

Chat History: {chat_history}

Question: {input}
Thought: {agent_scratchpad}"""
        
        prompt = PromptTemplate.from_template(template)
        agent = create_react_agent(llm=self.llm, tools=ALL_TOOLS, prompt=prompt)
        return AgentExecutor(agent=agent, tools=ALL_TOOLS,
            verbose=True, handle_parsing_errors=True, max_iterations=5)
    
    def chat(self, message: str) -> str:
        try:
            # Get chat history as string for context
            history_str = ""
            if self.chat_history.messages:
                history_str = "\n".join([f"{msg.type}: {msg.content}" for msg in self.chat_history.messages[-6:]])
            
            response = self.agent_executor.invoke(
                {"input": message, "chat_history": history_str}, 
                config={"callbacks": self.callbacks}
            )
            
            # Store in chat history
            self.chat_history.add_user_message(message)
            self.chat_history.add_ai_message(response.get("output", "No response"))
            
            return response.get("output", "No response")
        except Exception as e:
            return f"Error: {str(e)}"
    
    def reset_memory(self):
        self.chat_history.clear()
