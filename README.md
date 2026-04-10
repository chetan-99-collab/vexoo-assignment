1. README.md (READY TO SUBMIT)
# Vexoo Labs – AI Engineer Assignment

## Overview
This project implements:
1. A document ingestion system with a sliding window and Knowledge Pyramid
2. A reasoning model fine-tuning pipeline using GSM8K dataset

---

## Part 1: Document Ingestion System

### Approach
- Implemented a **2-page sliding window** using character-based chunking with overlap
- Built a **Knowledge Pyramid** with 4 levels:
  - Raw Text
  - Chunk Summary (first 2 sentences)
  - Category (rule-based)
  - Distilled Knowledge (keywords)

### Pipeline
Document → Sliding Window → Chunk Processing → Pyramid → Retrieval

### Retrieval
- Used fuzzy matching for semantic similarity
- Query is matched across all pyramid levels
- Top results returned based on score

---

## Part 2: GSM8K Training

### Dataset
- Used GSM8K dataset from Hugging Face
- Reduced dataset:
  - Train: 500 samples
  - Test: 100 samples

### Model
- Used GPT-2 (instead of LLaMA due to gated access)
- Applied LoRA for efficient fine-tuning

### Training
- Tokenization with max length 256
- Labels = input_ids for causal LM training
- Training limited to 50 steps for faster execution

### Evaluation
- Exact match on numeric answers

---

## Design Decisions

- Used character-based chunking for simplicity
- Used placeholder summarization to focus on architecture
- Used fuzzy matching instead of embeddings for lightweight design
- Used GPT-2 to simulate LLaMA pipeline

---

## How to Run

### Part 1
```bash
python -m part1.main
Part 2 (Training)
cd part2
python train.py
Part 2 (Evaluation)
python evaluate.py
Notes
Training reduced due to local compute constraints
Full pipeline design remains scalable

---

# 📄 2. ONE-PAGE REPORT (PUT IN `report.pdf` or `.docx`)

You can paste this into Word/PDF:

---

## 📝 Vexoo Labs Assignment – Summary

### 1. Document Ingestion + Knowledge Pyramid

The system uses a **2-page sliding window strategy** with overlapping chunks to preserve context. Each chunk is processed into a hierarchical **Knowledge Pyramid** consisting of:

- Raw Text  
- Chunk Summary (first 2 sentences)  
- Category (rule-based classification)  
- Distilled Knowledge (keywords)

This layered representation enables **multi-level retrieval**, improving robustness. Queries are matched using fuzzy similarity across all levels, and the highest scoring result is returned.

---

### 2. GSM8K Reasoning Model Training

The GSM8K dataset was used for training a reasoning model. Due to access restrictions on LLaMA models, **GPT-2** was used to simulate the fine-tuning pipeline.

Key steps:
- Data preprocessing with question-answer formatting  
- Tokenization with causal LM setup (labels = input_ids)  
- LoRA-based fine-tuning for efficiency  
- Training on a reduced subset (500 samples, 50 steps)  
- Evaluation using exact match accuracy  

---

### 3. Key Design Decisions

- Character-based sliding window for simplicity  
- Modular pipeline design for scalability  
- Lightweight similarity (fuzzy match) for fast retrieval  
- LoRA for memory-efficient fine-tuning  
- Reduced dataset to handle compute constraints  

---

### 4. Conclusion

The system demonstrates:
- End-to-end ingestion and retrieval pipeline  
- Hierarchical knowledge abstraction  
- Practical model fine-tuning approach  

It balances **performance, simplicity, and scalability**, aligning with real-world AI system design.

---

# 💡 3. BONUS ANSWER (VERY HIGH SCORING)

Add this in a separate file or README section:

---

## Reasoning-Aware Adapter Design

I would design a **routing layer** that dynamically selects reasoning strategies based on query type.

### Architecture


User Query → Classifier → Routing Layer → Specialized Module → Response


### Components

1. **Query Classifier**
   - Detects type:
     - Math
     - Legal
     - General knowledge

2. **Routing Layer**
   - Routes query to appropriate module

3. **Specialized Modules**
   - Math → step-by-step reasoning
   - Legal → retrieval + structured answers
   - General → semantic search

4. **Fallback Layer**
   - Default response if classification fails

---

### Example Logic

```python
def route_query(query):
    if "calculate" in query or "sum" in query:
        return math_module(query)
    elif "law" in query:
        return legal_module(query)
    else:
        return general_module(query)
Design Benefits
Modular and extensible
Improves reasoning accuracy
Enables domain-specific optimization
Easy to scale with new modules
📦 4. FINAL SUBMISSION

Create zip:

chetan_vexoo_assignment.zip

Include:

part1/
part2/
data/
README.md
report.pdf
requirements.txt