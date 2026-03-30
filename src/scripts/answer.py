from scripts.retrieve import Retriever
from util.llm import answer_question

retriever = Retriever()

def run_query(question: str):
    contexts = retriever.retrieve(question)
    answer = answer_question(question, contexts)
    return answer, contexts