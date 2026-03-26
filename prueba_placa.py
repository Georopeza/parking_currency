import cv2
import easyocr

# 1. Configuración del lector de texto (OCR) - Cargamos el idioma español/inglés
reader = easyocr.Reader(['es', 'en'])

# 2. Fuente de video: 
# Usa 0 para la webcam de la laptop. 
# Usa 'http://192.168.1.XX:8080/video' si usas IP Webcam en el celular.
cap = cv2.VideoCapture(0)

print("Sistema iniciado. Presiona 's' para escanear placa o 'q' para salir.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Definimos las coordenadas de nuestra "Zona de Interés" (ROI)
    # Ajusta estos valores según dónde coloques tu cámara
    height, width, _ = frame.shape
    x1, y1 = int(width * 0.3), int(height * 0.4)
    x2, y2 = int(width * 0.7), int(height * 0.7)

    # Dibujamos el rectángulo de la zona de detección en pantalla
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.putText(frame, "ZONA DE DETECCION", (x1, y1 - 10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    cv2.imshow("Prototipo Tesis - Control de Aforo", frame)

    key = cv2.waitKey(1)
    
    # Si presionas 's', procesamos lo que hay dentro del cuadro
    if key == ord('s'):
        # Recortamos la imagen solo en la zona del cuadro
        placa_img = frame[y1:y2, x1:x2]
        
        # Pasamos la imagen al OCR
        print("Analizando placa...")
        resultado = reader.readtext(placa_img)

        if resultado:
            # Extraemos el texto detectado
            texto_placa = resultado[0][-2].upper()
            print(f"--- VEHICULO DETECTADO: {texto_placa} ---")
            # Aquí es donde luego conectarás la Base de Datos
        else:
            print("No se detectó texto claro. Intenta de nuevo.")

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()