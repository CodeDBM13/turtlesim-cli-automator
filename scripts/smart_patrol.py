#!/usr/bin/env python3
import os
import time

# --- VARIABLES DE CONFIGURATION (Niveau Python 3 for Robotics) ---
# Tu peux changer ces valeurs ici, et tout le programme s'adaptera
LINEAR_SPEED = 5.0   # Vitesse d'avance
ANGULAR_SPEED = 3.5  # Vitesse de rotation pour l'évitement
SAFETY_TIME = 10.0    # Temps de patrouille avant de tourner
# -----------------------------------------------------------------

def move_turtle(linear, angular):
    """Envoie une commande de mouvement à la tortue via le CLI ROS 2"""
    cmd = f'ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{{linear: {{x: {linear}}}, angular: {{z: {angular}}}}}"'
    # On utilise > /dev/null pour ne pas polluer ton terminal avec les messages de confirmation de ROS
    os.system(cmd + " > /dev/null 2>&1")

def main():
    print(f"Lancement du Patrouilleur Intelligent (Vitesse: {LINEAR_SPEED})...")
    print("Appuyez sur Ctrl+C pour arrêter.")
    
    try:
        while True:
            # 1. PHASE DE PATROUILLE
            print(">>> Patrouille en ligne droite...")
            move_turtle(LINEAR_SPEED, 0.0)
            time.sleep(SAFETY_TIME)
            
            # 2. PHASE D'ÉVITEMENT (Simulée pour l'instant)
            print(">>> Changement de direction pour éviter un obstacle...")
            # On s'arrête d'avancer et on tourne
            move_turtle(0.0, ANGULAR_SPEED)
            time.sleep(1.0)

    except KeyboardInterrupt:
        print("\nArrêt du programme par l'utilisateur.")
        # On arrête la tortue avant de quitter
        move_turtle(0.0, 0.0)

if __name__ == "__main__":
    main()

