"""
Script pour vérifier la structure et la validité du dataset avant l'entraînement
"""
import os
import yaml
from pathlib import Path

def check_dataset_structure():
    """
    Vérifie que la structure du dataset est correcte
    """
    print("=" * 60)
    print("VÉRIFICATION DE LA STRUCTURE DU DATASET")
    print("=" * 60)
    
    base_path = Path("dataset")
    config_file = base_path / "data.yaml"
    
    # Vérifier le fichier de configuration
    if not config_file.exists():
        print(f"\n❌ Erreur : Le fichier {config_file} n'existe pas!")
        return False
    
    print(f"\n✅ Fichier de configuration trouvé : {config_file}")
    
    # Charger la configuration
    try:
        with open(config_file, 'r') as f:
            config = yaml.safe_load(f)
    except Exception as e:
        print(f"\n❌ Erreur lors du chargement de {config_file}: {e}")
        return False
    
    # Vérifier les dossiers
    train_images = base_path / config['train']
    train_labels = base_path / "train" / "labels"
    val_images = base_path / config['val']
    val_labels = base_path / "val" / "labels"
    
    errors = []
    warnings = []
    
    # Vérifier train/images
    if not train_images.exists():
        errors.append(f"❌ Dossier manquant : {train_images}")
    else:
        train_img_count = len(list(train_images.glob("*.jpg")) + list(train_images.glob("*.png")))
        if train_img_count == 0:
            warnings.append(f"⚠️  Aucune image trouvée dans {train_images}")
        else:
            print(f"✅ Train images : {train_img_count} images trouvées")
    
    # Vérifier train/labels
    if not train_labels.exists():
        errors.append(f"❌ Dossier manquant : {train_labels}")
    else:
        train_label_count = len(list(train_labels.glob("*.txt")))
        if train_label_count == 0:
            warnings.append(f"⚠️  Aucune annotation trouvée dans {train_labels}")
        else:
            print(f"✅ Train labels : {train_label_count} annotations trouvées")
            
            # Vérifier que chaque image a une annotation correspondante
            if train_img_count > 0:
                missing_labels = []
                for img_file in train_images.glob("*.jpg"):
                    label_file = train_labels / (img_file.stem + ".txt")
                    if not label_file.exists():
                        missing_labels.append(img_file.name)
                for img_file in train_images.glob("*.png"):
                    label_file = train_labels / (img_file.stem + ".txt")
                    if not label_file.exists():
                        missing_labels.append(img_file.name)
                
                if missing_labels:
                    warnings.append(f"⚠️  {len(missing_labels)} images sans annotations correspondantes")
                    if len(missing_labels) <= 5:
                        for img in missing_labels[:5]:
                            warnings.append(f"     - {img}")
    
    # Vérifier val/images
    if not val_images.exists():
        errors.append(f"❌ Dossier manquant : {val_images}")
    else:
        val_img_count = len(list(val_images.glob("*.jpg")) + list(val_images.glob("*.png")))
        if val_img_count == 0:
            warnings.append(f"⚠️  Aucune image trouvée dans {val_images}")
        else:
            print(f"✅ Val images : {val_img_count} images trouvées")
    
    # Vérifier val/labels
    if not val_labels.exists():
        errors.append(f"❌ Dossier manquant : {val_labels}")
    else:
        val_label_count = len(list(val_labels.glob("*.txt")))
        if val_label_count == 0:
            warnings.append(f"⚠️  Aucune annotation trouvée dans {val_labels}")
        else:
            print(f"✅ Val labels : {val_label_count} annotations trouvées")
    
    # Vérifier le ratio train/val
    if train_img_count > 0 and val_img_count > 0:
        ratio = train_img_count / val_img_count
        if ratio < 3:
            warnings.append(f"⚠️  Ratio train/val faible ({ratio:.2f}). Recommandé : > 3")
        elif ratio > 10:
            warnings.append(f"⚠️  Ratio train/val élevé ({ratio:.2f}). Recommandé : ~4-8")
        else:
            print(f"✅ Ratio train/val : {ratio:.2f} (bon)")
    
    # Vérifier le format des annotations
    if train_label_count > 0:
        print("\n🔍 Vérification du format des annotations...")
        sample_label = list(train_labels.glob("*.txt"))[0]
        try:
            with open(sample_label, 'r') as f:
                lines = f.readlines()
                if lines:
                    first_line = lines[0].strip().split()
                    if len(first_line) == 5:
                        # Format YOLO : class_id x_center y_center width height (normalisé)
                        try:
                            class_id = int(first_line[0])
                            coords = [float(x) for x in first_line[1:]]
                            if all(0 <= x <= 1 for x in coords):
                                print("✅ Format YOLO correct détecté")
                            else:
                                errors.append("❌ Les coordonnées doivent être normalisées (0-1)")
                        except ValueError:
                            errors.append("❌ Format d'annotation invalide")
                    else:
                        errors.append(f"❌ Format incorrect : {len(first_line)} valeurs au lieu de 5")
        except Exception as e:
            errors.append(f"❌ Erreur lors de la lecture de {sample_label}: {e}")
    
    # Afficher les résultats
    print("\n" + "=" * 60)
    if errors:
        print("❌ ERREURS TROUVÉES :")
        for error in errors:
            print(f"   {error}")
        print("\n⚠️  Corrigez ces erreurs avant de lancer l'entraînement!")
        return False
    
    if warnings:
        print("⚠️  AVERTISSEMENTS :")
        for warning in warnings:
            print(f"   {warning}")
        print("\n💡 Ces avertissements ne bloquent pas l'entraînement, mais il est recommandé de les corriger.")
    
    if not errors and not warnings:
        print("✅ TOUT EST PRÊT POUR L'ENTRAÎNEMENT!")
        print(f"\n📊 Résumé :")
        print(f"   • Images d'entraînement : {train_img_count}")
        print(f"   • Annotations d'entraînement : {train_label_count}")
        print(f"   • Images de validation : {val_img_count}")
        print(f"   • Annotations de validation : {val_label_count}")
        print(f"\n🚀 Vous pouvez maintenant lancer : python train_helmet_model.py")
        return True
    
    return True  # On retourne True même avec warnings

if __name__ == "__main__":
    check_dataset_structure()


