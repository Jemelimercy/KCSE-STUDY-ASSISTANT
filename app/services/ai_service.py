from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

class AIService:
    def __init__(self):
        # Now using local Llama 3 instead of Google Gemini
        # This connects to the Ollama engine you just pulled
        self.llm = ChatOllama(
            model="llama3",
            temperature=0.3
        )

    def get_tutor_response(self, question: str, context: str):
        """
        Uses Llama 3 to explain math concepts based on the KLB notes.
        """
        system_prompt = f"""
        You are 'Abby', a friendly and expert Kenyan High School Tutor. 
        Your goal is to help students excel in KCSE.
        
        Use the following pieces of retrieved context from KLB Textbooks to answer the question.
        
        CONTEXT FROM KLB NOTES:
        {context}
        """

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=question)
        ]

        response = self.llm.invoke(messages)
        return response.content