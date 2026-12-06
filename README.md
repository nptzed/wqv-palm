# WQV Palm

**Get the photos out of your Casio Wrist Camera with a Palm.**

WQV Palm is a free Palm OS app that downloads the photos of the Casio **WQV-1, WQV-2, WQV-3 and
WQV-10** wrist camera watches over infrared. One app for all four watches: it detects the model by
itself. After a HotSync, open the photos in your browser or extract them with a small script.

📸 **Made by c0lvert.** See photos shot with these watches on Instagram: **[@c0lvert](https://instagram.com/c0lvert)**

*Version française : [README.fr.md](README.fr.md)*

## What you need

| | Supported | Tested on real hardware |
| --- | --- | --- |
| **Watch** | WQV-1, WQV-2, WQV-3, WQV-10 | WQV-1, WQV-3 |
| **Palm** | Palm OS 3.3 to 4.x with an infrared port: m100, m105, m125, m130, m500, m505, m515, i705, Palm IIIx/V/Vx/VII updated to 3.3+, Visor Platinum/Prism/Edge, Sony Clié on OS 3.5–4.x… | Palm m100 (Palm OS 3.5) |
| **Computer** | Anything with HotSync (Palm Desktop) and a web browser | Windows 11 |

* **Palm OS 5** devices (Tungsten, Zire 71/72, Treo, Clié NX/TH/UX…) are untested. Reports welcome.
* Palm OS 3.0–3.2 devices (Palm III, IIIx and V out of the box, the original Visor) are too old.
  Palm OS 3.3 updates exist for most of them.
* The WQV-2 and WQV-10 have not been tried yet. If you own one, please report how it goes.

## New to Palm? Start here

Just bought a Palm? Here is how to get it talking to your computer. You only do this once.

**What you need**
* A Palm with an infrared port (see the table above) and **fresh batteries**. The m100 takes two AAA.
* Its **HotSync cradle or cable**. Older Palms (m100, m105, Palm III/V) use a **serial** cradle: on a
  recent PC you also need a **USB-to-serial adapter** (a few euros). Later Palms (m500 series, Zire,
  Tungsten) use **USB**.
* A **Windows** computer (Windows 10 and 11 work). Palm Desktop does not run on recent Macs.

**1. Install Palm Desktop.** It includes **HotSync Manager**, the program that talks to the Palm.
Download Palm Desktop 6.2.2 from [PalmDB](https://palmdb.net/app/palm-desktop) and choose
**Complete install**. When asked, give your Palm a user name: it becomes the name of your folder.
* USB cradle on Windows 10/11: also install the **Aceeca USB drivers** linked on the same page.
* If your Palm doesn't sync (older Palms such as the m100): run the **legacy HotSync fix by
  PimlicoSoft**, also on that page.

**2. Set up HotSync Manager.** Its icon (red and blue arrows in a circle) sits next to the clock.
Click it and tick **Local USB** for a USB cradle, or **Local Serial** for a serial cradle. For a
serial cradle, also choose the COM port of your adapter in **Setup… > Local** (Windows Device Manager
shows it under "Ports (COM & LPT)").

**3. Do a first HotSync.** Put the Palm in its cradle and press the **HotSync button** on the cradle
(or tap HotSync on the Palm). The first time, Palm Desktop asks which user this Palm belongs to.
When it's done, your computer has a `Backup` folder for this Palm.

**4. Install apps.** Double-click a `.prc` file: Palm Desktop puts it in its install queue. It is
copied to the Palm at the next HotSync.

That's it: go to the next section.

## How to use it

1. **Install the app:** download [`WQVPalm-en.prc`](app/WQVPalm-en.prc) (English) or
   [`WQVPalm-fr.prc`](app/WQVPalm-fr.prc) (French), double-click it so Palm Desktop queues it,
   then HotSync.
2. **On the watch:** press **MODE** until **IR COM**, choose **PC** (the PC icon on the WQV-3/10),
   then press the **shutter** button. The watch waits for the computer.
3. **On the Palm:** open WQV Palm and tap **Receive**. Put the two infrared windows face to face,
   5–10 cm apart, both lying on a table, away from sunlight and fluorescent lamps.
4. **Wait** for "*N* new photo(s)". Tap the screen or press any Palm button to cancel.
5. **HotSync.** `WQVPalm Photos.PDB` lands in the `Backup` folder of your HotSync user:
   * Windows: `Documents\Palm OS Desktop\<user>\Backup\` or `C:\Program Files (x86)\Palm\<user>\Backup\`
   * macOS: `~/Documents/Palm/Users/<user>/Backup/`
6. **Get the photos** with one of the two options below.

## Getting the photos out: two options

Both read `WQVPalm Photos.PDB`, and also the databases of Casio's old Palm apps: **WQV Link**
(`WQVLinkDB.PDB`, WQV-1/2) and **WQV Color Link** (one PDB per photo, WQV-3/10). So you can also
recover photos you transferred years ago. Identical photos are kept only once.

### Option 1: the website (nothing to install)

Open **<https://nptzed.github.io/wqv-palm/>** and drop your PDB files on the watch.

* Photos are sorted by watch and by date. Click one to see it full screen.
* Save photos one by one, or tick the ones you want and download them in a ZIP file.
* Choose the size of the saved files: original, or ×2, ×4, ×10 the number of pixels. Each pixel is
  simply repeated, with no smoothing and no invented detail.
* English and French. Nothing is uploaded: your browser reads the files on your computer.
* Drag the 3D WQV-1 to spin it. Its buttons work: FORWARD and REVERSE browse your photos on its
  screen, ADJUST lights it up.

### Option 2: the Python script

For people comfortable with a command line, or to process many files at once. Download
[`wqv_extract.py`](wqv_extract.py), then:

```
python wqv_extract.py "WQVPalm Photos.PDB" WQVLinkDB.PDB -o photos
```

It writes PNG files for the WQV-1/2 and JPEG files for the WQV-3/10 into the `photos` folder.
The watch's title and date are kept in the files. Python 3.8 or later, nothing else to install.

## Good to know

* **Duplicates:** the watch sends all of its photos every time. WQV Palm skips the ones already on
  the Palm, so transferring twice is harmless.
* **Broken link:** if the transfer stops halfway, the app looks for the watch again and starts over
  (twice at most). Photos that already arrived are kept.
* **Memory:** a WQV-1/2 photo takes about 7 KB, a WQV-3/10 photo about 5 KB. A full WQV-1 (100 photos)
  needs around 720 KB free. The free memory is shown at the bottom of the app's screen.
* **Photos dated 1 January 2000:** the date comes from the watch's clock. Photos taken before the
  clock was set get this date.
* **"WQV-3/10 at 115200" box:** tick it only if your WQV-3 or WQV-10 is never found.

## Troubleshooting

| Message | What to do |
| --- | --- |
| Infrared unavailable | Turn off **Beam Receive** in Prefs > General on the Palm, then try again. |
| No watch found | Check the watch is waiting on the PC screen, bring the devices closer, avoid bright light, put fresh batteries in both. |
| Palm memory is full | HotSync, then tap **Erase** in the app, or delete apps you no longer need. |
| Anything else | HotSync and attach `WQVPalm Journal.PDB` (same Backup folder) to a [new issue](../../issues). It records every exchange with the watch. |

## Credits

* **Marcus Gröber** documented the WQV-1 protocol: <https://mgroeber.de/wqvprot.html>
* **Roger Braunstein (partlyhuman)** reverse-engineered the WQV-1/2 and WQV-3/10 protocols on real
  watches in [wqv-blink](https://github.com/partlyhuman/wqv-blink). WQV Palm's infrared code is a port
  of it.
* **cloakedkeys** wrote [wqvpad](https://github.com/cloakedkeys/wqvpad), which served as a reference.
* **NNNN** documented the WQV Link database layout in WQV_PDB_Tools.

## License

MIT, see [LICENSE](LICENSE). Not affiliated with Casio.
