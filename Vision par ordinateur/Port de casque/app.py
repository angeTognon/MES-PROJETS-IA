"""
Application Flask pour la détection de port de casque en temps réel
"""
from flask import Flask, render_template, Response
import cv2
from helmet_detector import HelmetDetector

app = Flask(__name__)
detector = HelmetDetector()

def generate_frames():
    """Génère les frames vidéo avec détection de casque"""
    cap = cv2.VideoCapture(0)  # Utilise la caméra par défaut
    
    if not cap.isOpened():
        print("Erreur: Impossible d'ouvrir la caméra")
        return
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Détecter les casques
        frame = detector.detect_and_draw(frame)
        
        # Encoder le frame en JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue
        
        frame_bytes = buffer.tobytes()
        
        # Format pour le streaming MJPEG
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
    
    cap.release()

@app.route('/')
def index():
    """Page d'accueil"""
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    """Route pour le streaming vidéo"""
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)

