import os
import shutil
import random
from pathlib import Path
from PIL import Image

# Paths
input_root = "/processed_dataset"
output_root = "/kaggle/working/processed_dataset_split"
splits = {'train': 400, 'valid': 50, 'test': 50}
modalities = ["CT", "CXR", "Cough sound"]
classes = ["Healthy", "Lungs Cancer", "Pneumonia", "covid"]

# Create output directories
for split in splits:
    for modality in modalities:
        for cls in classes:
            os.makedirs(os.path.join(output_root, split, modality, cls.replace(" ", "")), exist_ok=True)

# Split & rename images
for modality in modalities:
    for cls in classes:
        cls_clean = cls.replace(" ", "")
        input_folder = os.path.join(input_root, modality, cls_clean)
        all_images = list(Path(input_folder).glob("*.[jp][pn]g"))

        if len(all_images) < 500:
            raise ValueError(f"❌ Not enough images in {input_folder}. Found {len(all_images)}")

        random.shuffle(all_images)
        split_images = {
            'train': all_images[:splits['train']],
            'valid': all_images[splits['train']:splits['train'] + splits['valid']],
            'test': all_images[splits['train'] + splits['valid']:]
        }

        for split, img_paths in split_images.items():
            for idx, img_path in enumerate(img_paths, 1):
                img = Image.open(img_path).convert("RGB")
                new_name = f"{cls_clean}{idx}.jpg"
                save_path = os.path.join(output_root, split, modality, cls_clean, new_name)
                img.save(save_path)