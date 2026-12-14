# ENGR-315-Final-Project: The Effects of COVID-19 on the United States

**Team COVID Catchers**
By Camden Lovings and Connor Gunnell

###  Objective and Motivation:

  COVID-19 had a major effect on the economy of the United States, and the goal of the team was to measure of the effect and recovery of all the states in the aftermath of the COVID-19 Pandemic.
  To this end, data was analyzed regarding population, poverty, and unemployment to find relationships and correlations pertaining to the year 2020. The team utilized County-Level Datasets provided by the Department of Agriculture and the US Census Bureau. This data covers 7 files, which are planned to be combined into a list. This dataset lists data for  poverty, unemployment, median household income, and population over 7 unique CSV files. The primary goal is to try and interpret the data and find potential correlations between the different files. To do this, we are planning to ask these 3 questions:

###  Introduction/Context of project: 

  The team used three datasets.
  | Dataset | Source | Contents
  |---|---|---|
| Unemployment (2000-2023) | USDA ERS County-Level Data Sets (derived from BLS data) | Civilian labor force, employed, unemployed, and unemployment rate for every US locality | 
| Poverty (SAIPE 2018-2023) | U.S. Census Bureau, Small Area Income and Poverty Estimates | Poverty counts and percentages by age group for the US, States, and Counties (+ equivalents like independent Cities, Parishes, and Boroughs) |
| State Boundaries | U.S. Census TIGER/Line | Geometry Used by Geopandas for Heatmaps |

  Within the Department of Agriculture dataset there are four sets of data, and each outlines different subjects: population, education, poverty, and unemployment. Each dataset comes with a note about the data. For example, the poverty data explains the number of people below the poverty line, and how it counts families combined as being in poverty. Within this USDA dataset, we planned originally to examine education data, but found there was inconsistent labeling and no year-by-year data available on education for the years of 2017 - 2023. After this, we pivoted, and found year-by-year unemployment data provided by the US census bureau. This data shows the civilian labor force, employed and employed populations, and the unemployment rate for all localities in the US and Puerto Rico. In both datasets, FIPS code identifies localities, with state-level rows ending in "000", and "00000" is the national data.

  ###  Questions: 

    1. In measuring the effects of COVID-19 on the economy, which is a better indicator: Poverty? Unemployment?
    2. What was the general recovery of the United States from the COVID-19 pandemic? 
    3. What was the overall job loss in the US due to the COVID-19 pandemic?  

  
###  Implementation Details:

  Each Data set were turned into data frames using a panda "pd.read_csv" and stored as employment before being reduced to labor. The Fips code where then increased to five digits using ".astype(str).str.zfill(5)". The geometric data was stored using a geopandas "gpd.read_file". Geopandas was not a library we had installed, so we had to install it using
  > pip install geopandas

  Once the data was collected for poverty and employment the valued was stored for each year, each was then plotted for 2018 to 2023 for task 1. 

  For task 2, a the data frames where filtered to just  2019 and 2022 using ".str.contains" functions. For each unique FIPS code in the data, the percent difference between the 2019 and 2022 civilian labor force values where collected and stored in a list. This list was turned into a dataframe which was merged based on the FIPS codes with the geo data and plotted. Since the geometry data had the Aleutian islands on the right side of the map creating a lot of empty space an ".xlim" was used to restrict the plot to just the United States.

  For task 3 A Linear Regression was used to predict labor numbers had covid not happened based on values from 2000 to 2019. A line graph was made with Virginia first to demonstrate the drop. A graph of predicated and actual values where both plotted with the predicated values being represented with a dashed line and plotted after the first so both could be overlayed with each other. To create the heat map a for loop was utilized to create a list of the difference between the actual 2022 value and the predicted 2022 value. The predication was subtracted from the actual so a job loss would be represented with a negative number. The values where plotted with the geography data.
  
###  Results:

#####  Question one:

  
  ![Figure 1: Graph "Poverty in the United States (2018-2023)"](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Poverty%20in%20The%20United%20States%20(2018-2023).png?raw=true)
#### Figure 1: Graph "Poverty in the United States (2018-2023)"



  ![Figure 2: Graph "Unemployment in the United States (2018-2023)"](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Unemployment%20in%20the%20United%20States%20(2018-2023).png?raw=true)
 #### Figure 2: Graph "Unemployment in the United States (2018-2023)"
  
#####  Question two: 

  ![Figure 3: Heat Map "Percent Difference in Employment by State (2019 vs. 2022)"](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Percent%20Difference%20in%20Employment%20by%20State%20(2019%20vs.%202022).png?raw=true)
 #### Figure 3: Heat Map "Percent Difference in Employment by State (2019 vs. 2022)" 
  
#####  Question three: 

  ![Figure 4: Potential Loss of jobs due to Covid by State by 2021](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Potential%20Job%20Loss%20Due%20to%20Covid%20by%20State%20by%202021.png)
 #### Figure 4: Potential Loss of jobs due to Covid by State by 2021

  ![Figure 5: Potential Loss of jobs due to Covid by State by 2022](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Potential%20Loss%20of%20Jobs%20Due%20to%20Covid%20by%20State%20by%202022.png)
 #### Figure 5: Potential Loss of jobs due to Covid by State by 2022

  ![Figure 6: Potential Loss of jobs due to Covid by State by 2023](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Potential%20Loss%20of%20Jobs%20Due%20to%20Covid%20by%20State%20by%202023.png)
 #### Figure 6: Potential Loss of jobs due to Covid by State by 2023

  ![Figure 7: Prediction vs Actual in the United States](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20the%20United%20States.png)
 #### Figure 7: Prediction vs Actual in the United States

  ![Figure 8: Prediction vs Actual in Virginia](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20Virginia.png)
 #### Figure 8: Prediction vs Actual in Virginia

  ![Figure 9: Prediction vs Actual in Texas](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20Texas.png)
 #### Figure 9: Prediction vs Actual in Texas

  ![Figure 10: Prediction vs Actual in California](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20California.png)
 #### Figure 10: Prediction vs Actual in California

  ![Figure 8: Prediction vs Actual in Florida](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20Florida.png)
 #### Figure 11: Prediction vs Actual in Florida

 ![Figure 12: Prediction vs Actual in New York](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20New%20York.png)
 #### Figure 12: Prediction vs Actual in New York
  
###  Conclusions    

  In "Poverty in the United States (2018-2023)" and "Employment in the United States (2018-2023)" there was a massive spike in unemployment. The unemployment rate increased greatly, from under 4% in 2019 to over 8% in 2020. For poverty rate, the poverty rate decreased in 2020 by nearly 0.5%, before increasing back to pre-COVID numbers. This could be due to stimulus checks and costs of living being lower allowing for some straddling the poverty line to jump above it. 
  In the heat map "Percent Difference in Employment by State (2019 vs. 2022)," the map shows how each state recovered, with states in green seeing growth compared to where they sat pre-pandemic. What can be seen is some states recovered well, with Utah gaining the recovering the most compared to pre-COVID levels, while Maryland fared the worst. 
  For the heat map "Potential Loss of Jobs Due to COVID by State (2020-2022)", it was observed that many states performed similarly to what they were expected to gain by 2022 based off our pre-2020 linear regression model. Many states saw net growth, with Texas, Arizona, Utah, Florida, and Michigan gaining the most. By comparison, the states that fared the worst compared to the pre-COVID trend were California, New York, Maryland, Illinois, and Virginia. California fared so poorly their data threw the scale of the rest of the chart, requiring them to get their own special dark red color as to prevent a skewed scale.
    
###  References/Source files:

    [1] U.S. Department of Agriculture, Economic Research Service. (2025, January 31). County-level data sets. https://www.ers.usda.gov/data-products/county-level-data-sets/documentation, Accessed October 21st, 2026.
    [2] US Census Bureau, “SAIPE Datasets,” Census.gov, Dec. 16, 2024. https://www.census.gov/programs-surveys/saipe/data/datasets.html
    [3] B. Spilsbury, “Making Heat Maps with Literal Maps: How to Use Python to Construct a Chloropleth,” Towards Data Science, Oct. 05, 2020. https://towardsdatascience.com/making-heat-maps-with-literal-maps-how-to-use-python-to-construct-a-chloropleth-6b65e4e33905/
    [4] https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.html
