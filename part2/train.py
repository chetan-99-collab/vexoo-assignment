from transformers import TrainingArguments, Trainer
from dataset import load_gsm8k, format_data
from model import load_model


def tokenize_function(examples, tokenizer):
    tokens = tokenizer(
        examples["text"],
        truncation=True,
        padding="max_length",
        max_length=256   # ✅ reduced for speed
    )

    # ✅ Add labels
    tokens["labels"] = tokens["input_ids"].copy()

    return tokens


def train():
    train_data, _ = load_gsm8k()

    # Format dataset
    train_data = train_data.map(format_data)

    # Load model
    model, tokenizer = load_model()

    # Tokenize
    tokenized_data = train_data.map(
        lambda x: tokenize_function(x, tokenizer),
        batched=True
    )

    # ✅ IMPORTANT: set format for Trainer
    tokenized_data.set_format(
        type="torch",
        columns=["input_ids", "attention_mask", "labels"]
    )

    training_args = TrainingArguments(
        output_dir="../outputs",
        per_device_train_batch_size=2,
        num_train_epochs=1,
        max_steps=50,              # ✅ limit steps
        logging_steps=10,
        save_steps=25,
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_data,
    )

    trainer.train()


if __name__ == "__main__":
    train()