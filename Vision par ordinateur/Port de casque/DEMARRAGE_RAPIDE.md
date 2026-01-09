# 🚀 Guide de Démarrage Rapide - Entraînement Modèle Personnalisé

## 📋 Checklist Avant de Commencer

- [ ] Python 3.8+ installé
- [ ] Ultralytics installé (`pip install ultralytics`)
- [ ] PyYAML installé (`pip install pyyaml`)
- [ ] Images de casques collectées (minimum 200-300)

---

## ⚡ Démarrage en 5 Étapes

### Étape 1 : Vérifier la Structure ✅

La structure des dossiers est déjà créée :

```
dataset/
├── train/
│   ├── images/  ← Mettez vos images ici
│   └── labels/  ← Les annotations seront ici
├── val/
│   ├── images/  ← Images de validation
│   └── labels/  ← Annotations de validation
└── data.yaml    ← Configuration (déjà créé)
```

### Étape 2 : Installer LabelImg 📦

```bash
pip install labelimg
```

Puis lancez :
```bash
labelimg
```

### Étape 3 : Annoter vos Images 🏷️

1. **Ouvrir LabelImg**
2. **Format YOLO** : Menu `View` → Cochez `Auto Save` → Format `YOLO`
3. **Ouvrir** : `Open Dir` → `dataset/train/images`
4. **Sauvegarder** : `Change Save Dir` → `dataset/train/labels`
5. **Créer classe** : Cliquez `Create RectBox` → Tapez `helmet` → OK
6. **Annoter** : Dessinez des rectangles autour des casques (touche `W`)

**💡 Consultez `GUIDE_ANNOTATION.md` pour plus de détails**

### Étape 4 : Vérifier le Dataset ✅

```bash
python check_dataset.py
```

Ce script vérifie que tout est correct avant l'entraînement.

### Étape 5 : Diviser en Train/Val (si nécessaire) 📊

Si toutes vos images sont dans `train/images`, divisez-les :

```bash
python split_dataset.py
```

Cela créera automatiquement les dossiers `val/images` et `val/labels` avec 20% des images.

### Étape 6 : Lancer l'Entraînement 🚀

**Option simple** :
```bash
python train_helmet_model.py
```

**Option avec paramètres** :
```bash
# Modèle plus précis (mais plus lent)
python train_helmet_model.py --model s --epochs 150

# Utiliser CPU si pas de GPU
python train_helmet_model.py --device cpu

# Batch size plus petit si mémoire insuffisante
python train_helmet_model.py --batch 8
```

---

## 📊 Options d'Entraînement

### Tailles de Modèles

- `--model n` : **Nano** (le plus rapide, moins précis) - **Recommandé pour débuter**
- `--model s` : **Small** (bon compromis vitesse/précision)
- `--model m` : **Medium** (plus précis, plus lent)
- `--model l` : **Large** (très précis)
- `--model x` : **Extra Large** (le plus précis, très lent)

### Paramètres Recommandés

**Pour débuter** (petit dataset, ~200 images) :
```bash
python train_helmet_model.py --model n --epochs 50 --batch 16
```

**Pour production** (grand dataset, ~1000+ images) :
```bash
python train_helmet_model.py --model s --epochs 100 --batch 32
```

**Si mémoire limitée** :
```bash
python train_helmet_model.py --batch 8 --img-size 416
```

---

## ⏱️ Temps d'Entraînement Estimés

| Modèle | Dataset (200 img) | Dataset (1000 img) |
|--------|-------------------|-------------------|
| Nano   | ~30 min           | ~2 heures         |
| Small  | ~1 heure          | ~4 heures         |
| Medium | ~2 heures          | ~8 heures         |

*Sur GPU NVIDIA (temps approximatifs)*

---

## 📈 Suivre l'Entraînement

Pendant l'entraînement, vous verrez :

- **Loss** : Doit diminuer (plus bas = mieux)
- **mAP50** : Précision (plus haut = mieux, idéal > 0.7)
- **Precision** : Précision des détections (idéal > 0.8)
- **Recall** : Taux de détection (idéal > 0.8)

Les graphiques sont sauvegardés dans `runs/detect/helmet_detector/`

---

## ✅ Après l'Entraînement

### 1. Trouver le Meilleur Modèle

Le meilleur modèle est sauvegardé dans :
```
runs/detect/helmet_detector/weights/best.pt
```

### 2. Utiliser le Modèle Entraîné

Copiez le modèle dans le répertoire principal :
```bash
cp runs/detect/helmet_detector/weights/best.pt .
```

Modifiez `helmet_detector.py` :
```python
def __init__(self, model_path='best.pt'):  # Votre modèle entraîné
    self.model = YOLO(model_path)
    self.helmet_class_id = 0  # ID de la classe casque
```

### 3. Tester

Relancez l'application :
```bash
python app.py
```

---

## 🐛 Problèmes Courants

### Erreur : "No module named 'ultralytics'"

**Solution** :
```bash
pip install ultralytics
```

### Erreur : "CUDA out of memory"

**Solution** : Réduisez le batch size :
```bash
python train_helmet_model.py --batch 4
```

### Erreur : "No images found"

**Solution** : Vérifiez que vos images sont dans `dataset/train/images`

### Erreur : "No labels found"

**Solution** : Vérifiez que vos annotations sont dans `dataset/train/labels` et au format YOLO

### Le modèle ne s'améliore pas

**Solutions** :
- Augmentez le nombre d'époques : `--epochs 200`
- Utilisez un modèle plus grand : `--model s`
- Vérifiez la qualité de vos annotations
- Ajoutez plus d'images au dataset

---

## 📚 Ressources Complémentaires

- **Guide d'annotation détaillé** : `GUIDE_ANNOTATION.md`
- **Guide d'amélioration** : `GUIDE_AMELIORATION.md`
- **Documentation YOLOv8** : https://docs.ultralytics.com/

---

## 🎯 Objectifs de Performance

| Métrique | Minimum | Bon | Excellent |
|----------|---------|-----|-----------|
| mAP50    | > 0.5   | > 0.7 | > 0.85 |
| Precision | > 0.6  | > 0.8 | > 0.9 |
| Recall   | > 0.6   | > 0.8 | > 0.9 |

**Bon entraînement ! 🚀**


