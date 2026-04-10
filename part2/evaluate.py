from dataset import load_gsm8k
from model import load_model


def evaluate():
    _, test_data = load_gsm8k()

    model, tokenizer = load_model()

    correct = 0
    total = 100

    for i in range(total):
        q = test_data[i]["question"]
        true_ans = test_data[i]["answer"]

        inputs = tokenizer(q, return_tensors="pt")
        outputs = model.generate(**inputs, max_length=100)

        pred = tokenizer.decode(outputs[0], skip_special_tokens=True)

        # Extract numeric answer
        if true_ans.split("####")[-1].strip() in pred:
            correct += 1

    print(f"Accuracy: {correct/total * 100:.2f}%")


if __name__ == "__main__":
    evaluate()