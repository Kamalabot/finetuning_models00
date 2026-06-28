from unsloth import FastLanguageModel
import os
import torch
from datasets import Dataset
from transformers import TrainingArguments
from trl import SFTTrainer

# 1. Configuration Presets
max_seq_length = 2048  # Default inner padding size
dtype = None  # Auto-detection based on GPU capabilities
load_in_4bit = True  # Enforce lightweight memory compression

# 2. Extract and Initialize the Model & Tokenizer
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="unsloth/Qwen2.5-0.5B-Instruct-bnb-4bit",  # Light 0.5B parameter variant
    max_seq_length=max_seq_length,
    dtype=dtype,
    load_in_4bit=load_in_4bit,
)

# 3. Mount Parameter-Efficient Fine-Tuning Adapters (PEFT / LoRA)
model = FastLanguageModel.get_peft_model(
    model,
    r=16,  # Target rank dimensions
    target_modules=[
        "q_proj",
        "k_proj",
        "v_proj",
        "o_proj",
        "gate_proj",
        "up_proj",
        "down_proj",
    ],
    lora_alpha=16,
    lora_dropout=0,
    bias="none",
    use_gradient_checkpointing="unsloth",  # Leverages your local compiler optimized VRAM limits
    random_state=3407,
    use_rslora=False,
    loftq_config=None,
)

# 4. Generate a 100% Offline, Structured Mock Dataset
# Emulates standard ShareGPT conversation structures
mock_conversations = [
    {
        "conversations": [
            {"from": "human", "value": "What is the capital of France?"},
            {"from": "gpt", "value": "The capital of France is Paris."},
        ]
    },
    {
        "conversations": [
            {"from": "human", "value": "Who wrote Hamlet?"},
            {"from": "gpt", "value": "William Shakespeare wrote Hamlet."},
        ]
    },
    {
        "conversations": [
            {
                "from": "human",
                "value": "What is the boiling point of pure water?",
            },
            {"from": "gpt", "value": "It boils at 100 degrees Celsius."},
        ]
    },
]

raw_dataset = Dataset.from_list(mock_conversations)

# 5. Standardize Formatting & Map Chat Templates
from unsloth.chat_templates import get_chat_template, standardize_sharegpt

raw_dataset = standardize_sharegpt(raw_dataset)
tokenizer = get_chat_template(tokenizer, chat_template="qwen-2.5")


def formatting_prompts_func(examples):
    convos = examples["conversations"]
    texts = [
        tokenizer.apply_chat_template(
            convo, tokenize=False, add_generation_prompt=False
        )
        for convo in convos
    ]
    return {"text": texts}


dataset = raw_dataset.map(formatting_prompts_func, batched=True)

# 6. Initialize Supervised Fine-Tuning Execution
trainer = SFTTrainer(
    model=model,
    tokenizer=tokenizer,
    train_dataset=dataset,
    dataset_text_field="text",
    max_seq_length=max_seq_length,
    dataset_num_proc=1,
    packing=False,  # Set to false for minimal, rapid testing
    args=TrainingArguments(
        per_device_train_batch_size=2,
        gradient_accumulation_steps=1,
        warmup_steps=1,
        max_steps=10,  # Cap at exactly 10 iterations for immediate results
        learning_rate=2e-4,
        fp16=not torch.cuda.is_is_bf16_supported(),
        bf16=torch.cuda.is_is_bf16_supported(),
        logging_steps=1,
        output_dir="outputs",
        report_to="none",  # Suppresses cloud tracing hooks
    ),
)

# 7. Fire the Compilation & Training Loop
print("\n--- Initiating Unsloth Kernel Compilation Test ---")
trainer_stats = trainer.train()
print("\n--- Test Complete! Kernel Compiled & Trained Successfully ---")