import utiligagger as ug
import os

choices = os.listdir('dataset')
choices.sort()
for i, v in enumerate(choices):
    print(f'[{str(i)}] {v}')
choiceidx = int(input("Choose a dataset: "))
dataset_name = choices[choiceidx]
dataset = ug.get_file_contents(f'dataset/{dataset_name}')

REPLACEMENT = [
    ("/", ""),
    ("\"", ""),
    ("'", ""),
    ("...", " "),
    ("-", " "),
    ("-", " "),
    ("–", " "),
    (" ,", ","),
    (" .", "."),
    ("  ", " ")
]

dataset = dataset.replace("\n", " ")
for _ in range(dataset.count("(")):
    idx = dataset.find("(")
    idx2 = dataset.find(")")
    dataset = dataset[:idx] + dataset[(idx2 + 1):]

for _ in range(dataset.count("[")):
    idx = dataset.find("[")
    idx2 = dataset.find("]")
    dataset = dataset[:idx] + dataset[(idx2 + 1):]

dataset = ug.String.string_bulk_replace(dataset, REPLACEMENT)
dataset = ug.String.string_bulk_replace(dataset, REPLACEMENT)

ug.set_file_contents(f'dataset/cleansed-{dataset_name}', dataset)