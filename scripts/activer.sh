#!/bin/bash
# Active au demarrage le nouveau coeur MAME 2003-Plus (Deathsmiles, Cave SH-3).
# Rien n'est modifie dans le systeme : retirer de custom.sh la ligne
# qui appelle ce fichier et redemarrer suffit pour retrouver l'ancien coeur.
[ "${1:-start}" = "start" ] || exit 0

U=/userdata
NEUF=$U/system/coeur-mame/mame078plus_libretro.so
CIBLE=/usr/lib/libretro/mame078plus_libretro.so
LOG=$U/resultat_coeur.txt

{
  echo "=== $(date) ==="
  if [ ! -f "$NEUF" ]; then
    echo "ECHEC : fichier absent : $NEUF"
  elif [ ! -f "$CIBLE" ]; then
    echo "ECHEC : ce Batocera n'a pas le coeur attendu : $CIBLE"
    ls /usr/lib/libretro | grep -i mame
  elif ! python3 -c 'import ctypes,sys; print("Test de chargement OK, API", ctypes.CDLL(sys.argv[1]).retro_api_version())' "$NEUF"; then
    echo "ECHEC : la console ne peut pas charger le nouveau coeur (ancien conserve)."
  elif cmp -s "$NEUF" "$CIBLE"; then
    echo "OK : le nouveau coeur est deja actif."
  elif mount --bind "$NEUF" "$CIBLE" && cmp -s "$NEUF" "$CIBLE"; then
    echo "OK : le nouveau coeur est actif."
  else
    echo "ECHEC : activation impossible (ancien coeur conserve)."
  fi

  echo "Version du coeur : turbo 5 finale"
  echo "--- Processeur (vitesse maximale demandee, annulee au redemarrage)"
  for g in /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor; do
    [ -w "$g" ] && echo performance > "$g"
  done
  for f in scaling_governor scaling_cur_freq scaling_max_freq cpuinfo_max_freq; do
    echo "$f : $(cat /sys/devices/system/cpu/cpu0/cpufreq/$f 2>&1)"
  done
  echo "coeurs actifs : $(cat /sys/devices/system/cpu/online 2>&1)"
  echo "--- ROMs trouvees dans roms/mame"
  python3 "$U/system/coeur-mame/verifier_roms.py" "$U/roms/mame"
  echo "--- Memoire (Mo)"
  free -m
  cat /proc/swaps
  echo "--- Partition"
  grep " $U " /proc/mounts
} > "$LOG" 2>&1
sync
