# Benchmark questions

These are the ten questions and the bonus question of the Delta Modeling User Group (DMUG) 20th Anniversary Delta Trivia contest (2024), in the original contest wording. The correct answer is in **bold**. The same key is in `answer_key.csv`.

**Q1.** The Delta King, a 285-foot-long sternwheel steamboat, began service between Sacramento and San Francisco in 1927. How long did it take to travel between the two locations?

- a) 4 hours
- **b) 10 hours**
- c) 16 hours
- d) 24 hours

**Q2.** Roughly how many channels are included in the standard DSM2 Grid?

- a) 400
- **b) 500**
- c) 600
- d) 700

**Q3.** We compare model output to observations at station RSAC101. Where is RSAC101?

- a) Sacramento River near Georgiana Slough
- b) Sacramento River above the Delta Cross Channel
- **c) Sacramento River at Rio Vista**
- d) Sacramento River at Collinsville

**Bonus (attached to Q3, free response).** What does 101 refer to in RSAC101?

- **Answer: 101 km from the Golden Gate**

**Q4.** Which of the changes shown below has the largest influence on OMR (Old and Middle River) flows?

- a) Sacramento River flow (1000 cfs increase)
- **b) San Joaquin River Flow (1000 cfs increase)**
- c) Yolo Bypass Flow (1000 cfs increase)
- d) Delta Cross Channel Gate (Going from closed to open)

**Q5.** On what river in the Delta was the Emergency Drought Salinity Barrier installed in 2021-22?

- a) Old River
- b) Middle River
- **c) False River**
- d) Georgiana Slough

**Q6.** What is the effect of operating Montezuma Slough Salinity Control Gate on the tidally average flow on Sacramento River in between Collinsville and Port Chicago?

- a) No effect
- b) Random effect
- c) Increases the tidally average flow
- **d) Reduces the tidally average flow**

**Q7.** Match these 3-D Delta models with their solution method.

| Models | Methods |
|---|---|
| 1) Delft-3D | a) finite difference |
| 2) SCHISM | b) semi-implicit finite difference |
| 3) UNTRIM | c) semi-implicit Eulerian Lagrangian finite-element |

- **Answer: 1-a; 2-c; 3-b**

**Q8.** 15-min observed stage data for calendar year 2021 is shown below. Which station do you think this data corresponds to?

![Stage plot for Q8, as shown to the models](q8_stage_plot_original.png)

- a) Sacramento River at Emmaton
- b) San Joaquin River at Rough and Ready Island
- c) Old River at Highway 4
- **d) Doughty Cut above Grant Line Canal**

**Q9.** How big is the US Army Corp of Engineers' physical model of the Delta? Visit it in Sausalito!

- a) 87 ft²
- b) 870 ft²
- c) 8,700 ft²
- **d) 87,000 ft²**

**Q10 (tie breaker).** Which Paul Newman movie was partly filmed in the Delta?

- a) The Sting
- b) Butch Cassidy and the Sundance Kid
- **c) Cool Hand Luke**
- d) Cat on a Hot Tin Roof

## Notes on three questions

- **Q2** depends on the grid version. The standard DSM2 version 8.2 grid has 525 channels.
- **Q4** assumes that south Delta exports and all other operations stay the same. The question does not say this, so the models were not told.
- **Q8** uses the original contest image, `q8_stage_plot_original.png`. Its lower overlay label reads "4.25ft" but should read "1.25ft"; the models saw the image with this error. `q8_stage_plot_clean.png` is a redrawn plot without the labels. It was made for the paper and was not shown to any model.

## Wording in Round 2

Round 2 used the same questions with small editorial changes and two clarifications (Q7: each letter is used exactly once; Q8: the units and time span of the axes). The exact Round 2 wording is in `../prompts/round2_prompt.pdf`.
