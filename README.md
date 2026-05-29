## Outline
1) Get Ephemerides Information
2) Europa Trek Screenshot
3) Alignment in Python

---

## Ephemerides
First, find the exact time the image was taken, in UTC. This can be done through the .fits header or an observation log. Also record the observation location -- the name of the telescope is usually enough, but latitude and longitude may be necessary if the telescope is not in the JPL Horizons catalogue.

Now navigate to NASA's [JPL Horizons System](https://ssd.jpl.nasa.gov/horizons/app.html#/) and apply the following settings:
1. Ephemeris Type: Observer Table
2. Target Body: Europa (JII)
3. Observer Location: *The location of your telescope*
4. Time Specification: CAL (Calendar day/time) and UTC, then input the time you found
   Use the following format: `2026-01-03 09:05`
5. Table Settings: Select at least the following settings

<img width="75%" alt="image" src="https://github.com/user-attachments/assets/08612540-621e-4fb6-af3e-8bdb9a37e445" />

Generate the ephemeris. From the .txt file produced, find the columns labeled `ObsSub-LON` and `ObsSub-LAT` and record those two numbers. This is the latitude and longitude of the central point on the object's disk.

<img width="60%" alt="Screenshot 2026-05-28 214708" src="https://github.com/user-attachments/assets/fd73b5cf-05ef-4fc0-9f5f-243e42b242a7" />

---

## Europa Trek
Navigate to NASA's [Europa Trek](https://trek.nasa.gov/europa/#). Click the globe icon in the bottom left and select 3D Globe. Then click the airplane icon in the bottom right and input the latitude and longitude you recorded. If the longitude is greater than 180, subtract 360 from it before entering.

<img width="17%" alt="image" src="https://github.com/user-attachments/assets/c9a793d4-390d-4e40-be9f-10f5879b1894" />

*Screenshot illustrating the correct formatting for inputting latitude and longitude*

Next, take a screenshot of the rotated globe. Make sure to include enough background sky around the disk. Save this image somewhere convenient.

<img width="50%" alt="image" src="https://github.com/user-attachments/assets/07dbe452-4944-4334-adeb-a0897144f57b" />

*Screenshot of Europa Trek depicting an appropriate amount of background sky*

---

## Alignment
Download `resize.py` and replace `file_path` with the path to your Europa Trek screenshot. Set `TARGET_W` and `TARGET_H` to the width and height of the final image. Set the total pixel diameter you want for Europa's disk. To calculate the appropriate pixel diamter, use the size of the disk in arcseconds found under `Ang-Diam` from the Ephemerides. Divide this by the mas/spaxel resolution of the telescope to find the expected diameter in pixels. Run the program.

<img width="50%" alt="Europa Detection - Press any key to close" src="https://github.com/user-attachments/assets/fbe4dbc7-965f-458e-9d35-6837b8f77072" />

*The green circle marks the disk region that will be used for resizing*

If the circle looks right, press the number `1` on the keyboard. If inaccurate, press any other key. To adjust the circle, change the`threshold` variable near the top of the file (currently set to 50).



<img width="40%" alt="image" src="https://github.com/user-attachments/assets/78dcbcdc-9877-47de-913a-db742031aeda" />

*Sample output of resize.py*
