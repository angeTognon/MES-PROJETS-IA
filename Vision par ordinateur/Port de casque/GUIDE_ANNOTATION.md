# 📝 Guide Complet pour Annoter votre Dataset

## 🎯 Objectif

Créer un dataset annoté pour entraîner un modèle YOLOv8 qui détecte les casques de sécurité.

---

## 📦 Étape 1 : Installer LabelImg

### Option A : Installation via pip (Recommandé)

```bash
pip install labelimg
```

Puis lancez :
```bash
labelimg
```

### Option B : Installation depuis GitHub

```bash
git clone https://github.com/tzutalin/labelImg.git
cd labelImg
pip install -r requirements/requirements-linux-python3.txt
python labelImg.py
```

### Option C : Télécharger l'exécutable

- **Windows** : Téléchargez depuis [GitHub Releases](https://github.com/tzutalin/labelImg/releases)
- **Mac** : Utilisez Homebrew : `brew install labelimg`

---

## 🖼️ Étape 2 : Préparer vos Images

### Structure recommandée :

```
dataset/
├── train/
│   ├── images/     ← Mettez vos images ici
│   └── labels/     ← Les annotations seront créées ici
└── val/
    ├── images/     ← Images de validation
    └── labels/     ← Annotations de validation
```

### Conseils pour les images :

1. **Diversité** :
   - ✅ Différentes couleurs de casques (blanc, jaune, rouge, bleu, vert, etc.)
   - ✅ Différents angles de vue (face, profil, dos)
   - ✅ Différentes conditions d'éclairage
   - ✅ Différentes personnes (hommes, femmes, différentes ethnies)
   - ✅ Différents types de cheveux (pour éviter les faux positifs)

2. **Quantité recommandée** :
   - Minimum : 200-300 images
   - Idéal : 500-1000 images
   - Professionnel : 2000+ images

3. **Répartition** :
   - 80% pour l'entraînement (train)
   - 20% pour la validation (val)

---

## 🏷️ Étape 3 : Annoter avec LabelImg

### Configuration de LabelImg :

1. **Ouvrir LabelImg**

2. **Choisir le format YOLO** :
   - Menu : `View` → Cochez `Auto Save`
   - Menu : `View` → Changez le format en `YOLO` (pas PascalVOC)

3. **Ouvrir le dossier d'images** :
   - Menu : `Open Dir` → Sélectionnez `dataset/train/images`

4. **Définir le dossier de sortie** :
   - Menu : `Change Save Dir` → Sélectionnez `dataset/train/labels`

5. **Créer la classe** :
   - Cliquez sur `Create RectBox`
   - Dans la popup, tapez : `helmet`
   - Cliquez `OK`

### Processus d'annotation :

1. **Pour chaque image** :
   - Cliquez sur `Create RectBox` (ou appuyez sur `W`)
   - Dessinez un rectangle autour du casque
   - Assurez-vous que le rectangle englobe bien tout le casque
   - Ne laissez pas trop d'espace vide autour

2. **Règles importantes** :
   - ✅ Le rectangle doit être serré autour du casque
   - ✅ Si plusieurs casques dans l'image, annotez-les tous
   - ✅ Si le casque est partiellement visible, annotez quand même
   - ❌ Ne pas annoter les cheveux comme casques
   - ❌ Ne pas annoter d'autres objets (chapeaux, bonnets, etc.)

3. **Navigation** :
   - `A` : Image précédente
   - `D` : Image suivante
   - `W` : Créer un rectangle
   - `Del` : Supprimer le rectangle sélectionné

4. **Sauvegarde automatique** :
   - Si `Auto Save` est activé, chaque annotation est sauvegardée automatiquement
   - Sinon, appuyez sur `Ctrl+S` pour sauvegarder

---

## 📋 Étape 4 : Format des Annotations YOLO

Chaque fichier `.txt` contient une ligne par objet détecté :

```
class_id x_center y_center width height
```

**Toutes les valeurs sont normalisées entre 0 et 1** (divisées par la largeur/hauteur de l'image).

### Exemple :

Si vous avez une image de 640x480 pixels et un casque centré à (320, 120) avec une taille de 100x80 pixels :

```
0 0.5 0.25 0.15625 0.16667
```

Où :
- `0` = classe "helmet"
- `0.5` = 320/640 (centre X normalisé)
- `0.25` = 120/480 (centre Y normalisé)
- `0.15625` = 100/640 (largeur normalisée)
- `0.16667` = 80/480 (hauteur normalisée)

**Note** : LabelImg calcule automatiquement ces valeurs, vous n'avez qu'à dessiner les rectangles !

---

## ✅ Étape 5 : Vérifier vos Annotations

Utilisez le script de vérification :

```bash
python check_dataset.py
```

Ce script vérifie :
- ✅ La structure des dossiers
- ✅ Le nombre d'images vs annotations
- ✅ Le format des fichiers d'annotation
- ✅ Le ratio train/val

---

## 🎨 Conseils d'Annotation

### ✅ À FAIRE :

1. **Annoter précisément** :
   - Le rectangle doit être serré autour du casque
   - Inclure tout le casque visible

2. **Annoter tous les casques** :
   - Si plusieurs personnes avec casques, annotez-les toutes
   - Même si partiellement visibles

3. **Varier les casques** :
   - Différentes couleurs
   - Différents styles
   - Différents angles

4. **Inclure des cas difficiles** :
   - Casques partiellement cachés
   - Mauvais éclairage
   - Personnes avec cheveux similaires aux couleurs de casques

### ❌ À ÉVITER :

1. **Ne pas annoter les cheveux** :
   - Même si la couleur ressemble à un casque
   - Les cheveux ont une texture différente

2. **Ne pas annoter d'autres objets** :
   - Chapeaux, bonnets, casquettes ≠ casques de sécurité
   - Autres objets de protection (lunettes, masques, etc.)

3. **Ne pas laisser trop d'espace** :
   - Le rectangle doit être serré
   - Pas de grand espace vide autour

4. **Ne pas oublier les casques partiels** :
   - Si le casque est visible à 50%+, annotez-le
   - Même si coupé par le bord de l'image

---

## 🔄 Étape 6 : Diviser Train/Val

Après avoir annoté toutes vos images :

1. **Méthode manuelle** :
   - Déplacez 20% de vos images de `train/images` vers `val/images`
   - Déplacez les annotations correspondantes de `train/labels` vers `val/labels`

2. **Méthode automatique** (script) :
   ```bash
   python split_dataset.py
   ```

---

## 📊 Étape 7 : Statistiques du Dataset

Après annotation, vérifiez :

- **Nombre total d'images** : Minimum 200-300
- **Nombre de casques annotés** : Plus il y en a, mieux c'est
- **Répartition train/val** : 80/20
- **Diversité** : Différentes couleurs, angles, conditions

---

## 🚀 Étape 8 : Lancer l'Entraînement

Une fois tout annoté et vérifié :

```bash
python check_dataset.py  # Vérifier que tout est OK
python train_helmet_model.py  # Lancer l'entraînement
```

---

## 💡 Ressources Utiles

- **LabelImg GitHub** : https://github.com/tzutalin/labelImg
- **Documentation YOLO** : https://docs.ultralytics.com/
- **Tutoriel vidéo LabelImg** : Recherchez sur YouTube "LabelImg tutorial"

---

## 🆘 Problèmes Courants

### Problème : Les annotations ne sont pas sauvegardées

**Solution** : Vérifiez que `Auto Save` est activé, ou sauvegardez manuellement avec `Ctrl+S`

### Problème : Format incorrect

**Solution** : Assurez-vous que le format est bien `YOLO` et non `PascalVOC`

### Problème : Les fichiers .txt sont vides

**Solution** : Vous devez créer au moins un rectangle avant de sauvegarder

### Problème : Erreur "class not found"

**Solution** : Créez la classe "helmet" dans LabelImg avant d'annoter

---

## 📝 Checklist Finale

Avant de lancer l'entraînement, vérifiez :

- [ ] Au moins 200 images annotées
- [ ] Format YOLO sélectionné dans LabelImg
- [ ] Toutes les images ont leurs annotations correspondantes
- [ ] Répartition 80/20 train/val
- [ ] `check_dataset.py` ne montre pas d'erreurs
- [ ] Le fichier `data.yaml` est correctement configuré

**Bon entraînement ! 🚀**


