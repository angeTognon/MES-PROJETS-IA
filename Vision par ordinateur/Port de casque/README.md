# 🪖 Détection de Port de Casque en Temps Réel

Un système de détection de port de casque en temps réel utilisant la vision par ordinateur et l'intelligence artificielle, basé sur YOLOv8 et OpenCV.

## 🚀 Fonctionnalités

- **Détection en temps réel** : Analyse vidéo en direct depuis votre webcam
- **Détection de personnes** : Utilise YOLOv8 pour détecter les personnes dans le champ de vision
- **Détection de casques** : Analyse la région de la tête pour identifier la présence d'un casque
- **Alertes visuelles** : Affiche des avertissements si une personne est détectée sans casque
- **Interface web** : Interface utilisateur moderne et intuitive via Flask
- **Containerisé avec Docker** : Facile à déployer et à utiliser

## 📋 Prérequis

- Docker et Docker Compose installés sur votre Mac
- Une webcam connectée à votre ordinateur
- Connexion Internet (pour télécharger le modèle YOLO au premier lancement)

## 🛠️ Installation et Utilisation

### Méthode 1 : Avec Docker Compose (Recommandé)

1. **Cloner ou naviguer vers le répertoire du projet**

2. **Construire et lancer le conteneur** :
```bash
docker-compose up --build
```

3. **Accéder à l'application** :
   - Ouvrez votre navigateur et allez à : `http://localhost:5000`
   - Autorisez l'accès à la caméra si demandé

### Méthode 2 : Avec Docker directement

1. **Construire l'image** :
```bash
docker build -t helmet-detector .
```

2. **Lancer le conteneur** :
```bash
docker run -p 5000:5000 --device=/dev/video0 helmet-detector
```

**Note pour Mac** : Sur macOS, l'accès à la caméra peut nécessiter des permissions spéciales. Si vous rencontrez des problèmes, vous pouvez essayer :

```bash
docker run -p 5000:5000 -v /dev/video0:/dev/video0 helmet-detector
```

## 📁 Structure du Projet

```
Port de casque/
├── app.py                 # Application Flask principale
├── helmet_detector.py     # Module de détection de casque
├── requirements.txt       # Dépendances Python
├── Dockerfile            # Configuration Docker
├── docker-compose.yml    # Configuration Docker Compose
├── templates/
│   └── index.html        # Interface web
└── README.md             # Documentation
```

## 🔧 Configuration

### Modifier le modèle YOLO

Par défaut, le projet utilise `yolov8n.pt` (nano - le plus rapide). Vous pouvez modifier cela dans `helmet_detector.py` :

```python
detector = HelmetDetector(model_path='yolov8s.pt')  # Pour un modèle plus précis
```

Options disponibles :
- `yolov8n.pt` : Nano (le plus rapide)
- `yolov8s.pt` : Small
- `yolov8m.pt` : Medium
- `yolov8l.pt` : Large
- `yolov8x.pt` : Extra Large (le plus précis)

### Modifier le port

Pour changer le port Flask, modifiez `docker-compose.yml` :

```yaml
ports:
  - "8080:5000"  # Accéder via http://localhost:8080
```

## 🎯 Comment ça fonctionne ?

1. **Capture vidéo** : La webcam capture des images en continu
2. **Détection de personnes** : YOLOv8 détecte les personnes dans chaque frame
3. **Analyse de la tête** : Pour chaque personne détectée, le système analyse la région de la tête (30% supérieur du rectangle de détection)
4. **Détection de casque** : Utilise l'analyse de couleur HSV pour détecter les couleurs typiques des casques (blanc, jaune, rouge, bleu)
5. **Affichage des résultats** : Les résultats sont affichés en temps réel avec des rectangles colorés et des alertes textuelles

## 🐛 Dépannage

### La caméra ne fonctionne pas dans Docker

Sur macOS, Docker peut avoir des difficultés à accéder directement à la caméra. Solutions :

1. **Utiliser la caméra virtuelle** : Installez OBS Virtual Camera ou similaire
2. **Tester localement** : Lancez l'application sans Docker pour vérifier que la caméra fonctionne :
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

### Le modèle YOLO ne se télécharge pas

Le modèle sera téléchargé automatiquement au premier lancement. Assurez-vous d'avoir une connexion Internet stable.

### Performance lente

- Utilisez `yolov8n.pt` (nano) pour de meilleures performances
- Réduisez la résolution de la caméra dans `app.py` si nécessaire

## 📝 Notes

- Ce projet utilise une approche basée sur la détection de couleur pour identifier les casques. Pour une précision maximale, considérez entraîner un modèle personnalisé avec des données annotées de casques.
- La détection fonctionne mieux avec des casques de couleurs vives (blanc, jaune, rouge, bleu).
- Les performances peuvent varier selon l'éclairage et l'angle de vue.

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou à soumettre une pull request.

## 📄 Licence

Ce projet est libre d'utilisation pour des fins éducatives et personnelles.

