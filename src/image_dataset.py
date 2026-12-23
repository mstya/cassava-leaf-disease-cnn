import pandas as pd
from PIL import Image
from torch.utils.data import Dataset

class ImageClassificationDataset(Dataset):

    def __init__(self, csv_file, transform=None, image_names_to_exclude = None):
        self.data = pd.read_csv(csv_file)

        # print(self.data.head())
        # print(len(self.data))
        if not image_names_to_exclude is None:
            self.data = self.data[~self.data['filepath'].isin(image_names_to_exclude)]
        # print(len(self.data))

        self.transform = transform

    def __len__(self):
        return len(self.data)

    def __getitem__(self, index):
        row = self.data.iloc[index]

        image = Image.open(row["filepath"]).convert("RGB")
        label = int(row["label_idx"])

        if self.transform:
            image = self.transform(image)

        return image, label