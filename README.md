# SmartBlur

**Kép- és videóanonimizáló alkalmazás**

A SmartBlur egy Python nyelven fejlesztett képfeldolgozó alkalmazás, amely automatikusan felismeri a képeken és videókon található emberi arcokat és gépjárművek rendszámtábláit, majd Gaussian Blur technikával elhomályosítja azokat.

A projekt célja a személyes adatok védelme és az érzékeny képi információk egyszerű, automatizált anonimizálása.

## A projekt célja és problémaköre

A digitális képek és videók megosztása során gyakran előfordul, hogy személyes vagy érzékeny információk is láthatóvá válnak. Ilyenek például az emberi arcok és a gépjárművek rendszámtáblái.

A SmartBlur ezt a problémát automatizált képfeldolgozással kezeli. A felhasználónak elegendő feltöltenie egy képet vagy videót, a rendszer pedig megkeresi az érzékeny területeket, majd elvégzi azok anonimizálását.

## Főbb funkciók

- Emberi arcok automatikus felismerése.
- Gépjárművek felismerése.
- Rendszámtáblák felismerése.
- Felismert területek automatikus elhomályosítása.
- Képek és videók feldolgozása.
- Eredeti és anonimizált kép összehasonlítása.
- Eredeti és feldolgozott videó előnézete.
- Feldolgozott képek és videók letöltése.
- Arcok és rendszámok anonimizálásának külön be- és kikapcsolása.
- Elmosás erősségének beállítása.
- Rendszámfelismerési küszöbérték módosítása.
- Feldolgozási statisztikák megjelenítése.

## Felhasznált technológiák

| Technológia | Felhasználás |
|---|---|
| Python | Az alkalmazás fejlesztése |
| Streamlit | Felhasználói felület |
| OpenCV | Képfeldolgozás, elmosás és videókezelés |
| Ultralytics YOLO | Személyek, gépjárművek és rendszámok felismerése |
| YuNet | Emberi arcok felismerése |
| ByteTrack | Mozgó objektumok követése videókon |
| NumPy | Képi adatok kezelése |
| Pillow | Képek beolvasása és mentése |
| imageio-ffmpeg | Videókódolás és MP4 kimenet |

## A rendszer működése

### Képek feldolgozása

A képfeldolgozás több egymásra épülő lépésből áll:

1. A felhasználó feltölt egy képet a Streamlit felületen.
2. A YOLO modell felismeri a képen található személyeket és gépjárműveket.
3. A YuNet modell megkeresi az emberi arcokat.
4. A rendszámfelismerő YOLO modell megkeresi a rendszámtáblákat.
5. A rendszer feldolgozza a felismert területeket.
6. Az érzékeny képi területeken Gaussian Blur eljárást alkalmaz.
7. A felhasználó megtekintheti és letöltheti az anonimizált képet.

### Videók feldolgozása

A videófeldolgozás során a program a videót képkockákra bontja, majd azokat egymás után dolgozza fel.

1. A felhasználó feltölt egy videófájlt.
2. A program feldolgozza a videó képkockáit.
3. A rendszer felismeri és követi a személyeket és a gépjárműveket.
4. Megkeresi az arcokat és a rendszámtáblákat.
5. Az érzékeny területeken elmosást alkalmaz.
6. A feldolgozott képkockákból elkészíti az anonimizált videót.
7. A felhasználó megtekintheti és letöltheti az eredményt.

A videó kimenete MP4 formátumú, H.264 kódolással készül. Amennyiben az eredeti videó tartalmaz hangsávot, a program azt is megőrzi.

## Beállítások

Az alkalmazásban a felhasználó saját igényei szerint módosíthatja a feldolgozás paramétereit.

- **Arcok anonimizálása:** az arcok felismerése és elmosása be- vagy kikapcsolható.
- **Rendszámok anonimizálása:** a rendszámok felismerése és elmosása be- vagy kikapcsolható.
- **Elmosás erőssége:** a Gaussian Blur erőssége állítható.
- **Rendszámfelismerés érzékenysége:** 0,10 és 0,80 között állítható. Alacsonyabb értéknél több bizonytalan felismerés is elfogadható, magasabb értéknél szigorúbb a felismerés.

A beállítások a kép- és videófeldolgozásra egyaránt érvényesek.

## Feldolgozási statisztikák

A program a feldolgozás befejezése után statisztikákat jelenít meg.

**Képfeldolgozás esetén:**
- Felismert arcok száma.
- Felismert rendszámok száma.
- Feldolgozási idő.

**Videófeldolgozás esetén:**
- Feldolgozott képkockák száma.
- Arcészlelések száma.
- Rendszámészlelések száma.
- Feldolgozási idő.
- Átlagos feldolgozási sebesség (FPS).
- Eredeti videó FPS-értéke.
- Videó felbontása.

Az FPS (Frames Per Second) azt mutatja meg, hogy a program másodpercenként átlagosan hány képkockát képes feldolgozni.

## Projektstruktúra

```text
SmartBlur/
│
├── images/
│
├── models/
│   ├── license_plate.pt
│   └── face_detection_yunet_2023mar.onnx
│
├── src/
│   ├── app.py
│   ├── pipeline.py
│   ├── video_pipeline.py
│   ├── detect_objects.py
│   ├── detect_plates.py
│   └── detect_faces.py
│
├── output/
│
├── yolo26n.pt
├── requirements.txt
├── .gitignore
└── README.md
```

### Fontosabb fájlok

- `app.py` – A Streamlit felhasználói felület.
- `pipeline.py` – A képek feldolgozásáért felelős programrész.
- `video_pipeline.py` – A videók feldolgozását végző programrész.
- `detect_objects.py` – Személyek és gépjárművek felismerése.
- `detect_plates.py` – Rendszámtáblák felismerése.
- `detect_faces.py` – Arcfelismerés.
- `models/` – Az arcfelismeréshez és rendszámfelismeréshez használt modellfájlok.
- `requirements.txt` – A futtatáshoz szükséges Python-csomagok listája.

## Modellek és adatforrások

A projekt előre betanított modelleket használ:

- **YOLO26n:** általános objektumfelismerés, személyek és gépjárművek azonosítása.
  - https://docs.ultralytics.com/models/yolo26/
- **YuNet:** emberi arcok felismerése.
  - https://github.com/opencv/opencv_zoo
- **YOLO rendszámfelismerő modell:** gépjárművek rendszámtábláinak felismerése.
  - https://huggingface.co/joker5914/yolov8n-license-plate

A program előre elkészített modellfájlokat használ, saját modellbetanítás nem történik.

## Tesztelés

A program tesztelése képekkel és videókkal is megtörtént.

A tesztelés során az alábbi eredmények születtek:

| Tesztelési szempont | Eredmény |
|---|---:|
| Tesztelt képek száma | 10 |
| Sikeresen feldolgozott képek | 10/10 |
| Jól látható arcok és rendszámok felismerése képeken | 10/10 |
| Tesztelt videók száma | 10 |
| Sikeresen feldolgozott videók | 10/10 |

A jól látható érzékeny területek felismerése a tesztképeken megfelelően működött. A videók feldolgozása szintén sikeres volt.

A videók esetében előfordulhatott, hogy egy-egy rendszám rövid időre látható maradt. Ennek oka lehet a jármű gyors mozgása, a rendszám elmosódottsága, a kedvezőtlen kameraállás vagy az adott képkocka minősége. Mivel a felismerés képkockánként történik, egy-egy sikertelen felismerés esetén az adott képkockán az elmosás is elmaradhat.

## A projekt korlátai

- A felismerés pontossága függ a kép vagy videó minőségétől, felbontásától és a tárgyak láthatóságától.
- A rendszámfelismerés a gépjárművek területén belül történik.
- A rendszer nem garantálja minden érzékeny képi információ felismerését.
- A rendszámfelismerés a rendszámtábla helyét határozza meg, nem a rajta szereplő karaktereket olvassa ki.
- Gyors mozgás vagy rossz fényviszonyok esetén előfordulhat, hogy egy-egy rendszám nem kerül felismerésre.

A feldolgozott képeket és videókat megosztás előtt érdemes ellenőrizni.

## Fejlesztési információk

A SmartBlur egyéni projektként készült Python és képfeldolgozás témakörben.

A fejlesztés során a felismerőmodellek külön tesztelése, majd egy közös képfeldolgozó rendszerbe történő integrálása valósult meg. A program képfeldolgozási és videófeldolgozási funkciókkal, beállítási lehetőségekkel és statisztikai összesítésekkel rendelkezik.
