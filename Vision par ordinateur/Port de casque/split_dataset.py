"""
Script pour diviser automatiquement le dataset en train/val
"""
import os
import shutil
from pathlib import Path
import random

def split_dataset(train_ratio=0.8, seed=42):
    """
    Divise le dataset en train et validation
    
    Args:
        train_ratio: Proportion pour l'entraînement (défaut: 0.8 = 80%)
        seed: Graine aléatoire pour la reproductibilité
    """
    print("=" * 60)
    print("DIVISION DU DATASET EN TRAIN/VAL")
    print("=" * 60)
    
    # Définir les chemins
    base_path = Path("dataset")
    
    # Option 1 : Si toutes les images sont dans train/images
    source_images = base_path / "train" / "images"
    source_labels = base_path / "train" / "labels"
    
    # Option 2 : Si les images sont dans un dossier "all"
    all_images = base_path / "all" / "images"
    all_labels = base_path / "all" / "labels"
    
    # Détecter où sont les images
    if all_images.exists() and len(list(all_images.glob("*.jpg")) + list(all_images.glob("*.png"))) > 0:
        print("\n📁 Images trouvées dans 'all/images'")
        source_images = all_images
        source_labels = all_labels
        use_all_folder = True
    elif source_images.exists():
        print("\n📁 Images trouvées dans 'train/images'")
        use_all_folder = False
    else:
        print("\n❌ Erreur : Aucune image trouvée!")
        print("   Placez vos images dans 'dataset/train/images' ou 'dataset/all/images'")
        return
    
    # Lister toutes les images
    image_files = list(source_images.glob("*.jpg")) + list(source_images.glob("*.png"))
    
    if len(image_files) == 0:
        print("\n❌ Aucune image trouvée!")
        return
    
    print(f"\n📊 Total d'images trouvées : {len(image_files)}")
    
    # Mélanger de manière reproductible
    random.seed(seed)
    random.shuffle(image_files)
    
    # Calculer les indices de division
    split_idx = int(len(image_files) * train_ratio)
    train_images = image_files[:split_idx]
    val_images = image_files[split_idx:]
    
    print(f"   • Train : {len(train_images)} images ({len(train_images)/len(image_files)*100:.1f}%)")
    print(f"   • Val : {len(val_images)} images ({len(val_images)/len(image_files)*100:.1f}%)")
    
    # Créer les dossiers de destination
    train_dest_images = base_path / "train" / "images"
    train_dest_labels = base_path / "train" / "labels"
    val_dest_images = base_path / "val" / "images"
    val_dest_labels = base_path / "val" / "labels"
    
    train_dest_images.mkdir(parents=True, exist_ok=True)
    train_dest_labels.mkdir(parents=True, exist_ok=True)
    val_dest_images.mkdir(parents=True, exist_ok=True)
    val_dest_labels.mkdir(parents=True, exist_ok=True)
    
    # Déplacer les fichiers d'entraînement
    print("\n📦 Déplacement des fichiers d'entraînement...")
    moved_train = 0
    moved_val = 0
    
    for img_file in train_images:
        # Déplacer l'image
        dest_img = train_dest_images / img_file.name
        if not dest_img.exists():
            shutil.copy2(img_file, dest_img)
        
        # Déplacer l'annotation correspondante
        label_file = source_labels / (img_file.stem + ".txt")
        if label_file.exists():
            dest_label = train_dest_labels / label_file.name
            if not dest_label.exists():
                shutil.copy2(label_file, dest_label)
            moved_train += 1
        else:
            print(f"   ⚠️  Pas d'annotation trouvée pour {img_file.name}")
    
    # Déplacer les fichiers de validation
    print("\n📦 Déplacement des fichiers de validation...")
    for img_file in val_images:
        # Déplacer l'image
        dest_img = val_dest_images / img_file.name
        if not dest_img.exists():
            shutil.copy2(img_file, dest_img)
        
        # Déplacer l'annotation correspondante
        label_file = source_labels / (img_file.stem + ".txt")
        if label_file.exists():
            dest_label = val_dest_labels / label_file.name
            if not dest_label.exists():
                shutil.copy2(label_file, dest_label)
            moved_val += 1
        else:
            print(f"   ⚠️  Pas d'annotation trouvée pour {img_file.name}")
    
    print("\n" + "=" * 60)
    print("✅ DIVISION TERMINÉE!")
    print("=" * 60)
    print(f"\n📊 Résumé :")
    print(f"   • Images d'entraînement : {moved_train}")
    print(f"   • Images de validation : {moved_val}")
    print(f"   • Total : {moved_train + moved_val}")
    
    if moved_train + moved_val < len(image_files):
        print(f"\n⚠️  Attention : {len(image_files) - (moved_train + moved_val)} images sans annotations")
    
    print("\n💡 Vérifiez maintenant avec : python check_dataset.py")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Diviser le dataset en train/val")
    parser.add_argument("--train-ratio", type=float, default=0.8, 
                       help="Proportion pour l'entraînement (défaut: 0.8)")
    parser.add_argument("--seed", type=int, default=42,
                       help="Graine aléatoire (défaut: 42)")
    
    args = parser.parse_args()
    
    split_dataset(train_ratio=args.train_ratio, seed=args.seed)


