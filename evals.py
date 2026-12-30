from agent import ask

# print("RETURNED:", answer)
question = "Which team has the most wins so far, and what's their record against Portland?"
expected = "1-1"

def is_correct(expected, answer):
    answer = answer.replace("–", "-")
    return expected in answer

n_true = 0

for i in range(5):
    answer = ask(question)
    if is_correct(expected, answer):
        n_true += 1

print(f"CORRECT: {n_true} out of 5")
