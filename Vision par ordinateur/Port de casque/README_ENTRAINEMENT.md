# 🎓 Guide Complet - Entraînement Modèle Personnalisé

## 📁 Structure du Projet

```
Port de casque/
├── dataset/                    # Dataset pour l'entraînement
│   ├── train/
│   │   ├── images/            # Images d'entraînement
│   │   └── labels/            # Annotations d'entraînement (.txt)
│   ├── val/
│   │   ├── images/            # Images de validation
│   │   └── labels/            # Annotations de validation (.txt)
│   └── data.yaml              # Configuration YOLO
│
├── helmet_detector.py          # Détecteur (modifié pour supporter modèles personnalisés)
├── train_helmet_model.py       # Script d'entraînement
├── check_dataset.py           # Vérification du dataset
├── split_dataset.py           # Division train/val
│
├── GUIDE_ANNOTATION.md         # Guide détaillé d'annotation
├── DEMARRAGE_RAPIDE.md        # Guide de démarrage rapide
└── GUIDE_AMELIORATION.md      # Guide d'amélioration générale
```

---

## 🚀 Workflow Complet

### Phase 1 : Préparation (30 min - 2h)

1. **Installer les outils** :
   ```bash
   pip install ultralytics pyyaml labelimg
   ```

2. **Collecter des images** :
   - Minimum : 200-300 images
   - Idéal : 500-1000 images
   - Sources : Photos personnelles, internet (avec autorisation), datasets publics

3. **Organiser les images** :
   ```bash
   # Les images vont dans dataset/train/images
   cp vos_images/* dataset/train/images/
   ```

### Phase 2 : Annotation (2h - 10h selon nombre d'images)

1. **Lancer LabelImg** :
   ```bash
   labelimg
   ```

2. **Configurer LabelImg** :
   - Format : YOLO
   - Auto Save : Activé
   - Open Dir : `dataset/train/images`
   - Save Dir : `dataset/train/labels`

3. **Annoter** :
   - Créer classe "helmet"
   - Dessiner rectangles autour des casques
   - Sauvegarder automatiquement

**💡 Consultez `GUIDE_ANNOTATION.md` pour les détails**

### Phase 3 : Vérification (5 min)

```bash
python check_dataset.py
```

Corrigez les erreurs si nécessaire.

### Phase 4 : Division Train/Val (optionnel, 1 min)

Si toutes vos images sont dans `train/images` :

```bash
python split_dataset.py
```

Cela divise automatiquement en 80% train / 20% val.

### Phase 5 : Entraînement (30 min - 8h)

**Entraînement de base** :
```bash
python train_helmet_model.py
```

**Options avancées** :
```bash
# Modèle plus précis
python train_helmet_model.py --model s --epochs 150

# Si mémoire limitée
python train_helmet_model.py --batch 8

# Utiliser CPU
python train_helmet_model.py --device cpu
```

### Phase 6 : Utilisation (1 min)

1. **Copier le modèle entraîné** :
   ```bash
   cp runs/detect/helmet_detector/weights/best.pt .
   ```

2. **Modifier app.py** :
   ```python
   detector = HelmetDetector(model_path='best.pt', use_custom_model=True)
   ```

3. **Tester** :
   ```bash
   python app.py
   ```

---

## 📊 Comparaison des Approches

| Aspect | Modèle Standard | Modèle Personnalisé |
|--------|----------------|---------------------|
| **Précision** | ~60-70% | ~85-95% |
| **Faux positifs** | Fréquents (cheveux) | Rares |
| **Temps de setup** | 0 min | 2-10h (annotation) |
| **Temps d'entraînement** | 0 min | 30 min - 8h |
| **Ressources** | Faibles | Modérées |
| **Recommandé pour** | Prototype rapide | Production |

---

## 🎯 Objectifs de Performance

### Métriques à Surveiller

| Métrique | Description | Objectif |
|----------|-------------|----------|
| **mAP50** | Précision moyenne à IoU 0.5 | > 0.7 |
| **Precision** | % de détections correctes | > 0.8 |
| **Recall** | % de casques détectés | > 0.8 |
| **mAP50-95** | Précision moyenne (IoU 0.5-0.95) | > 0.5 |

### Interprétation

- **mAP50 > 0.85** : Excellent modèle, prêt pour production
- **mAP50 0.7-0.85** : Bon modèle, utilisable
- **mAP50 < 0.7** : Améliorer le dataset ou l'entraînement

---

## 🔧 Paramètres d'Entraînement

### Tailles de Modèles

```python
--model n  # Nano : Rapide, moins précis (recommandé pour débuter)
--model s  # Small : Bon compromis
--model m  # Medium : Plus précis, plus lent
--model l  # Large : Très précis
--model x  # Extra Large : Le plus précis, très lent
```

### Hyperparamètres

| Paramètre | Défaut | Recommandation |
|-----------|--------|----------------|
| `epochs` | 100 | 50-200 selon dataset |
| `batch` | 16 | 8-32 selon GPU |
| `img-size` | 640 | 416-640 |
| `patience` | 20 | 20-50 |

---

## 📈 Améliorer les Performances

### Si mAP50 < 0.7 :

1. **Plus d'images** : Collectez plus de données (minimum 500)
2. **Meilleure annotation** : Vérifiez la qualité des annotations
3. **Plus d'époques** : `--epochs 200`
4. **Modèle plus grand** : `--model s` ou `--model m`
5. **Augmentation de données** : Déjà activée par défaut

### Si beaucoup de faux positifs :

1. **Plus d'images négatives** : Images sans casques
2. **Améliorer annotations** : Ne pas annoter les cheveux
3. **Augmenter seuil de confiance** : Modifier dans `helmet_detector.py`

### Si beaucoup de faux négatifs :

1. **Plus d'images avec casques** : Varier les angles, couleurs
2. **Vérifier annotations** : Tous les casques sont annotés ?
3. **Réduire seuil de confiance** : Modifier dans `helmet_detector.py`

---

## 🐛 Dépannage

### Erreur : "CUDA out of memory"

**Solution** :
```bash
python train_helmet_model.py --batch 4 --img-size 416
```

### Erreur : "No images found"

**Vérifiez** :
- Images dans `dataset/train/images/`
- Format : `.jpg` ou `.png`
- Permissions de lecture

### Erreur : "No labels found"

**Vérifiez** :
- Annotations dans `dataset/train/labels/`
- Format : `.txt` (YOLO)
- Même nom que les images (sans extension)

### Le modèle ne s'améliore pas

**Solutions** :
1. Vérifiez `check_dataset.py` pour les erreurs
2. Augmentez les époques : `--epochs 200`
3. Utilisez un modèle plus grand : `--model s`
4. Vérifiez la qualité des annotations

---

## 📚 Ressources

### Documentation

- **YOLOv8** : https://docs.ultralytics.com/
- **LabelImg** : https://github.com/tzutalin/labelImg
- **Roboflow** : https://roboflow.com/ (annotation en ligne)

### Datasets Publics (Référence)

- **COCO** : https://cocodataset.org/
- **Open Images** : https://storage.googleapis.com/openimages/web/index.html
- Recherchez "hard hat detection dataset" sur Kaggle

---

## ✅ Checklist Finale

Avant de lancer l'entraînement :

- [ ] Au moins 200 images collectées
- [ ] Images annotées avec LabelImg
- [ ] Format YOLO sélectionné
- [ ] `check_dataset.py` ne montre pas d'erreurs
- [ ] Dataset divisé en train/val (80/20)
- [ ] `data.yaml` correctement configuré
- [ ] Ultralytics installé (`pip install ultralytics`)

Après l'entraînement :

- [ ] mAP50 > 0.7
- [ ] Modèle copié dans le répertoire principal
- [ ] `helmet_detector.py` modifié pour utiliser le modèle
- [ ] Testé avec `app.py`

---

## 🎉 Félicitations !

Vous avez maintenant un modèle personnalisé pour détecter les casques avec une précision élevée !

**Prochaines étapes** :
- Déployer en production
- Collecter plus de données pour améliorer encore
- Tester dans différentes conditions (éclairage, angles, etc.)

**Bon entraînement ! 🚀**


