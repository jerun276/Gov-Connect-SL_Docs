# **AI Training Guide (English-first MVP, Multilingual Later)**

---

## **Step 0 – Define your AI tasks**

Before touching the model, decide what you want it to do.

For this university prototype:

- Phase 1: **English-only** (synthetic dataset)
- Phase 2: Add **Sinhala + Tamil** (switch to multilingual model)

1. **Complaint category classification** (multi-class)
2. **Abuse/spam detection** (binary)
3. Optional later: **confidence scoring**, routing recommendations

**Example categories**:

| Category ID | Category Name        |
| ----------- | -------------------- |
| 0           | Corruption / Bribery |
| 1           | Negligence           |
| 2           | Fraud / Scam         |
| 3           | Abuse of Power       |
| 4           | Service Delay        |
| 5           | Infrastructure Issue |
| 6           | Other                |

---

## **Step 1 – Environment setup**

### **1.1 Install Python packages**

```bash
pip install transformers torch sentencepiece pandas scikit-learn
```

- `transformers`: Hugging Face library
- `torch`: PyTorch backend
- `sentencepiece`: Tokenizer for XLM-R
- `pandas/scikit-learn`: Data handling & metrics

---

### **1.2 Decide CPU/GPU usage**

- **CPU-only**: Minimum 8 GB RAM, recommended 16–32 GB
- **GPU**: Faster fine-tuning, especially for batch sizes >8

**CPU optimization:**

```python
import torch
torch.set_num_threads(4)  # control number of CPU cores
```

---

## **Step 2 – Choose and download the base model**

### **2.1 Phase 1 (English-only MVP) – Using Transformers (recommended)**

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification

tokenizer = AutoTokenizer.from_pretrained("roberta-base")
model = AutoModelForSequenceClassification.from_pretrained(
    "roberta-base",
    num_labels=7  # match your complaint categories
)
```

> ✅ For English-first, `roberta-base` is smaller and faster to fine-tune than multilingual models.

---

### **2.2 Phase 2 (Sinhala + Tamil + English) – Switch to XLM-RoBERTa**

When you expand to Sinhala and Tamil, switch the base model to XLM-R:

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification

tokenizer = AutoTokenizer.from_pretrained("xlm-roberta-base")
model = AutoModelForSequenceClassification.from_pretrained(
    "xlm-roberta-base",
    num_labels=7
)
```

### **2.3 Optional manual download (XLM-R)**

- Go to: [https://huggingface.co/FacebookAI/xlm-roberta-base](https://huggingface.co/FacebookAI/xlm-roberta-base)
- Only needed if offline
- Required files:

  - `model.safetensors` (weights)
  - `config.json`
  - `sentencepiece.bpe.model`
  - `tokenizer.json`
  - `tokenizer_config.json`

---

## **Step 3 – Prepare your dataset**

### **3.1 Collect complaints (synthetic for now)**

- Sources:

  - Manually written synthetic samples
- Minimum MVP dataset: ~1,000–3,000 complaints

### **3.2 Label your data**

Each entry should include.

For Phase 1 (English-only), you can fix `language` to `en`.

```json
{
  "text": "Complaint text here...",
  "language": "en",
  "category": 0,          # numeric label
  "is_abuse": false       # binary label
}
```

- Use 2 reviewers to ensure accuracy
- Resolve disagreements manually

### **3.3 Split data**

- Training: 80%
- Validation: 10%
- Test: 10%
- Stratify by category

### **3.4 Preprocess text**

- Unicode normalization
- Remove junk symbols
- Keep code-mixed words (later, when you add Sinhala/Tamil)
- Keep sequence length ≤128 tokens for memory efficiency

---

## **Step 4 – Fine-tune**

### **4.1 Load pre-trained model with classification head**

```python
from transformers import AutoModelForSequenceClassification

model = AutoModelForSequenceClassification.from_pretrained(
    "roberta-base",
    num_labels=7  # complaint categories
)
```

- For **abuse detection**, create a separate binary classification head if needed

---

### **4.2 Prepare dataset for PyTorch**

```python
from torch.utils.data import Dataset, DataLoader

class ComplaintDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_len=128):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        encoding = self.tokenizer(
            self.texts[idx],
            padding='max_length',
            truncation=True,
            max_length=self.max_len,
            return_tensors='pt'
        )
        item = {key: val.squeeze(0) for key, val in encoding.items()}
        item['labels'] = torch.tensor(self.labels[idx])
        return item
```

---

### **4.3 Training loop (CPU friendly)**

```python
from torch.utils.data import DataLoader
from torch.optim import AdamW
import torch

train_loader = DataLoader(train_dataset, batch_size=4, shuffle=True)
optimizer = AdamW(model.parameters(), lr=2e-5)

device = torch.device("cpu")  # or "cuda" for GPU
model.to(device)
model.train()

for epoch in range(3):
    for batch in train_loader:
        optimizer.zero_grad()
        input_ids = batch['input_ids'].to(device)
        attention_mask = batch['attention_mask'].to(device)
        labels = batch['labels'].to(device)
        outputs = model(input_ids, attention_mask=attention_mask, labels=labels)
        loss = outputs.loss
        loss.backward()
        optimizer.step()
    print(f"Epoch {epoch} finished")
```

- **Batch size 4–8** recommended on CPU
- **3–5 epochs** usually enough for small datasets

---

## **Step 5 – Evaluate model**

```python
from sklearn.metrics import classification_report

model.eval()
preds = []
true_labels = []

with torch.no_grad():
    for batch in val_loader:
        input_ids = batch['input_ids'].to(device)
        attention_mask = batch['attention_mask'].to(device)
        labels = batch['labels'].to(device)
        outputs = model(input_ids, attention_mask=attention_mask)
        predictions = torch.argmax(outputs.logits, dim=-1)
        preds.extend(predictions.cpu().numpy())
        true_labels.extend(labels.cpu().numpy())

print(classification_report(true_labels, preds))
```

- Phase 1: evaluate on English only
- Phase 2: evaluate per language (Sinhala, Tamil, English, mixed)
- Adjust model with additional fine-tuning if needed

---

## **Step 6 – Inference / Deployment**

### **6.1 Basic inference**

```python
text = "The officer is abusing power and delaying the service without reason"
encoding = tokenizer(text, return_tensors='pt', truncation=True, max_length=128)
outputs = model(**encoding)
prediction = torch.argmax(outputs.logits, dim=-1)
print("Predicted category:", prediction.item())
```

---

### **6.2 Routing to department**

- Combine **predicted category + location**
- Use a **rule-based mapping table**
- Low-confidence predictions → moderation queue

---

### **6.3 CPU optimization**

- Use `model.eval()`
- Wrap inference in `torch.no_grad()`
- Limit sequence length to 128–256
- Optionally convert to **ONNX** for faster CPU inference

---

## **Step 7 – Iterative improvement**

1. Collect new complaints and moderator feedback
2. Add new data to dataset
3. Retrain/fine-tune periodically (monthly/quarterly)
4. Monitor performance by language
5. Add abuse detection for new patterns

---

## **Step 8 – Infrastructure & storage**

### **Storage**

- Model: 1.12 GB
- Tokenizer + cache: ~0.5 GB
- Training dataset: 0.1–1 GB
- Logs/analytics: depends on usage

### **CPU server recommendation**

- RAM: 16–32 GB
- CPU cores: 4+
- Disk: 10 GB+

### **Optional GPU**

- Batch size 16–32
- Fine-tuning much faster

---

## ✅ **Step 9 – Summary**

1. Define NLP tasks
2. Install environment (Python + Transformers + Torch)
3. Download a base model (Phase 1: English-only, Phase 2: multilingual)
4. Collect & label synthetic data (Phase 1: English)
5. Preprocess & split dataset
6. Fine-tune model (category + abuse)
7. Evaluate (Phase 1: English, Phase 2: per language)
8. Deploy inference API (CPU or GPU)
9. Route complaints with rules + model prediction
10. Iterate with new data and monitor

---

If you want, I can **draw a full architecture diagram** for your system showing:

- User → Submission → Preprocessing → XLM-R → Rule engine → Department
- Including **CPU considerations**, **moderation queue**, and **analytics dashboard**

This will make it much easier to **implement and pitch**.

Do you want me to do that next?
