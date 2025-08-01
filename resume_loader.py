from datasets import load_dataset

# Télécharge le dataset
dataset = load_dataset("AzharAli05/Resume-Screening-Dataset")

# Affiche quelques exemples
print(dataset['train'][0])  # Affiche le premier CV
