# Colab Fine-Tuning Guide (English-first Complaint Classifier)

This guide provides complete, copy/paste-ready steps and code cells to fine-tune an English complaint classifier in **Google Colab** using **`roberta-base`**. It uses a **synthetic dataset** (you can edit/add more samples) and saves the trained model to **Google Drive**.

This is an optional guide for a self-trained model approach. The current prototype plan uses the OpenAI API for scoring, so this guide is not required for the MVP.

## What you will build

- Fine-tuned text classifier: `roberta-base` -> 7 complaint categories
- Train/validation split + evaluation report
- Saved model + tokenizer in Google Drive
- Simple inference function

## Prerequisites

- A Google account
- A Google Drive with a folder you can write into

## Step 1: Create a new Colab notebook

1. Open <https://colab.research.google.com/>
2. Click **New Notebook**
3. (Optional) **Runtime** -> **Change runtime type** -> select **GPU**

## Step 2: Mount Google Drive (save model outputs)

Create a new code cell and run:

```python
from google.colab import drive

drive.mount('/content/drive')
```

Set an output folder:

```python
import os

PROJECT_DIR = "/content/drive/MyDrive/GovConnectSL"
OUTPUT_DIR = os.path.join(PROJECT_DIR, "models", "complaint-category-roberta")

os.makedirs(OUTPUT_DIR, exist_ok=True)
print("Saving to:", OUTPUT_DIR)
```

## Step 3: Install libraries

Run:

```python
!pip -q install transformers datasets accelerate evaluate scikit-learn
```

## Step 4: Define your label set

Edit these labels to match your categories.

```python
LABELS = [
    "Corruption / Bribery",
    "Negligence",
    "Fraud / Scam",
    "Abuse of Power",
    "Service Delay",
    "Infrastructure Issue",
    "Other",
]

label2id = {name: i for i, name in enumerate(LABELS)}
id2label = {i: name for name, i in label2id.items()}

NUM_LABELS = len(LABELS)
print(NUM_LABELS, label2id)
```

## Step 5: Create a synthetic dataset (English)

You can start with this small dataset and expand it. More examples = better performance.

```python
from datasets import Dataset

data = [
    {"text": "The officer asked for a bribe to approve my document.", "label": label2id["Corruption / Bribery"]},
    {"text": "They demanded money to process my application.", "label": label2id["Corruption / Bribery"]},

    {"text": "The staff ignored my request and refused to help.", "label": label2id["Negligence"]},
    {"text": "No one is responding to repeated complaints for weeks.", "label": label2id["Negligence"]},

    {"text": "A company promised a service but took the money and disappeared.", "label": label2id["Fraud / Scam"]},
    {"text": "This looks like a scam related to a government project contract.", "label": label2id["Fraud / Scam"]},

    {"text": "The official threatened me and misused their authority.", "label": label2id["Abuse of Power"]},
    {"text": "They abused power to block my legal request.", "label": label2id["Abuse of Power"]},

    {"text": "My certificate is delayed for months without explanation.", "label": label2id["Service Delay"]},
    {"text": "The office keeps postponing the service again and again.", "label": label2id["Service Delay"]},

    {"text": "The road is damaged and unsafe near the school.", "label": label2id["Infrastructure Issue"]},
    {"text": "Street lights are not working in my area.", "label": label2id["Infrastructure Issue"]},

    {"text": "I want to report an issue that does not fit other categories.", "label": label2id["Other"]},
    {"text": "This is a general complaint.", "label": label2id["Other"]},
]

dataset = Dataset.from_list(data)
dataset
```

## Step 6: Train/validation split

```python
split = dataset.train_test_split(test_size=0.2, seed=42, stratify_by_column="label")
train_ds = split["train"]
val_ds = split["test"]
train_ds, val_ds
```

## Step 7: Load tokenizer + model

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_NAME = "roberta-base"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME,
    num_labels=NUM_LABELS,
    id2label=id2label,
    label2id=label2id,
)
```

## Step 8: Tokenize dataset

```python
MAX_LEN = 128

def tokenize_fn(batch):
    return tokenizer(batch["text"], truncation=True, max_length=MAX_LEN)

train_tok = train_ds.map(tokenize_fn, batched=True)
val_tok = val_ds.map(tokenize_fn, batched=True)

train_tok = train_tok.remove_columns(["text"])
val_tok = val_tok.remove_columns(["text"])

train_tok.set_format("torch")
val_tok.set_format("torch")
```

## Step 9: Metrics (accuracy + macro F1)

```python
import numpy as np
from sklearn.metrics import accuracy_score, f1_score

def compute_metrics(eval_pred):
    logits, labels = eval_pred
    preds = np.argmax(logits, axis=-1)
    return {
        "accuracy": accuracy_score(labels, preds),
        "macro_f1": f1_score(labels, preds, average="macro"),
    }
```

## Step 10: Training configuration

```python
from transformers import TrainingArguments

training_args = TrainingArguments(
    output_dir="/content/tmp_roberta_out",
    evaluation_strategy="epoch",
    save_strategy="epoch",
    learning_rate=2e-5,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=16,
    num_train_epochs=3,
    weight_decay=0.01,
    logging_steps=10,
    load_best_model_at_end=True,
    metric_for_best_model="macro_f1",
    greater_is_better=True,
    report_to="none",
)
```

Notes:

- If you get GPU memory errors, reduce `per_device_train_batch_size` to `4`.
- Increase dataset size for a meaningful model.

## Step 11: Train

```python
from transformers import Trainer, DataCollatorWithPadding

data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_tok,
    eval_dataset=val_tok,
    tokenizer=tokenizer,
    data_collator=data_collator,
    compute_metrics=compute_metrics,
)

trainer.train()
```

## Step 12: Evaluate + classification report

```python
from sklearn.metrics import classification_report

pred = trainer.predict(val_tok)
val_preds = np.argmax(pred.predictions, axis=-1)
val_labels = pred.label_ids

print(classification_report(val_labels, val_preds, target_names=LABELS, digits=4))
```

## Step 13: Save model + tokenizer to Google Drive

```python
trainer.save_model(OUTPUT_DIR)
tokenizer.save_pretrained(OUTPUT_DIR)
print("Saved to:", OUTPUT_DIR)
```

Your Drive folder will contain:

- `config.json`
- `model.safetensors` (or `pytorch_model.bin`)
- tokenizer files

## Step 14: Load saved model later (in Colab or locally)

```python
from transformers import pipeline

clf = pipeline(
    "text-classification",
    model=OUTPUT_DIR,
    tokenizer=OUTPUT_DIR,
    return_all_scores=True,
)

text = "My application has been delayed for months and nobody answers."
scores = clf(text)[0]

scores = sorted(scores, key=lambda x: x["score"], reverse=True)
print(scores[:3])
```

## Step 15 (Optional): Add an abuse/spam model

For the university prototype, keep it simple:

- Train a second binary classifier (`is_abuse`) using the same pipeline
- Or implement rule-based filters first (duplicate text, too short, profanity list)

## Step 16 (Optional): Move to Sinhala/Tamil later

When you start adding Sinhala/Tamil:

- Switch `MODEL_NAME` to `"xlm-roberta-base"`
- Extend your dataset with `si` and `ta` samples
- Re-run tokenization and training

## Common errors & fixes

- **CUDA out of memory**:
  - reduce batch size
  - reduce `MAX_LEN`
  - use fewer epochs

- **Very low accuracy**:
  - increase synthetic dataset size
  - keep labels balanced
  - remove duplicate samples

- **Drive not saving**:
  - confirm `drive.mount` succeeded
  - verify the output directory path
