from torchvision import transforms

IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


def build_transforms(dataset_config):
    image_size = dataset_config["image_size"]
    augmentation = dataset_config["augmentation"]
    to_tensor = transforms.ToTensor()
    normalize = transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD)

    train_transform = transforms.Compose([
        transforms.RandomResizedCrop(image_size),
        transforms.RandomHorizontalFlip(p=augmentation["random_horizontal_flip"]),
        transforms.RandomRotation(degrees=augmentation["random_rotation"]),
        to_tensor,
        normalize,
    ])
    eval_transform = transforms.Compose([
        transforms.Resize(dataset_config["eval_resize_size"]),
        transforms.CenterCrop(image_size),
        to_tensor,
        normalize,
    ])
    return train_transform, eval_transform
