import os
# from langchain_classic.schema import HumanMessage
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

from groq import Groq
from langchain_groq import ChatGroq
load_dotenv()

OPENAI_API_KEY= os.getenv('GROK_API_KEY')
client = Groq(api_key=OPENAI_API_KEY)
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROK_API_KEY"),
    temperature=0.7
)

class WaterIntakeAgent():
    def __init__(self):
        
        self.history = []

    def analyze_intake(self, intake_ml):
        prompt = f"""
you are a hydartion assitant. The user has consumed {intake_ml} ml of water today.
provide a hydration status and suggest if they need to drunk more water
"""
        response = llm.invoke([HumanMessage(content=prompt)])
        return response.content
if __name__ == "__main__":
    agent = WaterIntakeAgent()
    intake = 1500
    feedback = agent.analyze_intake(intake)
    print(f"Hydration anaylyze : {feedback}")

    








# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# llm = client.chat.completions.create(
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "Explain recursion in one paragraph."},
#     ],
#     temperature=0.7,
#     max_tokens=500,
# )
# print(llm.choices[0].message.content)


    








# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# llm = client.chat.completions.create(
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "Explain recursion in one paragraph."},
#     ],
#     temperature=0.7,
#     max_tokens=500,
# )
# print(llm.choices[0].message.content)
