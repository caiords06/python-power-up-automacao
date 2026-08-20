"""Mostra a posição atual do cursor para calibrar as coordenadas do .env."""

import time

import pyautogui


print("Posicione o mouse no ponto desejado. Captura em 5 segundos...")
time.sleep(5)
print(f"Posição atual: {pyautogui.position()}")
