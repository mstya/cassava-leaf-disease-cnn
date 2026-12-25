import pandas as pd

def to_split_df(split_name, view):
    filepaths, labels = view.values(["filepath", "ground_truth.label"])
    split_df = pd.DataFrame({
        "filepath": filepaths,
        "label_idx": labels,
        "split": split_name,
    })
    return split_df