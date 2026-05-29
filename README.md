
## Outline
1) Get Ephemerides Information
2) Europa Trek Screenshot
3) Alignment in Python

---
## Ephemerides
First, find the exact time the image(s) was taken. This can be done through the .fits header or an observation log. Also, record the observation location, the name of the telescope should be enough but latitude and longitude may be necessary if the telescope is not in the JPL Horizons catalogue. 

Now, navigate to NASA's [JPL Horizons System](https://ssd.jpl.nasa.gov/horizons/app.html#/) and apply the following settings:  

1. Ephemeris Type: Observation Table
2. Target Body: Europa (JII) 
3. Observer Location: _The location of your telescope_
4. Time Specification: CAL (Calendar day/time) and UTC, _then input the time you found_
       Use the following format: 2026-01-03 09:05
6. Table Settings: Select at least the following settings
<img width="75%" alt="image" src="https://github.com/user-attachments/assets/08612540-621e-4fb6-af3e-8bdb9a37e445" />


Generate the ephemeris.

From the .txt file produced, navigate to where it says ObsSub-LON and ObsSub-Lat and record those two numbers. This is the latitude and longitude of the central point on the objects disk.

<img width="60%" alt="Screenshot 2026-05-28 214708" src="https://github.com/user-attachments/assets/fd73b5cf-05ef-4fc0-9f5f-243e42b242a7" />

---
## Europa Trek
Navigate to NASA's [Europa Trek](https://trek.nasa.gov/europa/#).

Click the globe icon in the bottom left and then select 3D Globe. Then select the airplane icon in the bottom right of the main screen. Input the latitude and longitude. If the longitude is greater than 180 simply subtract 360 from the number and input that.   


<img width="25%" alt="image" src="https://github.com/user-attachments/assets/c9a793d4-390d-4e40-be9f-10f5879b1894" />  

*Screenshot illustrating the correct formating for inputing latitude and longitude*




Next, take a screenshot of the rotated moon. Make sure to include enough background sky around the disk. Save this image to a convenient location.  

<img width="50%" alt="image" src="https://github.com/user-attachments/assets/07dbe452-4944-4334-adeb-a0897144f57b" />  

*Screenshot of Europa Trek depicting an appropriate amount of background sky*  

---
## Alignment
Download the *diameter_calculator.py* file. Replace the *file_path* to where your Europa Trek screenshot is. Run the program.

<img width="50%" alt="Europa Detection - Press any key to close" src="https://github.com/user-attachments/assets/fbe4dbc7-965f-458e-9d35-6837b8f77072" />  

*Screenshot showing the green circle around the disk that will later be the resized region*


If the circle seems appropriate, record the diameter and center (x,y). If the circle is inacurrate, adjust the threshold on line 11 (currently set to 50). 



Download the *resize.py* file. Replace the *europa_diameter_px, europa_center_x,* and *europa_center_y* with the information you found in *diameter_calculator.py*. Also, change the total number of pixels you would like Europa's diameter to be and then run the program.

<img width="40%" alt="image" src="https://github.com/user-attachments/assets/78dcbcdc-9877-47de-913a-db742031aeda" />  

*Sample output of resize.py*











