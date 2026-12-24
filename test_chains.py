
# from studybuddy.chains import explain_chain

# result = explain_chain.invoke({
#     "level": "college",
#     "topic": "embeddings"
# })

# print(result)


from studybuddy.chains import study_chain

topics = [
    {"level": "college", "topic": "tokens"},
    {"level": "college", "topic": "temperature"},
    {"level": "college", "topic": "context window"}
]

results = study_chain.batch(topics)

for topic, result in zip(topics, results):
    print("\nTopic:", topic["topic"])
    print(result)
    print("-" * 50)

