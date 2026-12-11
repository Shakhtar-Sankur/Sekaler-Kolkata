# Sekaler Kolkata · সেকালের কলকাতা

> সেকালের কলকাতা: ১৭৫৬ থেকে ১৯১২ পর্যন্ত কলকাতার পুরনো মানচিত্র আজকের শহরের ওপর বসানো। স্লাইডার সরিয়ে দেখুন শহর কীভাবে বেড়ে উঠেছে। পাতাটি বাংলা ও ইংরেজি দুই ভাষাতেই দেখা যায়। কলকাতা, পশ্চিমবঙ্গে তৈরি।

**Live site:** https://shakhtar-sankur.github.io/Sekaler-Kolkata/

**Kolkata Time Machine.** Watch Kolkata grow from 1756 to 1912. Old maps of Calcutta are laid over today's city, and a slider moves you through the years.

Surveyors drew Kolkata again and again as it grew from three riverside villages (Sutanuti, Gobindapur and Kalikata) into a great city. These maps sit in archives as flat pictures. This project lines each one up with today's streets, so you can stand on any corner of Kolkata and see what was there before.

Built in Kolkata, Paschimbanga.

## What you can do

- Slide from 1756 to today and watch the city fill in around Lal Dighi, the Maidan and the river.
- Fade the old map in and out to compare it with today's streets.
- Tap a landmark to read when it was built. Landmarks appear only from the year they were built.
- Switch the whole page between **বাংলা** and **English**. In Bengali, the landmark names, notes, years and map credits all appear in Bengali. The page remembers your choice, and opens in Bengali if your browser's language is Bengali.

## The maps

Each map was lined up using landmarks that appear on both the old map and today's city, such as Lal Dighi, St John's Church, the Town Hall and Fort William. "Typical error" is how far, on average, those landmarks sit from where the fitted map puts them. "Leave-one-out" checks the fit honestly: each landmark is removed in turn, and we measure how far the other landmarks place it.

| Year | Map | Landmarks used | Typical error | Leave-one-out |
|---|---|---|---|---|
| 1756 | *Plan for the Intelligence of the Military Operations at Calcutta, when attacked and taken by Seerajah Dowlet* (John Call and J. Cheevers) | 1 (Lal Dighi) | cannot be measured | — |
| 1832 | *Map of the City and Environs of Calcutta*, J. B. Tassin, from Major Schalch's map and Captain Prinsep's surveys | 7 | 11 m | 14 m |
| 1842 | *Calcutta*, Society for the Diffusion of Useful Knowledge (Chapman & Hall, London) | 8 | 26 m | 35 m |
| 1858 | *Plan of Calcutta from Actual Survey in the Years 1847–1849*, Frederick Walter Simms, revised to 1857 | 7 | 6 m | 7 m |
| 1912 | *City of Calcutta*, Survey of India | 8 | 16 m | 17 m |

Notes on accuracy:

- **1858** is a real ground survey, and it fits today's city to within a few metres. It was also used to find the centre of Fort William for the other maps.
- **1912** confirms that: with the fort left out of the fit, the 1912 map puts the fort within 13 m of the 1858 position.
- **1842** is a compiled map rather than a fresh survey. It is stretched near the fort, which is why its error is larger.
- **1756** shows the old town before the new Fort William existed, so few of its buildings survive to line it up with. It is placed from the centre and size of Lal Dighi, with the orientation taken from the 1832 survey. Treat it as approximate. Its old fort lands about 180 m from today's General Post Office, which stands on part of the old fort's site.

All five maps are public domain and were taken from Wikimedia Commons as 1920-pixel copies:

- 1756: [Calcutta, 1756.png](https://commons.wikimedia.org/wiki/File:Calcutta,_1756.png)
- 1832: [Map of the City and Environs of Calcutta… by J.B. Tassin](https://commons.wikimedia.org/wiki/File:Map_of_the_City_and_Environs_of_Calcutta_Constructed_chiefly_-_from_Major_Schalch%27s_Map_and_from_Captain_Prinsep%27s_Surveys_of_the_Suburbs_with_the_latest_improvements_and_topographical_detaila_by_J.B._Tassin_-_btv1b530996458.jpg) (Bibliothèque nationale de France)
- 1842: [1842 S.D.U.K. Map of the City of Calcutta](https://commons.wikimedia.org/wiki/File:1842_S.D.U.K._Map_of_the_City_of_Calcutta,_India_-_Geographicus_-_Calcutta-sduk-1842.jpg)
- 1858: [Plan of Calcutta from actual survey](https://commons.wikimedia.org/wiki/File:Plan_of_Calcutta_from_actual_survey.jpg)
- 1912: [City of Calcutta by Survey of India 1912](https://commons.wikimedia.org/wiki/File:City_of_Calcutta_by_Survey_of_India_1912.png)

## Today's map and landmarks

- The base map is from [OpenFreeMap](https://openfreemap.org/), using data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
- Landmark positions come from OpenStreetMap (ODbL). The one exception is Fort William, whose centre comes from the 1858 survey.
- Landmarks run from the old centre around Lal Dighi up through North Kolkata: Jorasanko Thakurbari, Kumartuli, Swami Vivekananda's house, College Street and Dakshineswar.
- Three markers, for Sutanuti, Kalikata and Gobindapur (the villages the city grew from), show only the general area, not an exact site.
- The landmark dates, notes and Bengali names in `data/landmarks.geojson` were put together for this project. Corrections are welcome.
- Landmark labels are drawn as ordinary web text rather than by the map's own label engine, which cannot join Bengali letters correctly.

## Run it yourself

The site is plain HTML with no build step. Serve the folder and open it:

```
python3 -m http.server 8000
# then open http://localhost:8000
```

## Line up a map yourself

The landmark points for each map are in `tools/gcps/<year>.json`. Each point gives a pixel position on the old map and a latitude and longitude today. To refit one map and rebuild the list:

```
pip install numpy pillow
python3 tools/georef.py tools/gcps/1858.json   # prints the error for each landmark, writes 1858.fit.json
python3 tools/build_maps.py                    # collects the fits into data/maps.json
```

`georef.py` fits an affine transform from pixels to metres by least squares, then writes the four corners of the image for the viewer. To add a new map, put the image in `maps/`, write a `tools/gcps/<year>.json` with at least four landmarks, and run the two commands above.

## Licence

- The code is under the MIT licence (see `LICENSE`).
- The historical maps are public domain.
- Map data is © OpenStreetMap contributors, under the ODbL.
