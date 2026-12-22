from src.llm import generate_answer

question = "What is artificial intelligence?"

context = """
[S1]
Document: AI_Introduction.pdf
Page: 1
Artificial intelligence is a field of computer science
focused on creating systems that perform tasks
requiring human-like intelligence.
"""

print("Testing DocuMind AI with Ollama...")

answer = generate_answer(question, context)

print("\nDOCUMIND AI RESPONSE:")
print(answer)
