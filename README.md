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
<img width="75%" alt="image" src="https://github.com/user-attachments/assets/bee14715-1c34-4169-acb5-0c9f48d9a988" />


Generate the ephemeris. From the .txt file produced, find the columns labeled `ObsSub-LON` and `ObsSub-LAT` and record those two numbers. This is the latitude and longitude of the central point on the object's disk.

<img width="60%" alt="Screenshot 2026-05-28 214708" src="https://github.com/user-attachments/assets/fd73b5cf-05ef-4fc0-9f5f-243e42b242a7" />

---

## Europa Trek
Navigate to NASA's [Europa Trek](https://trek.nasa.gov/europa/#). Click the globe icon in the bottom left and select 3D Globe. Then click the airplane icon in the bottom right and input the latitude and longitude you recorded. If the longitude is greater than 180, subtract 360 from it before entering.

<img width="25%" alt="image" src="https://github.com/user-attachments/assets/c9a793d4-390d-4e40-be9f-10f5879b1894" />

*Screenshot illustrating the correct formatting for inputting latitude and longitude*

Next, take a screenshot of the rotated globe. Make sure to include enough background sky around the disk. Save this image somewhere convenient.

<img width="50%" alt="image" src="https://github.com/user-attachments/assets/07dbe452-4944-4334-adeb-a0897144f57b" />

*Screenshot of Europa Trek depicting an appropriate amount of background sky*

---

## Alignment and Resizing
Download `resize.py`. Within the main function decide whether you would like to use `do_scale` to just scale the optical image or `do_scale_and_compare` to scale an optical image and compare it to a reduced fits cube. 

For either, replace `src_file` with the path to your Europa Trek screenshot and the `output_file` with the location of the final png. Set `output_name` to the name you would like the output file to be. If using `do_scale_and_compare`, set `cube_file` to a reduced *(..._xyln_derot.fits)* file path. 

Set `do_draw_grid` to `1` if you would like to draw the pixel grids or `0` if not. Shown below are examples with and without the grid. Run the program.


The source image will display with a green circle around it after you run the program. If the circle looks very close to the edge of the optical image, press the number `1` on the keyboard. If inaccurate, press any other key. To adjust the circle, change the`threshold` variable in the `get_europa_geometry` function (currently set to 50).

<img width="40%" alt="Europa Detection - Press any key to close" src="https://github.com/user-attachments/assets/fbe4dbc7-965f-458e-9d35-6837b8f77072" />

*The green circle marks the disk region that will be used for resizing*

The output will then be in the `output_file` location as a *.png*.

## Example Outputs


<img width="35%" alt="Europa_1_nodraw_HighDef_Crop" src="https://github.com/user-attachments/assets/9f388dd7-f2d2-4cb6-bcd2-a25d0ebc2cd9" />

<img width="35%" alt="Europa_1_HighDef_Crop" src="https://github.com/user-attachments/assets/6021c2af-def0-4067-a7b6-e5a25628cda3" />


*Sample output of resize.py. do_scale, left with do_grid=0 and right with do_grid=1*





<img width="70%" alt="Europa_1_comparison" src="https://github.com/user-attachments/assets/8aad9207-4bd2-413b-a28e-8761911b53f8" />


*Sample output of resize.py. do_scale_and_comparison with do_grid set to 1.*



<img width="70%" alt="Europa_1_comparison" src="https://github.com/user-attachments/assets/1fbc4af6-07ae-4b81-95b0-4961d66ff9e8" />

*Sample output of resize.py. do_scale_and_comparison with do_grid set to 0.*



## NOTES
The program automatically uses a final png dimension of 992 x 992 and assumes the cube being compared is 62 x 62 pixels. 

To calculate the appropriate pixel diamter, use the size of the disk in arcseconds found under `Ang-Diam` from the Ephemerides. Divide this by the mas/spaxel resolution of the telescope to find the expected diameter in pixels. If necessary, change the `europa_diam_ratio` to your appropriate pixel diameter divided by the width of the comparison image.
