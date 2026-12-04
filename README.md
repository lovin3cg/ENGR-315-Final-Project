# ENGR-315-Final-Project

By Camden Lovings and Connor Gunnell

Objective and Motivation:
  To analyze data regarding Education, population, Poverty, and Unemployment to find relationships, correlations or other interesting phenomena, especially pertaining to the 2020 COVID-19 pandemic, and particularly the recovery following it.
  The team plans to utilize the County-Level Datasets provided by the Department of Agriculture. This data covers 4 files, which are planned to be combined in a list. This dataset lists data for education, poverty, unemployment and median household income, and population over 4 unique CSV files. The primary goal is to try and interpret the data and find potential correlations between the different files. To do this, we are planning to ask these 3 questions:
    1. What were the effects of the COVID-19 pandemic on employment?
    2. For poverty and employment in Virginia, what was the effect of the COVID-19 pandemic?
    3. Of all localities, which had the the greatest and worst recoveries in employment between 2020 and 2022? 

Introduction/Context of project: 
  Within the dataset there are four sets of data, and each outlines different subjects. Each dataset comes with a note about the data. For example, the poverty data explains the number of people below the poverty line, and how it counts families combined as being in poverty. The education dataset comes with no notes but does show 49 different pieces of data for each county, from bachelors degrees, to high school graduation rates, to even less than a high school diploma, showing values by decade starting in 1970. The unemployment data shows civilian labor force, employed, and unemployed, as well the unemployment rate for each year from 2000-2023. Finally, the population dataset shows the census data, estimates of population in the years following the census, and the change factors, between births, deaths, domestic migration, and immigration. 

  Current Questions aiming to answer:

  1. What were the effects of the COVID-19 pandemic on poverty nationally?
    
  2. For poverty and employment in Virginia, what was the effect of the COVID-19 pandemic?

  3. Of all localities, which had the the greatest and worst recovery in employment between 2020 and 2022? 

  
Implementation Details:
  Each Data set has a unique "Attribute" column as described above. These attributes separates the data by a specific attribute, ex. within the education data an attribute is "High school diploma only", each attribute is followed by a date. In order for the data to be processed each data set will need to be processed for each specific attribute utilizing .split functions to create separate data based on the year and attribute, the date was then located and stored with a 'for' loop. The .join function was used to recombine attributes without the date. 
  
  For the education dataset there was variation in the attribute description, an attribute error list an each unique attribute was entered. A processing function was created which used each unique attribute to filter and standardized each attribute. 
 
Results

Question one:
  Graph "Poverty in the United States (2018-2023)"
Question two: 
  Graph "Comparison of Poverty and Employment in Virginia (2018-2023)" 
Question three:
  State with the best recovery rate: NC with a rate of 6.72%
  State with the worst Labor recovery rate is Maryland with a rate of -2.34%
  
Conclusions    
  In "Poverty in the United States (2018)-(2023)" there is a drop in poverty in 2020. This could be due to a change in the cost of living and housing, as economic activity was limited during the pandemic. As well, many people just around the poverty line may have seen their status change due to the government stimulus checks handed out during the pandemic.
  For the graph of Poverty and Employment in Virginia, there is a drop in poverty and employment in 2020. By 2022, poverty had spiked back to near-2018 levels. Employment dropped significantly in 2020 and bottomed out in 2021, before rebounding sharply, above pre-COVID levels by 2022. 
  For the recovery rates, North Carolina recovered the best, with a change in the employment rate of 6.72%. The worst recovery rate was Maryland, which did not completely recover, with a change of -2.34%.
    
References/Source files:
        U.S. Department of Agriculture, Economic Research Service. (2025, January 31). County-level data sets. https://www.ers.usda.gov/data-products/county-level-data-sets/documentation, Accessed October 21st, 2026.
