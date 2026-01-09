"""
Module de détection de casque utilisant YOLOv8
"""
import cv2
from ultralytics import YOLO
import numpy as np

class HelmetDetector:
    def __init__(self, model_path='yolov8n.pt', use_custom_model=False):
        """
        Initialise le détecteur de casque
        
        Args:
            model_path: Chemin vers le modèle YOLO
                       - 'yolov8n.pt' : Modèle standard (détection personnes + couleur)
                       - 'best.pt' ou autre : Modèle personnalisé entraîné (détection directe casques)
            use_custom_model: Si True, utilise le modèle personnalisé pour détecter directement les casques
        """
        print("Chargement du modèle YOLO...")
        self.model = YOLO(model_path)
        self.model.fuse()
        
        # Détecter si c'est un modèle personnalisé ou standard
        self.use_custom_model = use_custom_model
        
        # Vérifier si le modèle détecte directement les casques
        if 'helmet' in self.model.names.values() or use_custom_model:
            # Modèle personnalisé : détecte directement les casques
            self.use_custom_model = True
            # Trouver l'ID de la classe casque
            self.helmet_class_id = None
            for class_id, class_name in self.model.names.items():
                if 'helmet' in class_name.lower():
                    self.helmet_class_id = class_id
                    break
            if self.helmet_class_id is None:
                self.helmet_class_id = 0  # Par défaut, première classe
            print(f"✅ Modèle personnalisé chargé! Classe casque: {self.helmet_class_id}")
        else:
            # Modèle standard : détection de personnes + analyse couleur
            self.use_custom_model = False
            self.person_class_id = 0
            print("✅ Modèle standard chargé (détection personnes + couleur)")
        
        print("Modèle chargé avec succès!")
    
    def detect_and_draw(self, frame):
        """
        Détecte les casques dans une frame et dessine les résultats
        
        Args:
            frame: Image BGR (OpenCV format)
            
        Returns:
            frame: Image avec les détections dessinées
        """
        # Exécuter la détection
        results = self.model(frame, verbose=False)
        
        # Compteurs
        people_count = 0
        helmets_detected = 0
        
        # Traiter les résultats selon le type de modèle
        if self.use_custom_model:
            # MODÈLE PERSONNALISÉ : Détection directe des casques
            for result in results:
                boxes = result.boxes
                for box in boxes:
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    confidence = box.conf[0].cpu().numpy()
                    class_id = int(box.cls[0].cpu().numpy())
                    
                    # Filtrer par confiance (seuil à 0.5)
                    if confidence < 0.5:
                        continue
                    
                    # Détecter les casques directement
                    if class_id == self.helmet_class_id:
                        helmets_detected += 1
                        # Dessiner le rectangle pour le casque
                        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 255), 2)
                        cv2.putText(frame, f'Casque: {confidence:.2f}', 
                                  (int(x1), int(y1) - 10), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            
            # Pour les modèles personnalisés, on compte aussi les personnes pour les stats
            # (nécessite un modèle qui détecte aussi les personnes, ou on peut utiliser un second modèle)
            people_count = helmets_detected  # Approximation pour l'affichage
        
        else:
            # MODÈLE STANDARD : Détection de personnes + analyse couleur
            for result in results:
                boxes = result.boxes
                for box in boxes:
                    # Obtenir les coordonnées
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    confidence = box.conf[0].cpu().numpy()
                    class_id = int(box.cls[0].cpu().numpy())
                    class_name = self.model.names[class_id]
                    
                    # Filtrer par confiance (seuil à 0.5)
                    if confidence < 0.5:
                        continue
                    
                    # Détecter les personnes
                    if class_id == self.person_class_id:
                        people_count += 1
                        # Dessiner le rectangle pour la personne
                        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
                        cv2.putText(frame, f'Person: {confidence:.2f}', 
                                  (int(x1), int(y1) - 10), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                        
                        # Analyser la région de la tête pour détecter un casque
                        head_region = self._extract_head_region(frame, x1, y1, x2, y2)
                        has_helmet = self._detect_helmet_in_region(head_region)
                        
                        if has_helmet:
                            helmets_detected += 1
                            # Dessiner un indicateur de casque
                            cv2.putText(frame, 'CASQUE DETECTE', 
                                      (int(x1), int(y1) - 30), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                            cv2.circle(frame, (int(x1 + (x2-x1)/2), int(y1)), 5, (0, 255, 255), -1)
                        else:
                            # Avertissement si pas de casque
                            cv2.putText(frame, 'PAS DE CASQUE!', 
                                      (int(x1), int(y1) - 30), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        # Afficher les statistiques
        stats_text = f'Personnes: {people_count} | Casques: {helmets_detected}'
        cv2.putText(frame, stats_text, (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Avertissement global si personnes sans casque
        if people_count > 0 and helmets_detected < people_count:
            warning_text = f'ATTENTION: {people_count - helmets_detected} personne(s) sans casque!'
            cv2.putText(frame, warning_text, (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        
        return frame
    
    def _extract_head_region(self, frame, x1, y1, x2, y2):
        """
        Extrait la région de la tête d'une personne détectée
        
        Args:
            frame: Image complète
            x1, y1, x2, y2: Coordonnées de la bounding box de la personne
            
        Returns:
            head_region: Région de la tête (haut du rectangle de la personne)
        """
        height = y2 - y1
        head_height = int(height * 0.3)  # Les 30% supérieurs représentent la tête
        
        head_y1 = max(0, int(y1))
        head_y2 = min(frame.shape[0], int(y1 + head_height))
        head_x1 = max(0, int(x1))
        head_x2 = min(frame.shape[1], int(x2))
        
        return frame[head_y1:head_y2, head_x1:head_x2]
    
    def _detect_helmet_in_region(self, head_region):
        """
        Détecte la présence d'un casque dans la région de la tête
        Utilise une approche améliorée basée sur la couleur, la forme et la texture
        pour distinguer les casques des cheveux
        
        Args:
            head_region: Image de la région de la tête
            
        Returns:
            bool: True si un casque est détecté
        """
        if head_region.size == 0:
            return False
        
        # Vérifier la taille minimale de la région
        if head_region.shape[0] < 20 or head_region.shape[1] < 20:
            return False
        
        # Convertir en HSV pour une meilleure détection de couleur
        hsv = cv2.cvtColor(head_region, cv2.COLOR_BGR2HSV)
        gray = cv2.cvtColor(head_region, cv2.COLOR_BGR2GRAY)
        
        # Détecter les couleurs communes des casques (blanc, jaune, rouge, bleu)
        # Masques pour différentes couleurs de casque - seuils ajustés pour être plus stricts
        lower_white = np.array([0, 0, 220])  # Plus strict pour éviter les cheveux clairs
        upper_white = np.array([180, 25, 255])
        
        lower_yellow = np.array([20, 120, 120])  # Plus strict
        upper_yellow = np.array([30, 255, 255])
        
        lower_red1 = np.array([0, 120, 120])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([170, 120, 120])
        upper_red2 = np.array([180, 255, 255])
        
        lower_blue = np.array([100, 120, 120])  # Plus strict
        upper_blue = np.array([130, 255, 255])
        
        # Créer les masques
        mask_white = cv2.inRange(hsv, lower_white, upper_white)
        mask_yellow = cv2.inRange(hsv, lower_yellow, upper_yellow)
        mask_red = cv2.bitwise_or(
            cv2.inRange(hsv, lower_red1, upper_red1),
            cv2.inRange(hsv, lower_red2, upper_red2)
        )
        mask_blue = cv2.inRange(hsv, lower_blue, upper_blue)
        
        # Combiner tous les masques
        combined_mask = cv2.bitwise_or(mask_white, cv2.bitwise_or(mask_yellow, cv2.bitwise_or(mask_red, mask_blue)))
        
        # Calculer le pourcentage de pixels correspondant aux couleurs de casque
        total_pixels = head_region.shape[0] * head_region.shape[1]
        if total_pixels == 0:
            return False
        
        matching_pixels = cv2.countNonZero(combined_mask)
        percentage = (matching_pixels / total_pixels) * 100
        
        # FILTRE 1: Pourcentage minimum augmenté (de 15% à 25%)
        if percentage < 25:
            return False
        
        # FILTRE 2: Analyse de forme - les casques ont des contours plus réguliers
        # Trouver les contours dans le masque
        contours, _ = cv2.findContours(combined_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if len(contours) == 0:
            return False
        
        # Trouver le plus grand contour
        largest_contour = max(contours, key=cv2.contourArea)
        contour_area = cv2.contourArea(largest_contour)
        
        # Le contour doit représenter au moins 20% de la région de la tête
        if (contour_area / total_pixels) < 0.20:
            return False
        
        # FILTRE 3: Analyse de circularité - les casques sont plus ronds que les cheveux
        perimeter = cv2.arcLength(largest_contour, True)
        if perimeter > 0:
            circularity = 4 * np.pi * contour_area / (perimeter * perimeter)
            # Les casques ont une circularité plus élevée (proche de 1 = cercle parfait)
            # Seuil ajusté pour distinguer des cheveux (qui sont plus irréguliers)
            if circularity < 0.3:  # Trop irrégulier = probablement des cheveux
                return False
        
        # FILTRE 4: Analyse de texture - les casques sont plus uniformes que les cheveux
        # Calculer l'écart-type de la région de couleur (casques = plus uniforme)
        masked_region = cv2.bitwise_and(head_region, head_region, mask=combined_mask)
        masked_gray = cv2.cvtColor(masked_region, cv2.COLOR_BGR2GRAY)
        non_zero_pixels = masked_gray[masked_gray > 0]
        
        if len(non_zero_pixels) > 0:
            std_dev = np.std(non_zero_pixels)
            # Les casques ont généralement une variance plus faible (plus uniformes)
            # Les cheveux ont plus de variation (texture, reflets)
            if std_dev > 50:  # Trop de variation = probablement des cheveux
                return False
        
        # FILTRE 5: Analyse de position - les casques sont généralement en haut de la tête
        # Vérifier que la zone détectée est bien dans le haut de la région
        M = cv2.moments(largest_contour)
        if M["m00"] > 0:
            cy = int(M["m01"] / M["m00"])  # Centre Y du contour
            head_height = head_region.shape[0]
            # Le centre doit être dans les 60% supérieurs (casque = haut de la tête)
            if cy > head_height * 0.6:
                return False
        
        # FILTRE 6: Analyse de compacité - les casques forment des zones plus compactes
        # Calculer le rapport largeur/hauteur du rectangle englobant
        x, y, w, h = cv2.boundingRect(largest_contour)
        if h > 0:
            aspect_ratio = w / h
            # Les casques sont généralement plus larges que hauts (aspect ratio > 1.2)
            # ou ont une forme plus équilibrée que les cheveux
            if aspect_ratio < 0.7 or aspect_ratio > 2.5:  # Trop étroit ou trop large
                return False
        
        # Si tous les filtres passent, c'est probablement un casque
        return True

