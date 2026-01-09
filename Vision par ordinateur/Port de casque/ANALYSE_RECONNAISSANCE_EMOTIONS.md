# Analyse du Projet : Reconnaissance d'Émotions Faciales

## 📌 Domaine

**Domaine :** Vision par ordinateur (Computer Vision) / Intelligence Artificielle  
**Sous-domaine :** Reconnaissance d'émotions faciales (Facial Emotion Recognition)  
**Application :** Classification d'émotions à partir d'images de visages en niveaux de gris

---

## 📊 Dataset

**Nom du dataset :** FER2013 (Facial Expression Recognition 2013)  
**Source :** Kaggle (via `kagglehub`)  
**Auteur :** msambare  
**Structure :**
- **Train** : Dossier d'entraînement (`/train`)
- **Test** : Dossier de test (`/test`)
- **Format des images :** Images en niveaux de gris (grayscale)
- **Taille des images :** 48x48 pixels
- **Classes d'émotions :** 7 classes
  - Angry (colère)
  - Disgust (dégoût)
  - Fear (peur)
  - Happy (joie)
  - Neutral (neutre)
  - Sad (tristesse)
  - Surprise (surprise)

**Caractéristiques :**
- Images prétraitées en niveaux de gris
- Taille standardisée à 48x48 pixels
- Organisation par dossiers (structure `flow_from_directory`)

---

## 🎯 Objectif

**Objectif principal :** Entraîner un modèle de deep learning capable de reconnaître et classifier les émotions faciales à partir d'images de visages.

**Objectifs spécifiques :**
1. Télécharger et préparer le dataset FER2013
2. Créer un modèle CNN (Convolutional Neural Network) pour la classification
3. Entraîner le modèle sur les données d'entraînement
4. Évaluer les performances sur les données de test
5. Utiliser le modèle entraîné pour faire des prédictions sur de nouvelles images

**Cas d'usage potentiels :**
- Analyse de sentiment en temps réel
- Applications de bien-être et santé mentale
- Systèmes de sécurité et surveillance
- Interfaces utilisateur adaptatives
- Recherche en psychologie et neurosciences

---

## 🤖 Modèle

### Architecture du Modèle

**Type :** CNN (Convolutional Neural Network) séquentiel avec TensorFlow/Keras

**Architecture détaillée :**

1. **Couche Convolutionnelle 1**
   - Conv2D : 64 filtres de taille 3x3, activation ReLU
   - Input shape : (48, 48, 1) - images en niveaux de gris
   - BatchNormalization
   - MaxPooling2D : fenêtre 2x2
   - Dropout : 0.25 (25% de désactivation)

2. **Couche Convolutionnelle 2**
   - Conv2D : 128 filtres de taille 3x3, activation ReLU
   - BatchNormalization
   - MaxPooling2D : fenêtre 2x2
   - Dropout : 0.25

3. **Couche Convolutionnelle 3**
   - Conv2D : 256 filtres de taille 3x3, activation ReLU
   - BatchNormalization
   - MaxPooling2D : fenêtre 2x2
   - Dropout : 0.25

4. **Couche Dense (Fully Connected)**
   - Flatten : aplatissement des caractéristiques
   - Dense : 512 neurones, activation ReLU
   - Dropout : 0.5 (50% de désactivation)

5. **Couche de Sortie**
   - Dense : 7 neurones (une par émotion), activation softmax

### Hyperparamètres

- **Optimiseur :** Adam
- **Fonction de perte :** categorical_crossentropy
- **Métrique :** accuracy
- **Taille d'image :** 48x48 pixels
- **Batch size :** 64
- **Nombre d'époques :** 5
- **Mode couleur :** Grayscale (niveaux de gris)

### Techniques d'Augmentation de Données

- **Rescale :** Normalisation des pixels (division par 255)
- **Rotation :** Rotation jusqu'à 20 degrés
- **Zoom :** Zoom jusqu'à 20%
- **Horizontal flip :** Retournement horizontal

### Caractéristiques du Modèle

- **Régularisation :** Dropout et BatchNormalization pour éviter le surapprentissage
- **Architecture progressive :** Augmentation du nombre de filtres (64 → 128 → 256)
- **Pooling :** Réduction de la taille des caractéristiques
- **Classification multi-classes :** 7 classes d'émotions

---

## 🔍 Exploration du Dataset

### Informations à Collecter

Pour une exploration complète du dataset, voici les analyses recommandées :

#### 1. **Statistiques de Base**
```python
# Nombre total d'images
- Nombre d'images d'entraînement
- Nombre d'images de test
- Distribution par classe (train/test)
```

#### 2. **Distribution des Classes**
```python
# Vérifier l'équilibrage des classes
- Nombre d'images par émotion dans le train
- Nombre d'images par émotion dans le test
- Visualisation de la distribution (histogramme)
```

#### 3. **Analyse Visuelle**
```python
# Afficher des exemples d'images
- Échantillon d'images par classe
- Visualisation de quelques images avec leurs labels
- Vérification de la qualité des images
```

#### 4. **Caractéristiques des Images**
```python
# Propriétés techniques
- Format des images (probablement .png ou .jpg)
- Résolution moyenne
- Distribution des valeurs de pixels
- Statistiques de luminosité/contraste
```

#### 5. **Code d'Exploration Recommandé**

```python
import os
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter

# 1. Statistiques de base
train_path = dataset_path + "/train"
test_path = dataset_path + "/test"

def count_images(directory):
    """Compter le nombre d'images par classe"""
    class_counts = {}
    for emotion in os.listdir(directory):
        emotion_path = os.path.join(directory, emotion)
        if os.path.isdir(emotion_path):
            count = len([f for f in os.listdir(emotion_path) 
                        if f.endswith(('.png', '.jpg', '.jpeg'))])
            class_counts[emotion] = count
    return class_counts

train_counts = count_images(train_path)
test_counts = count_images(test_path)

print("=== DISTRIBUTION DES CLASSES ===")
print("\nTrain:")
for emotion, count in train_counts.items():
    print(f"  {emotion}: {count} images")
print(f"\nTotal train: {sum(train_counts.values())} images")

print("\nTest:")
for emotion, count in test_counts.items():
    print(f"  {emotion}: {count} images")
print(f"\nTotal test: {sum(test_counts.values())} images")

# 2. Visualisation de la distribution
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.bar(train_counts.keys(), train_counts.values())
plt.title('Distribution des classes - Train')
plt.xlabel('Émotions')
plt.ylabel('Nombre d\'images')
plt.xticks(rotation=45)

plt.subplot(1, 2, 2)
plt.bar(test_counts.keys(), test_counts.values())
plt.title('Distribution des classes - Test')
plt.xlabel('Émotions')
plt.ylabel('Nombre d\'images')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# 3. Afficher des exemples d'images
def show_samples(directory, num_samples=5):
    """Afficher des exemples d'images par classe"""
    fig, axes = plt.subplots(7, num_samples, figsize=(15, 21))
    emotions = sorted(os.listdir(directory))
    
    for i, emotion in enumerate(emotions):
        emotion_path = os.path.join(directory, emotion)
        if os.path.isdir(emotion_path):
            images = [f for f in os.listdir(emotion_path) 
                     if f.endswith(('.png', '.jpg', '.jpeg'))][:num_samples]
            
            for j, img_name in enumerate(images):
                img_path = os.path.join(emotion_path, img_name)
                img = plt.imread(img_path)
                axes[i, j].imshow(img, cmap='gray')
                axes[i, j].set_title(f'{emotion}' if j == 0 else '')
                axes[i, j].axis('off')
    
    plt.tight_layout()
    plt.show()

show_samples(train_path)

# 4. Statistiques des pixels
from tensorflow.keras.preprocessing.image import load_img, img_to_array

def analyze_pixels(directory, sample_size=100):
    """Analyser les statistiques des pixels"""
    all_pixels = []
    for emotion in os.listdir(directory):
        emotion_path = os.path.join(directory, emotion)
        if os.path.isdir(emotion_path):
            images = [f for f in os.listdir(emotion_path) 
                     if f.endswith(('.png', '.jpg', '.jpeg'))][:sample_size]
            for img_name in images:
                img_path = os.path.join(emotion_path, img_name)
                img = load_img(img_path, color_mode='grayscale', target_size=(48, 48))
                img_array = img_to_array(img)
                all_pixels.extend(img_array.flatten())
    
    all_pixels = np.array(all_pixels)
    print("\n=== STATISTIQUES DES PIXELS ===")
    print(f"Moyenne: {np.mean(all_pixels):.2f}")
    print(f"Écart-type: {np.std(all_pixels):.2f}")
    print(f"Min: {np.min(all_pixels):.2f}")
    print(f"Max: {np.max(all_pixels):.2f}")
    
    plt.hist(all_pixels, bins=50, edgecolor='black')
    plt.title('Distribution des valeurs de pixels')
    plt.xlabel('Valeur du pixel')
    plt.ylabel('Fréquence')
    plt.show()

analyze_pixels(train_path)
```

### Points d'Attention pour l'Exploration

1. **Équilibrage des classes :** Vérifier si toutes les classes ont un nombre similaire d'images
2. **Qualité des images :** S'assurer que les images sont bien alignées et de bonne qualité
3. **Biais potentiels :** Examiner s'il y a des biais (âge, genre, ethnie) dans le dataset
4. **Séparation train/test :** Vérifier que la distribution est similaire entre train et test
5. **Normalisation :** Confirmer que la normalisation (division par 255) est appropriée

---

## 📝 Notes Supplémentaires

### Améliorations Possibles

1. **Architecture :** Utiliser des architectures pré-entraînées (Transfer Learning)
2. **Époques :** Augmenter le nombre d'époques pour de meilleures performances
3. **Callbacks :** Ajouter des callbacks (EarlyStopping, ModelCheckpoint, ReduceLROnPlateau)
4. **Validation :** Créer un ensemble de validation séparé
5. **Métriques :** Ajouter d'autres métriques (precision, recall, F1-score)
6. **Visualisation :** Créer des graphiques de l'historique d'entraînement

### Dépendances Requises

- `tensorflow` : Framework de deep learning
- `kagglehub` : Téléchargement de datasets Kaggle
- `opencv-python` : Traitement d'images
- `matplotlib` : Visualisation
- `numpy` : Calculs numériques

---

## 📈 Résultats Attendus

Après l'entraînement, le modèle devrait être capable de :
- Classifier les 7 émotions avec une précision raisonnable
- Générer des prédictions avec un score de confiance
- Traiter de nouvelles images en temps réel (après optimisation)

**Métriques typiques pour FER2013 :**
- Accuracy sur test : généralement entre 60-70% avec cette architecture
- Les émotions "happy" et "surprise" sont souvent mieux reconnues
- Les émotions "disgust" et "fear" peuvent être plus difficiles à distinguer



