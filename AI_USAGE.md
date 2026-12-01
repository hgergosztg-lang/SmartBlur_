# SmartBlur – Mesterséges intelligencia használatának dokumentációja

## 1. Felhasznált AI-eszköz

A SmartBlur fejlesztése során az OpenAI által készített ChatGPT mesterségesintelligencia-alapú eszközt használtam fejlesztési segítségként.

Az eszköz elsősorban programozási feladatok megvalósításában, a felhasznált modellek működésének megértésében és a fejlesztés során felmerülő hibák keresésében nyújtott segítséget.

## 2. Programozási segítség

A projekt forráskódjának elkészítése során a feladatok egy részét önállóan valósítottam meg, míg bizonyos programozási megoldások kidolgozásában ChatGPT segítségét vettem igénybe.

A segítség elsősorban az alábbi területekre terjedt ki:

- Python-függvények megvalósítása.
- YuNet arcfelismerés használata OpenCV segítségével.
- Koordinátakezelési megoldások kialakítása.
- IoU-alapú duplikációszűrés megvalósítása.
- Gaussian Blur képfeldolgozás alkalmazása.
- Videók képkockánkénti feldolgozásának kialakítása.
- A videóban mozgó személyek és gépjárművek követésének megvalósítása.
- A kép- és videófeldolgozáshoz közös beállítások kialakítása.
- Feldolgozási statisztikák megjelenítése.

A kapott kódrészleteket a projekt meglévő felépítéséhez igazítottam, majd a helyi fejlesztőkörnyezetben ellenőriztem.

## 3. Modellek megértése és technikai segítség

A ChatGPT segítséget nyújtott a projektben alkalmazott technológiák és algoritmusok működésének megértésében.

Különösen az alábbi témákban:

- YOLO objektumfelismerő modellek működése.
- YuNet arcfelismerő modell használata.
- Rendszámtáblák felismerésének folyamata.
- OpenCV képfeldolgozási lehetőségei.
- IoU-alapú duplikációszűrés működése.
- Gaussian Blur algoritmus működése és alkalmazása.
- A különböző AI-modellek összekapcsolása egy közös képfeldolgozó folyamatban.
- Videóképkockák feldolgozása és objektumkövetés.
- A feldolgozási FPS és a videó eredeti képkockasebességének jelentése.

## 4. Hibakeresés

A fejlesztés során a ChatGPT segítséget nyújtott a felmerülő programozási hibák elemzésében és a lehetséges javítási megoldások megtalálásában.

A hibakeresés többek között az alábbi területeket érintette:

- Modellek betöltésével kapcsolatos problémák.
- Fájlútvonalak és modellútvonalak kezelése.
- OpenCV és YuNet integrációs problémák.
- Python-függvények működésével kapcsolatos hibák.
- Streamlit felhasználói felület működése.
- A képfeldolgozó és videófeldolgozó folyamat egyes lépéseinek ellenőrzése.
- Videókódolással és a lejátszható MP4-kimenet előállításával kapcsolatos problémák.
- A videó előnézetének és a feldolgozási statisztikáknak a megjelenítése.

A javasolt módosításokat a helyi fejlesztőkörnyezetben ellenőriztem.

## 5. Konkrét fejlesztési példák

### 5.1. YOLO modell integrálása

**Feladat:** Objektumfelismerés megvalósítása Pythonban.

**Felhasznált eszköz:** ChatGPT.

**Prompt:** Hogyan lehet YOLO segítségével személyeket és gépjárműveket felismerni egy képen?

**Kapott eredmény:** Segítséget kaptam a YOLO modell betöltéséhez, a képfeldolgozás elindításához és a felismerési eredmények feldolgozásához.

**Ellenőrzés:** A megoldást tesztképeken ellenőriztem, és a projekt felépítéséhez igazítottam.

### 5.2. Arcfelismerés megvalósítása

**Feladat:** YuNet modell használata OpenCV segítségével.

**Prompt:** Hogyan lehet OpenCV FaceDetectorYN segítségével arcokat felismerni egy képen?

**Kapott eredmény:** Segítséget kaptam az ONNX modell betöltéséhez, a felismerés elindításához és az arcterületek koordinátáinak kezeléséhez.

**Ellenőrzés:** A felismerést helyi tesztképeken ellenőriztem.

### 5.3. Videófeldolgozás és objektumkövetés

**Feladat:** Videók képkockánkénti feldolgozása, a mozgó objektumok követése és az érzékeny területek elmosása.

**Prompt:** Hogyan lehet egy feltöltött videót képkockákra bontani, a személyeket és gépjárműveket követni, majd az anonimizált képkockákból új videót készíteni?

**Kapott eredmény:** Segítséget kaptam a videófeldolgozási folyamat felépítéséhez, a ByteTrack követési módszer használatához és a feldolgozott videó mentéséhez.

**Ellenőrzés:** A videófeldolgozást helyi videófájlokkal ellenőriztem, az eredeti és a feldolgozott videót összehasonlítottam.

### 5.4. Beállítások és statisztikák kialakítása

**Feladat:** A kép- és videófeldolgozás közös beállításainak, valamint a feldolgozás utáni statisztikáknak a megvalósítása.

**Prompt:** Hogyan lehet Streamlitben olyan beállításokat létrehozni, amelyekkel külön kapcsolható az arcok és rendszámok anonimizálása, állítható az elmosás erőssége és a rendszámfelismerés küszöbértéke?

**Kapott eredmény:** Segítséget kaptam a beállítások felhasználói felületen történő megjelenítéséhez és a paraméterek továbbadásához a képfeldolgozó és videófeldolgozó folyamatoknak. A statisztikák között megjelenik többek között a felismert arcok és rendszámok száma, a feldolgozási idő és videóknál az átlagos feldolgozási FPS.

**Ellenőrzés:** A beállításokat képekkel és videókkal is ellenőriztem, és megvizsgáltam, hogy a kiválasztott értékek hatással vannak-e a feldolgozásra.

### 5.5. Hibakeresés

**Feladat:** A képfeldolgozó és videófeldolgozó rendszer működése során felmerülő hibák javítása.

**Prompt:** Segíts a Python képfeldolgozó kódban jelentkező hiba elemzésében és javításában.

**Kapott eredmény:** Hibakeresési javaslatokat és lehetséges megoldásokat kaptam.

**Ellenőrzés:** A módosításokat a helyi fejlesztőkörnyezetben ellenőriztem.

*Megjegyzés: A fenti promptok a felhasznált utasítások tartalmát összefoglaló példák.*

## 6. Ellenőrzés és tesztelés

A fejlesztés során a kapott kódokat és javaslatokat nem tekintettem automatikusan hibátlannak.

A megoldásokat a helyi Python-környezetben ellenőriztem, és a működést tesztképekkel, valamint videófájlokkal vizsgáltam.

A tesztelés során ellenőriztem:

- Az objektumfelismerés működését.
- Az arcfelismerést.
- A rendszámtá
