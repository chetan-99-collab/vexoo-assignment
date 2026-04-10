from datasets import load_dataset


def load_gsm8k():
    dataset = load_dataset("openai/gsm8k", "main")

    # ✅ Reduced dataset for faster training
    train_data = dataset["train"].select(range(500))
    test_data = dataset["test"].select(range(100))

    return train_data, test_data


def format_data(example):
    return {
        "text": f"Question: {example['question']}\nAnswer: {example['answer']}"
    }