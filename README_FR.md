# Les jeux Cave SH-3 (CV1000) sur Taito Egret II mini

Par **Kris38Isere** (tests et mesures sur la console) avec **Claude**, l'IA
d'Anthropic (code). [English version](README.md)

Deathsmiles, Espgaluda II, Ibara et les autres jeux Cave de cette famille
étaient trop lourds pour l'Egret II mini. Ce coeur d'émulation modifié les rend
jouables avec le Batocera v36 d'acm-cfw.

| Deathsmiles, sur une Egret II mini | Avant | Maintenant |
|---|---|---|
| premier niveau et son boss, moyenne | 13 à 15 images/s | **environ 60 images/s** |
| niveau de la lave (le plus lourd essayé), moyenne | non mesuré | **54 images/s** |
| niveau de la lave, écran rempli de tirs et d'ennemis (moyenne sur 2 s) | non mesuré | 46 images/s |
| écran titre | non mesuré | **60 images/s** |

La pleine vitesse est de 60. Quand l'écran est rempli de tirs, d'ennemis et
d'explosions, le jeu ralentit et le son peut grésiller : la console n'a plus de puissance en réserve. Cette
version a été jouée du début au générique de fin sans plantage.

**Les autres jeux.** Ces 12 jeux ont aussi été essayés sur la console, et tous
tournent bien : Akai Katana, DoDonPachi Dai-Fukkatsu 1.5, Deathsmiles MegaBlack
Label, Espgaluda II, Ibara, Ibara Kuro Black Label, Muchi Muchi Pork!,
Mushihime-Sama, Mushihime-Sama Futari 1.5, Futari Black Label, Puzzle!
Mushihime-Tama et Pink Sweets. Il y a de légers ralentissements quand l'écran se
remplit de tirs, d'ennemis et d'explosions, surtout pendant les boss. C'est un
ressenti en jouant, pas une mesure : vos chiffres sont les bienvenus.

> **Aucune ROM n'est incluse. Merci de ne pas en demander ni de poster de liens.**

## Ce qu'il te faut

- une Egret II mini déjà sous Batocera (version acm-cfw) avec une carte SD
- un PC avec un lecteur de carte SD
- tes propres ROMs
- une dizaine de minutes

## Pas à pas

**1. Sauvegarde ta carte SD.** Copie au moins le dossier `system` du lecteur
SHARE sur ton PC.

**2. Ouvre la carte sur le PC.** Éteins la console et mets la carte dans le PC.
Windows affiche deux lecteurs : BATOCERA et SHARE. Tout se passe sur SHARE. Si
Windows propose de formater un lecteur, refuse.

**3. Copie le coeur.** Décompresse le téléchargement. Copie le dossier `system`
qui se trouve dans `sdcard` à la racine de SHARE et accepte la fusion. Tu as
maintenant `system/coeur-mame/` avec 3 fichiers.

**4. Active-le.** Cherche `custom.sh` dans le dossier `system` de SHARE.

- *Il n'y en a pas :* copies-y `custom_example.sh` et renomme-le `custom.sh`.
- *Il y en a un :* ne le remplace pas, il sert peut-être à autre chose.
  Ouvre-le avec le Bloc-notes et ajoute cette ligne juste sous la première
  (`#!/bin/bash`) :

      bash /userdata/system/coeur-mame/activer.sh "$1"

  Enregistre. Le Bloc-notes doit toujours indiquer « Unix (LF) » en bas à
  droite, et le fichier ne doit pas devenir `custom.sh.txt`.

**5. Copie tes jeux** dans `roms/mame` sur SHARE, sans les décompresser.

**6. Joue.** Remets la carte, démarre la console et attends une minute.
Actualise la liste des jeux. Dans les options avancées de chaque jeu, choisis
**libretro: mame078plus**, puis lance-le.

## Noms des jeux

| Jeu | Fichier |
|---|---|
| Deathsmiles | `deathsml.zip` |
| Deathsmiles MegaBlack Label | `dsmbl.zip` |
| Mushihime-Sama | `mushisam.zip` |
| Mushihime-Sama Futari 1.5 | `futari15.zip` |
| Mushihime-Sama Futari Black Label | `futaribl.zip` |
| Puzzle! Mushihime-Tama | `mushitam.zip` |
| Espgaluda II | `espgal2.zip` / `espgal2a.zip` / `espgal2b.zip` |
| Ibara | `ibara.zip` / `ibarao.zip` |
| Ibara Kuro Black Label | `ibarablk.zip` |
| Pink Sweets | `pinkswts.zip` |
| Muchi Muchi Pork! | `mmpork.zip` |
| DoDonPachi Dai-Fukkatsu 1.5 | `ddpdfk.zip` |
| DoDonPachi Dai-Fukkatsu Black Label | `dfkbl.zip` |
| Akai Katana | `akatana.zip` |
| DoDonPachi SaiDaiOuJou | `ddpsdoj.zip` |

Plusieurs noms : ce sont des versions différentes du même jeu. Le coeur refuse
une version qui ne correspond pas à son nom. La section suivante explique
comment trouver la tienne.

## Si ça ne marche pas

Ouvre `resultat_coeur.txt`, à la racine de SHARE. Il est écrit à chaque
démarrage.

| Il indique | Signification |
|---|---|
| le fichier n'existe pas | `custom.sh` n'a pas été lancé : revois l'étape 4 |
| `OK : le nouveau coeur est actif` | le coeur est en place |
| `ECHEC` | le coeur n'a pas pu être chargé, celui d'origine reste utilisé |
| `deathsml : OK` | bonne version du jeu |
| `ibara : A RENOMMER / RENAME TO ibarao.zip` | renomme le zip (pas les fichiers à l'intérieur) |
| `PROBLEME / WRONG SET` | cette version du jeu n'est pas connue |

- *Écran noir puis retour au menu :* presque toujours un mauvais nom ou une
  mauvaise version.
- *Très lent :* le jeu utilise sans doute un autre coeur, revois l'étape 6.
- *Une ancienne sauvegarde instantanée ne se charge pas :* celles du coeur
  précédent ne sont pas compatibles. Lance le jeu normalement.

Pour voir la vitesse : menu RetroArch (Hotkey + bouton du bas) > Réglages >
Affichage à l'écran > Notifications à l'écran > Affichage des notifications >
Afficher le nombre d'images/s.

## Désinstaller

Retire la ligne ajoutée dans `custom.sh` et redémarre. Rien n'a été modifié
dans la partition système.

## Comment ça marche, en mots simples

La borne d'arcade a son propre processeur et sa propre puce graphique. La
console doit imiter les deux, avec un petit processeur à 4 coeurs.

1. **Une mémoire simplifiée.** Le coeur imitait la mémoire du processeur de la
   borne dans les moindres détails, et ça prenait la plus grande partie du
   temps. Cette version se contente d'une estimation. C'est la contrepartie :
   les ralentissements peuvent différer de la vraie borne.
2. **Quatre coeurs au lieu d'un.** L'écran est découpé en bandes, dessinées par
   les 3 coeurs qui ne faisaient rien, pendant que le premier fait tourner le
   jeu.
3. **Plus d'attente inutile.** Le jeu demandait des milliers de fois par image
   si le dessin était terminé. Cette attente est maintenant sautée.
4. **Un code traduit plus petit.** Le code du jeu est traduit pour le
   processeur de la console. Plus compact, il tient mieux dans ses petites
   mémoires cache.
5. **Un son plus léger.** La musique est décodée quatre nombres à la fois, avec
   une différence trop petite pour être entendue.

À chaque démarrage, le script vérifie que le coeur se charge, le met à la place
de celui d'origine jusqu'au prochain redémarrage, et demande au processeur de
rester à sa vitesse maximale normale (sans surcadençage).

Les détails pour les développeurs et la compilation sont dans la
[version anglaise](README.md#for-developers).

## Crédits et licence

- L'équipe de MAME et les auteurs du pilote CV1000 (David Haywood, Luca Elia,
  MetalliC, buffi et d'autres)
- zanac, pour les jeux CV1000 et le recompilateur SH-3 dans MAME 2003-Plus, et
  l'équipe MAME 2003-Plus / libretro
- acm-cfw, pour Batocera sur l'Egret II mini
- Kris38Isere pour les tests et les mesures, Claude (Anthropic) pour le code du
  patch

Licence MAME non commerciale, voir [LICENSE.md](LICENSE.md) : ne pas vendre,
seul ou sur une carte, et ne pas distribuer avec des ROMs. Sans garantie.
