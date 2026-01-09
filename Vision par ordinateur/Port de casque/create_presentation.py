"""
Script pour créer une présentation PowerPoint sur le projet de détection de casque
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# Créer une nouvelle présentation
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

# Couleurs du thème
PRIMARY_COLOR = RGBColor(102, 126, 234)  # Bleu-violet
SECONDARY_COLOR = RGBColor(118, 75, 162)  # Violet
ACCENT_COLOR = RGBColor(255, 193, 7)  # Jaune
TEXT_COLOR = RGBColor(51, 51, 51)  # Gris foncé

# ========== PAGE 1 : TITRE ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Layout vide

# Titre principal
title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1.5))
title_frame = title_box.text_frame
title_frame.text = "🪖 Détection de Port de Casque"
title_frame.paragraphs[0].font.size = Pt(48)
title_frame.paragraphs[0].font.bold = True
title_frame.paragraphs[0].font.color.rgb = PRIMARY_COLOR
title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

# Sous-titre
subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.8), Inches(8), Inches(1))
subtitle_frame = subtitle_box.text_frame
subtitle_frame.text = "Système de détection en temps réel basé sur l'IA et la vision par ordinateur"
subtitle_frame.paragraphs[0].font.size = Pt(24)
subtitle_frame.paragraphs[0].font.color.rgb = TEXT_COLOR
subtitle_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

# Auteur/Date
author_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(0.5))
author_frame = author_box.text_frame
author_frame.text = "Projet de Vision par Ordinateur"
author_frame.paragraphs[0].font.size = Pt(18)
author_frame.paragraphs[0].font.color.rgb = SECONDARY_COLOR
author_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

# ========== PAGE 2 : SOMMAIRE ==========
slide = prs.slides.add_slide(prs.slide_layouts[1])  # Layout avec titre et contenu

# Titre
title = slide.shapes.title
title.text = "📋 Sommaire"
title.text_frame.paragraphs[0].font.size = Pt(44)
title.text_frame.paragraphs[0].font.bold = True
title.text_frame.paragraphs[0].font.color.rgb = PRIMARY_COLOR

# Contenu
content = slide.placeholders[1]
tf = content.text_frame
tf.text = "1. Domaine"
p = tf.add_paragraph()
p.text = "2. Dataset"
p = tf.add_paragraph()
p.text = "3. Objectif"
p = tf.add_paragraph()
p.text = "4. Modèle"
p = tf.add_paragraph()
p.text = "5. Exploration du Dataset"
p = tf.add_paragraph()
p.text = "6. Conclusion"

for paragraph in tf.paragraphs:
    paragraph.font.size = Pt(28)
    paragraph.space_after = Pt(12)
    paragraph.font.color.rgb = TEXT_COLOR

# ========== PAGE 3 : DOMAINE ==========
slide = prs.slides.add_slide(prs.slide_layouts[1])

title = slide.shapes.title
title.text = "🎯 Domaine"
title.text_frame.paragraphs[0].font.size = Pt(44)
title.text_frame.paragraphs[0].font.bold = True
title.text_frame.paragraphs[0].font.color.rgb = PRIMARY_COLOR

content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Vision par Ordinateur / Sécurité Industrielle"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "• Application de sécurité pour la détection du port de casque"
p = tf.add_paragraph()
p.text = "• Surveillance en temps réel via webcam"
p = tf.add_paragraph()
p.text = "• Application de sécurité au travail"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Cas d'usage :"
p = tf.add_paragraph()
p.text = "  → Surveillance de chantiers"
p = tf.add_paragraph()
p.text = "  → Contrôle d'accès sécurisé"
p = tf.add_paragraph()
p.text = "  → Conformité sécurité au travail"
p = tf.add_paragraph()
p.text = "  → Prévention des accidents"

for paragraph in tf.paragraphs:
    paragraph.font.size = Pt(20)
    paragraph.space_after = Pt(8)
    paragraph.font.color.rgb = TEXT_COLOR

# ========== PAGE 4 : DATASET ==========
slide = prs.slides.add_slide(prs.slide_layouts[1])

title = slide.shapes.title
title.text = "📊 Dataset"
title.text_frame.paragraphs[0].font.size = Pt(44)
title.text_frame.paragraphs[0].font.bold = True
title.text_frame.paragraphs[0].font.color.rgb = PRIMARY_COLOR

content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Modèle pré-entraîné utilisé :"
p = tf.add_paragraph()
p.text = "  • YOLOv8n (entraîné sur COCO)"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Dataset COCO (indirectement utilisé) :"
p = tf.add_paragraph()
p.text = "  • ~330K images"
p = tf.add_paragraph()
p.text = "  • ~2.5M instances annotées"
p = tf.add_paragraph()
p.text = "  • 80 classes d'objets"
p = tf.add_paragraph()
p.text = "  • Classe 'person' : ~1.5M instances"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Détection de casque :"
p = tf.add_paragraph()
p.text = "  • Approche hybride (YOLO + analyse couleur)"
p = tf.add_paragraph()
p.text = "  • Couleurs ciblées : blanc, jaune, rouge, bleu"

for paragraph in tf.paragraphs:
    paragraph.font.size = Pt(18)
    paragraph.space_after = Pt(6)
    paragraph.font.color.rgb = TEXT_COLOR

# ========== PAGE 5 : OBJECTIF ==========
slide = prs.slides.add_slide(prs.slide_layouts[1])

title = slide.shapes.title
title.text = "🎯 Objectif"
title.text_frame.paragraphs[0].font.size = Pt(44)
title.text_frame.paragraphs[0].font.bold = True
title.text_frame.paragraphs[0].font.color.rgb = PRIMARY_COLOR

content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Objectif principal :"
p = tf.add_paragraph()
p.text = "Détecter automatiquement si les personnes portent un casque de sécurité"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Fonctionnalités :"
p = tf.add_paragraph()
p.text = "  ✓ Détecter les personnes dans le champ de vision"
p = tf.add_paragraph()
p.text = "  ✓ Analyser la région de la tête de chaque personne"
p = tf.add_paragraph()
p.text = "  ✓ Identifier la présence d'un casque"
p = tf.add_paragraph()
p.text = "  ✓ Afficher des alertes visuelles si absence de casque"
p = tf.add_paragraph()
p.text = "  ✓ Fournir des statistiques en temps réel"

for paragraph in tf.paragraphs:
    paragraph.font.size = Pt(20)
    paragraph.space_after = Pt(8)
    paragraph.font.color.rgb = TEXT_COLOR

# ========== PAGE 6 : MODÈLE ==========
slide = prs.slides.add_slide(prs.slide_layouts[1])

title = slide.shapes.title
title.text = "🤖 Modèle"
title.text_frame.paragraphs[0].font.size = Pt(44)
title.text_frame.paragraphs[0].font.bold = True
title.text_frame.paragraphs[0].font.color.rgb = PRIMARY_COLOR

content = slide.placeholders[1]
tf = content.text_frame
tf.text = "YOLOv8n (You Only Look Once version 8 Nano)"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Caractéristiques techniques :"
p = tf.add_paragraph()
p.text = "  • Architecture : YOLOv8n"
p = tf.add_paragraph()
p.text = "  • Paramètres : 3,151,904"
p = tf.add_paragraph()
p.text = "  • Couches : 72 couches (fused)"
p = tf.add_paragraph()
p.text = "  • GFLOPs : 8.7 GFLOPs"
p = tf.add_paragraph()
p.text = "  • Type : Modèle pré-entraîné (transfer learning)"
p = tf.add_paragraph()
p.text = "  • Dataset d'entraînement : COCO"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Pipeline de détection :"
p = tf.add_paragraph()
p.text = "  1. YOLOv8 détecte les personnes"
p = tf.add_paragraph()
p.text = "  2. Extraction région de la tête (30% supérieur)"
p = tf.add_paragraph()
p.text = "  3. Analyse HSV pour détecter couleurs de casque"
p = tf.add_paragraph()
p.text = "  4. Seuil : >15% pixels correspondant aux couleurs"

for paragraph in tf.paragraphs:
    paragraph.font.size = Pt(18)
    paragraph.space_after = Pt(6)
    paragraph.font.color.rgb = TEXT_COLOR

# ========== PAGE 7 : EXPLORATION DU DATASET ==========
slide = prs.slides.add_slide(prs.slide_layouts[1])

title = slide.shapes.title
title.text = "🔍 Exploration du Dataset"
title.text_frame.paragraphs[0].font.size = Pt(44)
title.text_frame.paragraphs[0].font.bold = True
title.text_frame.paragraphs[0].font.color.rgb = PRIMARY_COLOR

content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Dataset utilisé (indirectement) :"
p = tf.add_paragraph()
p.text = "  • COCO Dataset via YOLOv8 pré-entraîné"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Statistiques COCO :"
p = tf.add_paragraph()
p.text = "  • ~330K images annotées"
p = tf.add_paragraph()
p.text = "  • ~2.5M instances annotées"
p = tf.add_paragraph()
p.text = "  • 80 classes d'objets"
p = tf.add_paragraph()
p.text = "  • Classe 'person' : ~1.5M instances"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Limitations actuelles :"
p = tf.add_paragraph()
p.text = "  ⚠ Pas de dataset spécifique aux casques"
p = tf.add_paragraph()
p.text = "  ⚠ Détection basée sur la couleur (approximation)"
p = tf.add_paragraph()
p.text = "  ⚠ Pas de métriques de performance sur dataset de test"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Recommandations :"
p = tf.add_paragraph()
p.text = "  → Créer/collecter dataset avec casques annotés"
p = tf.add_paragraph()
p.text = "  → Entraîner modèle YOLOv8 personnalisé"
p = tf.add_paragraph()
p.text = "  → Métriques : Precision, Recall, mAP@0.5"

for paragraph in tf.paragraphs:
    paragraph.font.size = Pt(18)
    paragraph.space_after = Pt(6)
    paragraph.font.color.rgb = TEXT_COLOR

# ========== PAGE 8 : CONCLUSION ==========
slide = prs.slides.add_slide(prs.slide_layouts[1])

title = slide.shapes.title
title.text = "📝 Conclusion"
title.text_frame.paragraphs[0].font.size = Pt(44)
title.text_frame.paragraphs[0].font.bold = True
title.text_frame.paragraphs[0].font.color.rgb = PRIMARY_COLOR

content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Résumé du projet :"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "✓ Système fonctionnel de détection en temps réel"
p = tf.add_paragraph()
p.text = "✓ Utilise YOLOv8 pour détection de personnes"
p = tf.add_paragraph()
p.text = "✓ Analyse couleur pour détection de casques"
p = tf.add_paragraph()
p.text = "✓ Interface web moderne avec Flask"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Technologies utilisées :"
p = tf.add_paragraph()
p.text = "  • Python, Flask, OpenCV"
p = tf.add_paragraph()
p.text = "  • YOLOv8 (Ultralytics)"
p = tf.add_paragraph()
p.text = "  • PyTorch, NumPy"
p = tf.add_paragraph()
p.text = ""
p = tf.add_paragraph()
p.text = "Perspectives d'amélioration :"
p = tf.add_paragraph()
p.text = "  → Entraînement modèle personnalisé"
p = tf.add_paragraph()
p.text = "  → Amélioration précision détection"
p = tf.add_paragraph()
p.text = "  → Support multi-caméras"

for paragraph in tf.paragraphs:
    paragraph.font.size = Pt(20)
    paragraph.space_after = Pt(8)
    paragraph.font.color.rgb = TEXT_COLOR

# Sauvegarder la présentation
output_path = "Presentation_Detection_Casque.pptx"
prs.save(output_path)
print(f"✅ Présentation créée avec succès : {output_path}")
