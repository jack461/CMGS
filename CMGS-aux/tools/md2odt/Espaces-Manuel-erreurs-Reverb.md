---
title: "Espaces — erreurs des réverbérations"
lang: fr-FR
---

# Les codes d'erreur

## Les réverbérations

Ces erreurs sont notées dans le journal sous la forme « ERR: 2511 Espaces settings (word n) : decay : … » pour les blocs
Reverb des settings (rien n'est changé), et « ERR: 2515 Reverb A : export : … » pour l'export.

| Code      | Sens                                                                                                                           |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------|
| 2510      | Reverb : une réverbération A, B, C, D (ou 1 à 4) est attendue après Reverb                                                                   |
| 2511      | Reverb : une valeur hors de sa plage (les réglages, ceux des curseurs du module ; return, send, dry : des dB ou Off ; channels 1 à 128 ; nearest 1 à 8 ; depth −100 à 100) |
| 2512      | Reverb : un mot de la liste de la clé est attendu (on, preset, matrix, loop, tailmode, delays, law, uni)                                    |
| 2513      | Reverb : après mod, une entrée est attendue (Decay, Damping, Size ; Dry p, Send p) ; après send, dry, mod Dry, mod Send, un projecteur de 1 à 24 |
| 2514      | Reverb, mod : une source est attendue : B1 à B64 (ou 1 à 64), None ou Off                                                                   |
| 2515      | Reverb, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n'a pas pu être écrit |
