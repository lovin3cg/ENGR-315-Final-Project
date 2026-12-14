# ENGR-315-Final-Project: The Effects of COVID-19 on the United States

### Team COVID Catchers
##### By Camden Lovings and Connor Gunnell

##  Objective and Motivation:

  COVID-19 had a major effect on the economy of the United States, and the goal of the team was to measure the effect and recovery of all the states in the aftermath of the COVID-19 Pandemic.
  To this end, data was analyzed regarding population, poverty, and unemployment to find relationships and correlations pertaining to the year 2020. The team utilized County-Level Datasets provided by the Department of Agriculture and the US Census Bureau. This data covers seven files, which are planned to be combined into a list. This dataset lists data for poverty, unemployment, median household income, and population over seven unique CSV files. The primary goal is to try and interpret the data and find potential correlations between the different files.

##  Introduction/Context of project: 

  The team used three datasets.
  | Dataset | Source | Contents
  |---|---|---|
| Unemployment (2000-2023) | USDA ERS County-Level Data Sets (derived from BLS data) | Civilian labor force, employed, unemployed, and unemployment rate for every US locality | 
| Poverty (SAIPE 2018-2023) | U.S. Census Bureau, Small Area Income and Poverty Estimates | Poverty counts and percentages by age group for the US, States, and Counties (+ equivalents like independent Cities, Parishes, and Boroughs) |
| State Boundaries | U.S. Census TIGER/Line | Geometry Used by Geopandas for Heatmaps |

  Within the Department of Agriculture dataset, there are four sets of data, and each outlines different subjects: population, education, poverty, and unemployment. Each dataset comes with a note about the data. For example, the poverty data explains the number of people below the poverty line, and how it counts families as combined units. Within this USDA dataset, we planned originally to examine education data, but found there was inconsistent labeling and no year-by-year data available on education for the years of 2017 - 2023. After this, we pivoted, and found year-by-year unemployment data provided by the USDA and US Census Bureau. This data shows the civilian labor force, employed and employed populations, and the unemployment rate for all localities in the US and Puerto Rico. In both datasets, the FIPS code identifies localities, with state-level rows ending in "000", and "00000" is the national data.

  ##  Questions: 

  ### 1. In measuring the effects of COVID-19 on the economy, which is a better indicator: Poverty? Unemployment?
  ### 2. What was the general recovery of the United States from the COVID-19 pandemic? 
  ### 3. What was the overall job loss in the US due to the COVID-19 pandemic?  

  
##  Implementation Details:

  Each Data set was turned into data frames using a panda "pd.read_csv" and stored as employment before being reduced to labor. The FIPS code were then increased to five digits using ".astype(str).str.zfill(5)". The geometric data was stored using a GeoPandas "gpd.read_file". GeoPandas was not a library we had installed, so we had to install it using
  > pip install geopandas

  Once the data was collected for poverty and employment the values were stored for each year, each was then plotted from 2018 to 2023 for task 1. 

  For task 2, the data frames where filtered to each year between 2021 and 2022 using ".str.contains" functions. For each unique FIPS code in the data, the percent difference between the 2019 and 2022 employed population values where collected and stored in a list. This list was turned into a dataframe which was merged based on the FIPS codes with the geo data and plotted. Since the geometry data had the Aleutian Islands on the right side of the map creating a lot of empty space an ".xlim" was used to restrict the plot to just the United States.

  For task 3, A linear regression was used to predict labor numbers had COVID-19 not happened based on values from 2000 to 2019. Then, a heat map was generated for each year from 2021 to 2023, comparing the total employed population that was expected vs the actual employed population. To create the heat map a for loop was utilized to create a list of the difference between the actual 2022 value and the predicted 2022 value. The predication was subtracted from the actual so a job loss would be represented with a negative number. The values where plotted with the geography data.
  After this, line graphs were generated showing the plot of expected vs actual jobs for the United States, California, Florida, New York, Texas, and Virginia. A graph of predicted and actual values where both plotted with the predicated values being represented with a dashed line and plotted after the first so both could be overlayed with each other. 
  
##  Results:

###  Question one:

  
  ![Figure 1: Graph "Poverty in the United States (2018-2023)"](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Poverty%20in%20The%20United%20States%20(2018-2023).png)
#### Figure 1: Graph "Poverty in the United States (2018-2023)"

  ![Figure 2: Graph "Unemployment in the United States (2018-2023)"](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Unemployment%20in%20the%20United%20States%20(2018-2023).png)
 #### Figure 2: Graph "Unemployment in the United States (2018-2023)"
  
###  Question two: 

  ![Figure 3: Heat Map "Percent Difference in Employment by State (2019 vs. 2022)"](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Percent%20Difference%20in%20Employment%20by%20State%20(2019%20vs.%202022).png?raw=true)
 #### Figure 3: Heat Map "Percent Difference in Employment by State (2019 vs. 2022)" 
  
###  Question three: 

  ![Figure 4: Potential Loss of Jobs Due to Covid by State by 2021](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Potential%20Job%20Loss%20Due%20to%20Covid%20by%20State%20by%202021.png)
 #### Figure 4: Potential Loss of Jobs Due to Covid by State by 2021

  ![Figure 5: Potential Loss of Jobs Due to Covid by State by 2022](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Potential%20Loss%20of%20Jobs%20Due%20to%20Covid%20by%20State%20by%202022.png)
 #### Figure 5: Potential Loss of Jobs Due to Covid by State by 2022

  ![Figure 6: Potential Loss of Jobs Due to Covid by State by 2023](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Potential%20Loss%20of%20Jobs%20Due%20to%20Covid%20by%20State%20by%202023.png)
 #### Figure 6: Potential Loss of Jobs Due to Covid by State by 2023

  ![Figure 7: Prediction vs Actual in the United States](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20the%20United%20States.png)
 #### Figure 7: Prediction vs Actual in the United States

  ![Figure 8: Prediction vs Actual in Virginia](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20Virginia.png)
 #### Figure 8: Prediction vs Actual in Virginia

  ![Figure 9: Prediction vs Actual in Texas](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20Texas.png)
 #### Figure 9: Prediction vs Actual in Texas

  ![Figure 10: Prediction vs Actual in California](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20California.png)
 #### Figure 10: Prediction vs Actual in California

  ![Figure 11: Prediction vs Actual in Florida](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20Florida.png)
 #### Figure 11: Prediction vs Actual in Florida

 ![Figure 12: Prediction vs Actual in New York](https://github.com/lovin3cg/ENGR-315-Final-Project/blob/main/Figures%20Produced%20By%20Code/Prediction%20vs%20Actual%20in%20New%20York.png)
 #### Figure 12: Prediction vs Actual in New York
  
##  Conclusions    

### Question 1: 
  We decided to use poverty or employment as we felt these best reflected the experience and quality of life of the average American compared to something like gross domestic product. In addition the effects of covid on both were more readily apparent and immediate compared to it's effects on education.
  
  In "Poverty in the United States (2018-2023)" and "Employment in the United States (2018-2023)" there was a massive spike in unemployment. The unemployment rate increased greatly, from under 4% in 2019 to over 8% in 2020. For poverty rate, the poverty rate decreased in 2020 by nearly 0.5%, before increasing back to pre-COVID numbers. This could be due to stimulus checks and costs of living being lower, which allowed for some who were straddling the poverty line to jump above it. 
  
  Because of this data, it was concluded that the unemployment rate was a better measure because it shows an immediate, noticeable response. This was a surprise, as this was not the expectation. 

### Question 2:
  In the heat map "Percent Difference in Unemployment by State (2019 vs. 2022)," the map shows how each state recovered, with states in green seeing growth compared to where they sat pre-pandemic. What can be seen is that some states recovered well, with Utah recovering and surpassing the most compared to pre-COVID levels, while Maryland fared the worst. In general, the southern and western mountain states recovered well, while the northeast struggled to recover the most. 
  
  It was a surprise that Maryland fared so poorly, as its relatively small size suggests overlap in job markets with the states around it. The surrounding states recovered to near-2019 numbers, while Maryland was an outlier in its poor performance.

  ### Question 3: 
  Question 3's "Potential Job Loss Due to COVID by State" heat maps for 2021, 2022, and 2023 highlight interesting results. 
  
  California's 2021 performance was an outlier, but this may be due to the state's largest population, not total percentage. As well, Texas seemed to have fared poorly, alongside New York. California's performance was so bad that it skewed all 2021 data, with it single-handedly bringing down the minimum of the graph.
  
  In 2022, many states began to re-open their economies, and this is best seen in who performed best. States that re-opened like Florida, Texas, North Carolina, and Arizona gained the most jobs compared to the pre-COVID trend. New York, California, Virginia, and Maryland appeared to be the worst performers that year. 
  
  By 2023, the US economy had re-opened itself post-COVID, and this is best seen in the recovery. Most states had either reached or surpassed their projected numbers from the linear regression prediction. States previously in the negative like Virginia reached the green again, and the biggest performers post-COVID can be seen in Texas, California, and Michigan, while New York, California, and Illinois appear to be the worst performers.
  
  After these heat maps were generated, five states were selected to be examined closer, generating a graph of predicted vs actual labor force numbers for California, Florida, New York, Texas, Virginia, as well as the US as a whole. What can be seen is that as shown in the heat maps, many states had strong falls followed by quick growth. California and New York nearly reached the linear regression line, but never did reach expected numbers. Virginia just barely surpassed projections in 2023. Texas and Florida saw sharp growth between 2021 and 2022. The country as a whole recovered by 2022, surpassing the expected American labor force numbers. 

## Actions That Need To Be Completed to Run the Code (How to Reproduce the Results)
  1. Clone the repo, ensure all files go into a "Project" folder. 
  2. Download the data files, ensuring the data files are listed inside of Project/Data/. /archived data/ folder is not useful, but was an artifact from before our pivot points. 
  3. Compared produced figures with images generated in Project/Figures Produced By Code/

## Individual Reflections: 
  ##### Camden Lovings
  Overall, I thought this was an interesting experiment, and it surprised me how much data was available at the local-level for all of the economic data. I learned a lot about the post-COVID economic outlook. I learned that I should not be afraid to pivot when something is not working. There were multiple times when proper data could not be found, and a decision was made to try and make things work but using different, available sources. If I were to do this differently now, I would look at population trends alongside the data done, as I think there may be a correlation in states that saw growth in workforce numbers vs the overall population growth of these states. 
  
  Since the start of this course, I think I learned a lot about coding, and especially learned a lot about reading code. Especially as I was primarily support on the coding-side of this project, I learned a lot about how to read the code and figure out what it was telling me. My coding skills as a whole saw a lot of growth, but I definitely would still struggle to write code from scratch without some sort of reference like internet forums or code like our in-class assignments. My biggest feedback on this assignment is making the ReadMe requirements for the final submission a little clearer, as it has felt like at times I needed to go through three pages to find what I could have found on one bullet list. I think my study habits got better as the semester went on, as I got into a habit of turning work in earlier when possible. I think generally the class could be more engaging, but I think unfortunately, it is hard to get a full class engaged on learning a coding language. If a student loses where they are in class, they are likely to either stop showing up or slack in class, as the may feel lost otherwise. I think that has less to do with the course and more to do with coding as a concept. 

  ##### Connor Gunnell
  This project has been something of a roller coaster for me as when we started we had an idea but no real focus. This lead to a lot of time being spent on answering questions that didn't really have an answer made the assignment somewhat frustrating at times. A particular problem was the education data when initially wanted to focus on but ended up dropping. It was badly organized, wasn't standardization and was imprecise being organized by decade, but it was the first dataset we looked at so there was some sunk cost in trying to make it work. Once we dropped it was when progress really started. 

  A particular item of interest was the heatmaps of the united states. These where not originally planned to be included at all but after a comment from the professor following a the final review lead to probably the most impactful part of the results. There impact is especially of interest considering the code involving them was researched and written in a little under a day and only amounted to 260 characters of code, the hardest part was finding and matching geometry data to be used in the map. Overall this experience showcases that one should never be afraid to explore a new avenue as you never now what you may discover. 

  Going forward should this project be continued or had we restarted now I'd like to explore additional datasets to see if there are other items that would help in identifing the effects of covid to a greater degree; whether that be data examining different demographics or more precise data. Additionally I'd like to factor in population and population change in order to see if that had a large effect on the results. 
###  References/Source files:

    [1] U.S. Department of Agriculture, Economic Research Service. (2025, January 31). County-level data sets. https://www.ers.usda.gov/data-products/county-level-data-sets/documentation
    [2] US Census Bureau, “SAIPE Datasets,” Census.gov, Dec. 16, 2024. https://www.census.gov/programs-surveys/saipe/data/datasets.html
    [3] B. Spilsbury, “Making Heat Maps with Literal Maps: How to Use Python to Construct a Chloropleth,” Towards Data Science, Oct. 05, 2020. https://towardsdatascience.com/making-heat-maps-with-literal-maps-how-to-use-python-to-construct-a-chloropleth-6b65e4e33905/
    [4] U.S. Census Bureau, "TIGER/Line Shapefiles," Census.gov, 2026. https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.html
