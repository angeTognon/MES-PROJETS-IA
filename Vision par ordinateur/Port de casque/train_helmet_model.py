"""
Script pour entraîner un modèle YOLOv8 personnalisé pour la détection de casques
"""
from ultralytics import YOLO
import os
import argparse

def train_helmet_detector(
    model_size='n',  # n, s, m, l, x
    epochs=100,
    batch_size=16,
    img_size=640,
    patience=20,
    device=None  # None = auto, 0 = GPU, 'cpu' = CPU
):
    """
    Entraîne un modèle YOLOv8 pour détecter les casques
    """
    print("=" * 60)
    print("ENTRAÎNEMENT DU MODÈLE DE DÉTECTION DE CASQUES")
    print("=" * 60)
    
    # Vérifier que le fichier de configuration existe
    config_file = "dataset/data.yaml"
    if not os.path.exists(config_file):
        print(f"\n❌ Erreur : Le fichier {config_file} n'existe pas!")
        print("\n📝 Créez d'abord votre dataset avec la structure suivante :")
        print("""
dataset/
├── train/
│   ├── images/  (vos images d'entraînement)
│   └── labels/  (vos annotations .txt)
├── val/
│   ├── images/  (vos images de validation)
│   └── labels/  (vos annotations .txt)
└── data.yaml    (fichier de configuration)
        """)
        print("\n💡 Consultez GUIDE_AMELIORATION.md pour plus d'informations")
        return
    
    # Charger le modèle pré-entraîné (point de départ)
    model_name = f'yolov8{model_size}.pt'
    print(f"\n📦 Chargement du modèle pré-entraîné {model_name}...")
    
    try:
        model = YOLO(model_name)
    except Exception as e:
        print(f"❌ Erreur lors du chargement du modèle : {e}")
        print("💡 Le modèle sera téléchargé automatiquement au premier lancement")
        return
    
    print("✅ Modèle chargé!")
    
    # Afficher les informations sur le modèle
    model_info = {
        'n': 'Nano (le plus rapide, moins précis)',
        's': 'Small (bon compromis)',
        'm': 'Medium (plus précis)',
        'l': 'Large (très précis)',
        'x': 'Extra Large (le plus précis, le plus lent)'
    }
    print(f"   Type : {model_info.get(model_size, 'Inconnu')}")
    
    # Paramètres d'entraînement
    print("\n🚀 Démarrage de l'entraînement...")
    print(f"   • Époques : {epochs}")
    print(f"   • Batch size : {batch_size}")
    print(f"   • Taille d'image : {img_size}x{img_size}")
    print(f"   • Patience : {patience} époques")
    if device:
        print(f"   • Device : {device}")
    print("⏳ Cela peut prendre plusieurs heures selon votre dataset...")
    
    # Vérifier le dataset avant de commencer
    print("\n🔍 Vérification du dataset...")
    try:
        from check_dataset import check_dataset_structure
        if not check_dataset_structure():
            print("\n⚠️  Des problèmes ont été détectés dans le dataset.")
            response = input("Voulez-vous continuer quand même ? (o/n) : ")
            if response.lower() != 'o':
                print("❌ Entraînement annulé")
                return
    except ImportError:
        print("⚠️  Script check_dataset.py non trouvé, vérification ignorée")
    
    results = model.train(
        # Configuration du dataset
        data=config_file,
        
        # Hyperparamètres
        epochs=epochs,
        imgsz=img_size,
        batch=batch_size,
        device=device,
        
        # Optimisation
        patience=patience,
        save=True,
        save_period=10,
        
        # Visualisation
        plots=True,
        verbose=True,
        
        # Nom du projet
        name='helmet_detector',
        project='runs/detect',
        
        # Augmentation de données (pour améliorer la généralisation)
        hsv_h=0.015,
        hsv_s=0.7,
        hsv_v=0.4,
        degrees=10.0,
        translate=0.1,
        scale=0.5,
        flipud=0.0,
        fliplr=0.5,
        mosaic=1.0,
        mixup=0.1,
    )
    
    print("\n" + "=" * 60)
    print("✅ ENTRAÎNEMENT TERMINÉ!")
    print("=" * 60)
    
    # Évaluer le modèle
    print("\n📊 Évaluation du modèle...")
    metrics = model.val()
    
    print(f"\n📈 Métriques de performance :")
    print(f"   • mAP50: {metrics.box.map50:.4f}")
    print(f"   • mAP50-95: {metrics.box.map:.4f}")
    print(f"   • Precision: {metrics.box.mp:.4f}")
    print(f"   • Recall: {metrics.box.mr:.4f}")
    
    # Le meilleur modèle est sauvegardé automatiquement dans :
    best_model_path = "runs/detect/helmet_detector/weights/best.pt"
    print(f"\n💾 Meilleur modèle sauvegardé dans : {best_model_path}")
    
    # Exporter le modèle (optionnel)
    print("\n📤 Export du modèle...")
    try:
        model.export(format='onnx')  # Format ONNX pour déploiement
        print("✅ Modèle exporté en ONNX")
    except Exception as e:
        print(f"⚠️  Erreur lors de l'export : {e}")
    
    print("\n" + "=" * 60)
    print("🎉 TERMINÉ!")
    print("=" * 60)
    print("\n📝 Pour utiliser votre modèle entraîné :")
    print("   1. Copiez le fichier 'best.pt' dans le répertoire principal")
    print("   2. Modifiez helmet_detector.py :")
    print("      detector = HelmetDetector(model_path='best.pt')")
    print("\n💡 Consultez GUIDE_AMELIORATION.md pour plus d'informations")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Entraîner un modèle YOLOv8 pour la détection de casques")
    parser.add_argument("--model", type=str, default='n', choices=['n', 's', 'm', 'l', 'x'],
                       help="Taille du modèle (n=nano, s=small, m=medium, l=large, x=xlarge)")
    parser.add_argument("--epochs", type=int, default=100,
                       help="Nombre d'époques (défaut: 100)")
    parser.add_argument("--batch", type=int, default=16,
                       help="Taille du batch (défaut: 16, réduisez si mémoire insuffisante)")
    parser.add_argument("--img-size", type=int, default=640,
                       help="Taille des images (défaut: 640)")
    parser.add_argument("--patience", type=int, default=20,
                       help="Patience pour l'arrêt anticipé (défaut: 20)")
    parser.add_argument("--device", type=str, default=None,
                       help="Device à utiliser (None=auto, 0=GPU, 'cpu'=CPU)")
    
    args = parser.parse_args()
    
    train_helmet_detector(
        model_size=args.model,
        epochs=args.epochs,
        batch_size=args.batch,
        img_size=args.img_size,
        patience=args.patience,
        device=args.device
    )

