from config.settings import settings
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from tools.email_tool import send_email
from tools.search_properties_tool import search_properties


class LLMClient:
    #we bring the llm client here so that we can use it in other parts of the application
    @staticmethod
    def get_llm_client(provider: str = None, model: str = None):
        if provider is None:
            provider = settings.DEFAULT_LLM_PROVIDER

        if provider.lower() == "openai":
            llm_client = ChatOpenAI(
                model=model or settings.OPEN_AI_DEFAULT_MODEL,
                openai_api_key=settings.OPENAI_API_KEY,
            )
            return llm_client.bind_tools([search_properties,send_email])
        elif provider.lower() == "anthropic":
            llm_client = ChatAnthropic(
                model=model or settings.ANTHROPIC_DEFAULT_MODEL,
                anthropic_api_key=settings.ANTHROPIC_API_KEY,
            )
            return llm_client.bind_tools([search_properties,send_email]) 
        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")

    @staticmethod
    def get_tools():
        # external mcp auth
        # get their tools
        return [ search_properties,send_email]