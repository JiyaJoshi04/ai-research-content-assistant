def generate_research(topic):
    with open("prompts/research_prompt.txt", "r") as f:
        prompt = f.read().format(topic=topic)

    print("COPY THIS PROMPT INTO CHATGPT:\n")
    print(prompt)

if __name__ == "__main__":
    topic = input("Enter research topic: ")
    generate_research(topic)
