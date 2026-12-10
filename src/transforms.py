import torch
from torchvision.transforms import v2

IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


def build_transforms(dataset_config):
    image_size = dataset_config["image_size"]
    augmentation = dataset_config["augmentation"]
    normalize = v2.Normalize(IMAGENET_MEAN, IMAGENET_STD)

    train_transform = v2.Compose([
        v2.RandomResizedCrop(image_size),
        v2.RandomHorizontalFlip(p=augmentation["random_horizontal_flip"]),
        v2.RandomRotation(degrees=augmentation["random_rotation"]),
        v2.ToImage(),
        v2.ToDtype(torch.float32, scale=True),
        normalize,
    ])
    eval_transform = v2.Compose([
        v2.Resize(dataset_config["eval_resize_size"]),
        v2.CenterCrop(image_size),
        v2.ToImage(),
        v2.ToDtype(torch.float32, scale=True),
        normalize,
    ])
    return train_transform, eval_transform
