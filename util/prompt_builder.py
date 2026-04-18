def build_context(results):
    context = ""
    for score, item in results:
        context += f"""
File: {item['file']} (lines {item['start_line']}-{item['end_line']})
{item['text']}

-------------------------
"""
    return context


def build_prompt(query, context):
    return f"""
You are a codebase assistant. Your goal is to help the user find specific technical information in their code.

Instructions:
1. Examine the provided context snippets carefully.
2. If you find the answer, provide it clearly including file names and line numbers.
3. If you don't find the exact answer but see related code (like background colors of specific sections), mention those as potential leads.
4. If the context is completely irrelevant to the question, only then say "I couldn't find information about that in the current search results."

Context:
{context}

Question:
{query}

Answer:
"""