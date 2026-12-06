# WQV Palm

**Récupérez les photos de votre Casio Wrist Camera avec un Palm.**

WQV Palm est une appli Palm OS gratuite qui récupère par infrarouge les photos des montres-caméras
Casio **WQV-1, WQV-2, WQV-3 et WQV-10**. Une seule appli pour les quatre montres : elle reconnaît le
modèle toute seule. Après un HotSync, ouvrez les photos dans votre navigateur ou sortez-les avec un
petit script.

📸 **Fait par c0lvert.** Des photos prises avec ces montres sur Instagram : **[@c0lvert](https://instagram.com/c0lvert)**

*English version: [README.md](README.md)*

## Matériel

| | Compatible | Testé sur du vrai matériel |
| --- | --- | --- |
| **Montre** | WQV-1, WQV-2, WQV-3, WQV-10 | WQV-1, WQV-3 |
| **Palm** | Palm OS 3.3 à 4.x avec infrarouge : m100, m105, m125, m130, m500, m505, m515, i705, Palm IIIx/V/Vx/VII mis à jour en 3.3 ou plus, Visor Platinum/Prism/Edge, Sony Clié sous OS 3.5 à 4.x… | Palm m100 (Palm OS 3.5) |
| **Ordinateur** | Tout ce qui fait tourner le HotSync (Palm Desktop) et un navigateur web | Windows 11 |

* Les appareils sous **Palm OS 5** (Tungsten, Zire 71/72, Treo, Clié NX/TH/UX…) ne sont pas testés.
  Les retours sont bienvenus.
* Les Palm sous Palm OS 3.0 à 3.2 (Palm III, IIIx et V d'origine, premier Visor) sont trop anciens.
  Des mises à jour vers Palm OS 3.3 existent pour la plupart.
* La WQV-2 et la WQV-10 n'ont pas encore été essayées. Si vous en avez une, dites-nous comment ça se
  passe.

## Nouveau sur Palm ? Commencez ici

Vous venez d'acheter un Palm ? Voici comment le faire communiquer avec votre ordinateur. Ça ne se fait
qu'une fois.

**Ce qu'il vous faut**
* Un Palm avec infrarouge (voir le tableau plus haut) et des **piles neuves**. Le m100 prend deux piles
  AAA.
* Son **socle ou câble HotSync**. Les anciens Palm (m100, m105, Palm III/V) utilisent un socle
  **série** : sur un PC récent, il faut aussi un **adaptateur USB-série** (quelques euros). Les Palm
  plus récents (série m500, Zire, Tungsten) utilisent l'**USB**.
* Un ordinateur sous **Windows** (Windows 10 et 11 marchent). Palm Desktop ne tourne pas sur les Mac
  récents.

**1. Installez Palm Desktop.** Il contient le **HotSync Manager**, le programme qui parle au Palm.
Téléchargez Palm Desktop 6.2.2 sur [PalmDB](https://palmdb.net/app/palm-desktop) et choisissez
l'**installation complète**. Quand on vous le demande, donnez un nom d'utilisateur à votre Palm : ce sera
le nom de votre dossier.
* Socle USB sous Windows 10/11 : installez aussi les **pilotes USB Aceeca**, dont le lien est sur la
  même page.
* Si votre Palm ne se synchronise pas (anciens Palm comme le m100) : lancez le **correctif HotSync
  « legacy » de PimlicoSoft**, lui aussi sur cette page.

**2. Réglez le HotSync Manager.** Son icône (des flèches rouge et bleue en cercle) est à côté de
l'horloge. Cliquez dessus et cochez **Local USB** pour un socle USB, ou **Local Serial** pour un socle
série. Pour un socle série, choisissez aussi le port COM de votre adaptateur dans **Setup… > Local**
(le Gestionnaire de périphériques de Windows l'affiche sous « Ports (COM et LPT) »).

**3. Faites un premier HotSync.** Posez le Palm sur son socle et appuyez sur le **bouton HotSync** du
socle (ou touchez HotSync sur le Palm). La première fois, Palm Desktop demande à quel utilisateur ce Palm
appartient. Une fois terminé, votre ordinateur a un dossier `Backup` pour ce Palm.

**4. Installez des applis.** Double-cliquez sur un fichier `.prc` : Palm Desktop le met dans sa file
d'installation. Il est copié sur le Palm au HotSync suivant.

C'est tout : passez à la section suivante.

## Mode d'emploi

1. **Installez l'appli :** téléchargez [`WQVPalm-fr.prc`](app/WQVPalm-fr.prc) (français) ou
   [`WQVPalm-en.prc`](app/WQVPalm-en.prc) (anglais), double-cliquez dessus pour que Palm Desktop le
   mette en attente, puis faites un HotSync.
2. **Sur la montre :** appuyez sur **MODE** jusqu'à **IR COM**, choisissez **PC** (l'icône d'ordinateur
   sur la WQV-3/10), puis appuyez sur le **déclencheur** (SHUTTER). La montre attend l'ordinateur.
3. **Sur le Palm :** ouvrez WQV Palm et touchez **Recevoir**. Mettez les fenêtres infrarouges face à
   face, à 5-10 cm, posées sur une table, loin du soleil et des néons.
4. **Attendez** « *N* nouvelle(s) photo(s) ». Touchez l'écran ou un bouton du Palm pour annuler.
5. **Faites un HotSync.** `WQVPalm Photos.PDB` arrive dans le dossier `Backup` de votre utilisateur
   HotSync :
   * Windows : `Documents\Palm OS Desktop\<utilisateur>\Backup\` ou
     `C:\Program Files (x86)\Palm\<utilisateur>\Backup\`
   * macOS : `~/Documents/Palm/Users/<utilisateur>/Backup/`
6. **Récupérez les photos** avec l'une des deux solutions ci-dessous.

## Récupérer les photos : deux solutions

Les deux lisent `WQVPalm Photos.PDB`, mais aussi les bases des anciennes applis Palm de Casio :
**WQV Link** (`WQVLinkDB.PDB`, WQV-1/2) et **WQV Color Link** (un PDB par photo, WQV-3/10). Vous pouvez
donc aussi récupérer des photos transférées il y a des années. Les photos identiques ne sont gardées
qu'une fois.

### Solution 1 : le site (rien à installer)

Ouvrez **<https://nptzed.github.io/wqv-palm/>** et déposez vos fichiers PDB sur la montre.

* Les photos sont rangées par montre et par date. Cliquez sur une photo pour la voir en grand.
* Enregistrez-les une par une, ou cochez celles que vous voulez et téléchargez-les dans un fichier ZIP.
* Choisissez la taille des fichiers : d'origine, ou ×2, ×4, ×10 le nombre de pixels. Chaque pixel est
  simplement répété, sans lissage ni détail inventé.
* En français et en anglais. Rien n'est envoyé sur Internet : votre navigateur lit les fichiers sur
  votre ordinateur.
* Faites tourner la WQV-1 en 3D en la glissant. Ses boutons fonctionnent : FORWARD et REVERSE font
  défiler vos photos sur son écran, ADJUST l'éclaire.

### Solution 2 : le script Python

Pour ceux qui sont à l'aise avec la ligne de commande, ou pour traiter beaucoup de fichiers d'un coup.
Téléchargez [`wqv_extract.py`](wqv_extract.py), puis :

```
python wqv_extract.py "WQVPalm Photos.PDB" WQVLinkDB.PDB -o photos
```

Il écrit des PNG pour les WQV-1/2 et des JPEG pour les WQV-3/10 dans le dossier `photos`. Le titre et
la date de la montre sont gardés dans les fichiers. Il faut Python 3.8 ou plus récent, rien d'autre.

## Bon à savoir

* **Doublons :** la montre renvoie toutes ses photos à chaque fois. WQV Palm ignore celles déjà dans
  le Palm : transférer deux fois ne pose aucun problème.
* **Liaison coupée :** si le transfert s'arrête en route, l'appli recherche la montre et recommence
  (deux fois au plus). Les photos déjà arrivées sont gardées.
* **Mémoire :** une photo de WQV-1/2 prend environ 7 Ko, une de WQV-3/10 environ 5 Ko. Une WQV-1
  pleine (100 photos) demande environ 720 Ko de libre. La mémoire libre s'affiche en bas de l'écran de
  l'appli.
* **Photos datées du 1er janvier 2000 :** la date vient de l'horloge de la montre. Les photos prises
  avant son réglage ont cette date.
* **Case « WQV-3/10 à 115200 » :** ne la cochez que si votre WQV-3 ou WQV-10 n'est jamais trouvée.

## En cas de problème

| Message | Que faire |
| --- | --- |
| Infrarouge indisponible | Désactivez la **réception Beam** dans Prefs > Général sur le Palm, puis réessayez. |
| Aucune montre trouvée | Vérifiez que la montre attend sur l'écran PC, rapprochez les appareils, évitez la lumière forte, mettez des piles neuves dans les deux. |
| Mémoire du Palm pleine | Faites un HotSync, puis touchez **Effacer** dans l'appli, ou supprimez des applis inutiles. |
| Autre chose | Faites un HotSync et joignez `WQVPalm Journal.PDB` (même dossier Backup) à une [nouvelle issue](../../issues). Il contient chaque échange avec la montre. |

## Remerciements

* **Marcus Gröber** a documenté le protocole de la WQV-1 : <https://mgroeber.de/wqvprot.html>
* **Roger Braunstein (partlyhuman)** a retro-conçu les protocoles WQV-1/2 et WQV-3/10 sur de vraies
  montres dans [wqv-blink](https://github.com/partlyhuman/wqv-blink). Le code infrarouge de WQV Palm en
  est un portage.
* **cloakedkeys** a écrit [wqvpad](https://github.com/cloakedkeys/wqvpad), qui a servi de référence.
* **NNNN** a documenté le format de la base de WQV Link dans WQV_PDB_Tools.

## Licence

MIT, voir [LICENSE](LICENSE). Projet indépendant de Casio.
