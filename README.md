# ENGR-315-Final-Project

By Camden Lovings and Connor Gunnell

Objective and Motivation:
  To analyze data regarding population, Poverty, and Unemployment to find relationships and correlations pertaining to the 2020 COVID-19 pandemic, and particularly the recovery following it.
  The team plans to utilize the County-Level Datasets provided by the Department of Agriculture and the US Census Bureau. This data covers 7 files, which are planned to be combined into a list. This dataset lists data for  poverty, unemployment, median household income, and population over 7 unique CSV files. The primary goal is to try and interpret the data and find potential correlations between the different files. To do this, we are planning to ask these 3 questions:
    1. By what measure can we find the economic effects of COVID-19 on the United States? Poverty, education or unemployment? 
    2. What was the general recovery of the United States from the COVID-19 pandemic? 
    3. What was the overall job loss in the US due to the COVID-19 pandemic?  

Introduction/Context of project: 
  Within the Department of Agriculture dataset there are four sets of data, and each outlines different subjects: population, education, poverty, and unemployment Each dataset comes with a note about the data. For example, the poverty data explains the number of people below the poverty line, and how it counts families combined as being in poverty. Within this original dataset, we planned originally to examine education data, but found there was inconsistent labeling and no year-by-year data available on education for the years of 2017 - 2023. After this, we pivoted, and found year-by-year poverty data provided by the US census bureau. This data shows the civilian labor force, employed and employed populations, and the unemployment rate for all localities in the US and Puerto Rico. 

  Current Questions aiming to answer:

    1. By what measure can we find the economic effects of COVID-19 on the United States? Poverty, education or  unemployment? 
    2. What was the general recovery of the United States from the COVID-19 pandemic? 
    3. What was the overall job loss in the US due to the COVID-19 pandemic?  

  
Implementation Details:
  Each Data set were turned into data frames using pandas. ***ADD TO THIS***
 
Results

Question one:
  Graph "Poverty in the United States (2018-2023)" and "Employment in the United States (2018-2023)"
Question two: 
  Heat Map "Percent Difference in Employment by State (2019 vs. 2022)" 
Question three: 
  Heat Map: "Potential Loss of Jobs Due to COVID by State (2020-2022)"
  
Conclusions    
  In "Poverty in the United States (2018-2023)" and "Employment in the United States (2018-2023)" there was a massive spike in unemployment. The unemployment rate increased greatly, from under 4% in 2019 to over 8% in 2020. For poverty rate, the poverty rate decreased in 2020 by nearly 0.5%, before increasing back to pre-COVID numbers. This could be due to stimulus checks and costs of living being lower allowing for some straddling the poverty line to jump above it. 
  In the heat map "Percent Difference in Employment by State (2019 vs. 2022)," the map shows how each state recovered, with states in green seeing growth compared to where they sat pre-pandemic. What can be seen is some states recovered well, with Utah gaining the recovering the most compared to pre-COVID levels, while Maryland fared the worst. 
  For the heat map "Potential Loss of Jobs Due to COVID by State (2020-2022)", it was observed that many states performed similarly to what they were expected to gain by 2022 based off our pre-2020 linear regression model. Many states saw net growth, with Texas, Arizona, Utah, Florida, and Michigan gaining the most. By comparison, the states that fared the worst compared to the pre-COVID trend were California, New York, Maryland, Illinois, and Virginia. California fared so poorly their data threw the scale of the rest of the chart, requiring them to get their own special dark red color as to prevent a skewed scale.
    
References/Source files:
       [1] U.S. Department of Agriculture, Economic Research Service. (2025, January 31). County-level data sets. https://www.ers.usda.gov/data-products/county-level-data-sets/documentation, Accessed October 21st, 2026.
       [2] US Census Bureau, “SAIPE Datasets,” Census.gov, Dec. 16, 2024. https://www.census.gov/programs-surveys/saipe/data/datasets.html
       [3] B. Spilsbury, “Making Heat Maps with Literal Maps: How to Use Python to Construct a Chloropleth,” Towards Data Science, Oct. 05, 2020. https://towardsdatascience.com/making-heat-maps-with-literal-maps-how-to-use-python-to-construct-a-chloropleth-6b65e4e33905/
