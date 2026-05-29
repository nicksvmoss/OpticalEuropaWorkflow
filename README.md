# OpticalEuropaWorkflow

## Outline
1) Get Ephemerides Information
2) Europa Trek Screenshot
3) Alignment in Python

---
## Ephemerides
First, find the exact time the image(s) was taken. This can be done through the .fits header or an observation log. Also, record the observation location, the name of the telescope should be enough but latitude and longitude may be necessary if the telescope is not in the JPL Horizons catalogue. 
Now, navigate to NASA's [JPL Horizons System](https://ssd.jpl.nasa.gov/horizons/app.html#/). 

1. Ephemeris Type: Observation Table
2. Target Body: Europa (JII) 
3. Observer Location: _The location of your telescope_
4. Time Specification: CAL (Calendar day/time) and UTC, _then input the time you found_
5. Table Settings: Select at least the following settings
<img width="1394" height="523" alt="image" src="https://github.com/user-attachments/assets/08612540-621e-4fb6-af3e-8bdb9a37e445" />

