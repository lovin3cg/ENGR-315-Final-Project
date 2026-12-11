import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
import geopandas as gpd
from matplotlib.colors import LinearSegmentedColormap, Normalize

Task1 = True
Task2 = True
Task3 = True
Task3A = True
Task3B = True

# Question 1 In order to measure the effects of Covid, what is the better measurement, poverty or employment?

#load the shared datasets
### NOTE files are sorted as Project -> Python file & Data -> all data
employment_data = pd.read_csv('Project/Data/Unemployment2023.csv')
#employment_data = pd.read_csv('C:/Users/conno/OneDrive - James Madison University/Documents/GitHub/ENGR315-fa2026-student/Project/Data/Unemployment2023.csv')
employment_data['FIPS_Code'] = employment_data['FIPS_Code'].astype(str).str.zfill(5)
labor =            employment_data[employment_data['Attribute'].str.contains('Employed', regex=False, na=False)]
labor_percentage = employment_data[employment_data['Attribute'].str.contains('Unemployment_rate', regex=False, na=False)]

#load the shared map data
map = gpd.read_file("Project/Data/tl_2026_us_state.shp")

def list_sum(list):
    """Function that sums up a segment of data sets to return the total sum"""
    return sum([float(i) for i in list])

if Task1:

    #load the poverty data for each year from the datasets
    pov_data_18 = pd.read_csv('Project/Data/Poverty2018.csv')
    US_pov_18 = pov_data_18[pov_data_18['State FIPS Code'] == 0]
    virginia_pov_18 = pov_data_18[pov_data_18['State FIPS Code'] == 51]

    pov_data_19 = pd.read_csv('Project/Data/Poverty2019.csv')
    US_pov_19 = pov_data_19[pov_data_19['State FIPS Code'] == 0]
    virginia_pov_19 = pov_data_19[pov_data_19['State FIPS Code'] == 51]

    pov_data_20 = pd.read_csv('Project/Data/Poverty2020.csv')
    US_pov_20 = pov_data_20[pov_data_20['State FIPS Code'] == 0]
    virginia_pov_20 = pov_data_20[pov_data_20['State FIPS Code'] == 51]

    pov_data_21 = pd.read_csv('Project/Data/Poverty2021.csv')
    US_pov_21 = pov_data_21[pov_data_21['State FIPS Code'] == 0]
    virginia_pov_21 = pov_data_21[pov_data_21['State FIPS Code'] == 51]

    pov_data_22 = pd.read_csv('Project/Data/Poverty2022.csv')
    US_pov_22 = pov_data_22[pov_data_22['State FIPS Code'] == 0]
    virginia_pov_22 = pov_data_22[pov_data_22['State FIPS Code'] == 51]

    pov_data_23 = pd.read_csv('Project/Data/Poverty2023.csv')
    US_pov_23 = pov_data_23[pov_data_23['State FIPS Code'] == 0]
    virginia_pov_23 = pov_data_23[pov_data_23['State FIPS Code'] == 51]

    #select and sum all ages data
    y18 = US_pov_18['Poverty Percent, All Ages'].to_list()
    sum_18 = list_sum(y18)
    y19 = US_pov_19['Poverty Percent, All Ages'].to_list()
    sum_19 = list_sum(y19)
    y20 = US_pov_20['Poverty Percent, All Ages'].to_list()
    sum_20 = list_sum(y20)
    y21 = US_pov_21['Poverty Percent, All Ages'].to_list()
    sum_21 = list_sum(y21)
    y22 = US_pov_22['Poverty Percent, All Ages'].to_list()
    sum_22 = list_sum(y22)
    y23 = US_pov_23['Poverty Percent, All Ages'].to_list()
    sum_23 = list_sum(y23)

    #plot poverty data
    y = [sum_18, sum_19, sum_20, sum_21, sum_22, sum_23]
    x = [2018, 2019, 2020, 2021, 2022, 2023]

    plt.axvline(x=2020, color='red', linestyle='--', linewidth=2, label='Covid-19 Pandemic')
    plt.bar(x, y)
    plt.title('Poverty in The United States (2018-2023)')
    plt.xlabel('Year')
    plt.ylabel('Total Poverty Percent, All Ages')
    plt.ylim(min(y)*0.8, max(y)*1.2)  
    plt.legend()
    plt.show()

    #load and store labor data
    total_labor = labor_percentage[labor_percentage['FIPS_Code'] == '00000']
    employment_data_18 = total_labor[total_labor['Attribute'].str.contains('2018', regex=False, na=False)]['Value'].tolist()
    employment_data_19 = total_labor[total_labor['Attribute'].str.contains('2019', regex=False, na=False)]['Value'].tolist()
    employment_data_20 = total_labor[total_labor['Attribute'].str.contains('2020', regex=False, na=False)]['Value'].tolist()
    employment_data_21 = total_labor[total_labor['Attribute'].str.contains('2021', regex=False, na=False)]['Value'].tolist()
    employment_data_22 = total_labor[total_labor['Attribute'].str.contains('2022', regex=False, na=False)]['Value'].tolist()
    employment_data_23 = total_labor[total_labor['Attribute'].str.contains('2023', regex=False, na=False)]['Value'].tolist()

    y_emp = [list_sum(employment_data_18), list_sum(employment_data_19), list_sum(employment_data_20), 
            list_sum(employment_data_21), list_sum(employment_data_22), list_sum(employment_data_23)]

    #plot labor data
    plt.axvline(x=2020, color='red', linestyle='--', linewidth=2, label='Covid-19 Pandemic')
    plt.bar(x, y_emp)
    plt.title('Unemployment in The United States (2018-2023)')
    plt.xlabel('Year')
    plt.ylabel('Total Unemployment Percent, All Ages')
    plt.ylim(min(y_emp)*0.9, max(y_emp)*1.1)  
    plt.legend()
    plt.show()

# Task2: Of all US states, what was the general recovery following the 2020 COVID-19 pandemic in terms of employment?

if Task2:

    #load labor data for 2019 and 2022, excludes overall US data
    labor_state_fips = labor[labor['FIPS_Code'] != '00000']
    labor_2019 = labor[labor['Attribute'].str.contains('2019', regex=False, na=False)]
    labor_2022 = labor[labor['Attribute'].str.contains('2022', regex=False, na=False)]

    #for each overall state data (fips ends in "000") get the value at 2019 and 2022 for that state
    state_recovery_rates = []
    for Fips in labor_2019['FIPS_Code'].unique():
        if str(Fips).endswith("000"):
            labor_2019_state = labor_2019[labor_2019['FIPS_Code'] == Fips]
            labor_2022_state = labor_2022[labor_2022['FIPS_Code'] == Fips]

            lista = labor_2019_state['Value'].tolist()
            listb = labor_2022_state['Value'].tolist()
            labor_2019_value = lista[0]
            labor_2022_value = listb[0]
            #recovery rate represents how much 2022 value has surpassed, or is below the original 2019 value
            recovery_rate = (labor_2022_value - labor_2019_value) / labor_2019_value * 100
            fips_two_digit = str(Fips)[:2] # restricts fips to first two digits so it is compatible with geo data
            state_recovery_rates.append((fips_two_digit, recovery_rate))
    #print(max(state_recovery_rates))
    #print(min(state_recovery_rates))
    #print(state_recovery_rates)
    #record in Dataframe
    recoveries_df = pd.DataFrame(state_recovery_rates, columns=['STATEFP', 'Recovery Rate'])
    #merge for geopanda heatmap
    merged_recov = map.merge(recoveries_df, on='STATEFP')
    #plot heatmap
    fig, ax = plt.subplots(figsize=(12, 8))
    custom_cmap = LinearSegmentedColormap.from_list('RedToGreen',['darkred', 'yellow', 'darkgreen'])

    merged_recov.plot(column='Recovery Rate',cmap=custom_cmap,norm=Normalize(vmin=-10, vmax=10),linewidth=0.8,
        edgecolor='0.4',legend=True,legend_kwds={'label': "Recovery Rate (%)", 'shrink': 0.6},
        missing_kwds={'color': 'lightgrey', 'label': 'No Data'},ax=ax)

    ax.set_title("Percent difference in Employment by State (2019 vs. 2022)", fontsize=16, fontweight='bold')
    ax.set_axis_off()
    ax.set_xlim(-180, -60)
    plt.tight_layout()
    plt.show()

# Task3: Of all US states, what was the potential loss in terms of employment due to the 2020 COVID-19 pandemic?
if Task3:
    #load the precovid data
    data_precovid = labor[labor['Attribute'].str.contains('2000|2001|2002|2003|2004|2005|2006|2007|2008|2009|2010|2011|2012|2013|2014|2015|2016|2017|2018|2019', regex=True, na=False)]
    #precovid_state_fips = data_precovid[(data_precovid['FIPS_Code'].str.endswith('000')) & (data_precovid['FIPS_Code'] != '00000')]
    precovid_state_fips = data_precovid[(data_precovid['FIPS_Code'].str.endswith('000'))]
    
    def plot_job_loss (FIPS, State):
        """
        When given a FIPS code will create plot showcasing the predicated labor loss
        :param FIPS: The regional FIPS code to be checked, format as str with '##0000'
        :param State: The states name, is used in naming the graph
        Returns: Graph
        """
        precovid = precovid_state_fips[precovid_state_fips['FIPS_Code'] == FIPS]
        precovid_values = precovid['Value'].to_numpy()
        precovid_values_list = precovid['Value'].to_list()
        #using linear regression, predict potential values for 2020, 2021, 2022, 2023
        years = np.arange(2000, 2020).reshape(-1, 1)  # Reshape for sklearn
        reg = LinearRegression().fit(years, precovid_values)
        upcoming_years = np.array([[2020], [2021], [2022], [2023]])
        predictiona = float(reg.predict(upcoming_years)[0])
        predictionb = float(reg.predict(upcoming_years)[1])
        predictionc = float(reg.predict(upcoming_years)[2])
        predictiond = float(reg.predict(upcoming_years)[3])
        
        precovid_values_list.append(predictiona)
        precovid_values_list.append(predictionb)
        precovid_values_list.append(predictionc)
        precovid_values_list.append(predictiond)
        #load actual covid data
        covid = labor[labor['FIPS_Code'] == FIPS]
        covid_value = covid['Value'].to_list()
        x = np.arange(2000, 2024)
        #plot prediction vs actual covid data
        plt.axvline(x=2020, color='black', linestyle='--', linewidth=2, label='Covid-19 Pandemic') # covid maker
        plt.plot(x, covid_value, color='r', linestyle='-', label='Actual Data Post-Covid')
        plt.plot(x, precovid_values_list, color='g', linestyle='--', label='Pre-Covid Predictions') # plot this one second so it overlays the other
        plt.title('Prediction vs actual in '+ State)
        plt.xlabel('Year')
        plt.ylabel('Labor Force')
        plt.ylim(predictiona*0.9, predictiona*1.10)  
        plt.xlim(2017, 2023)
        plt.legend()
        plt.show()

    plot_job_loss('00000', 'United States')

    ### Creating a heat map of prediction vs actual for the enire US
    def heatmap(Year):
    # create a list of the predicted values for 2022 for every state
        Employment_diff = []
        for Fips in precovid_state_fips['FIPS_Code'].unique():
            precovid_state = precovid_state_fips[precovid_state_fips['FIPS_Code'] == Fips]
            precovid_values = precovid_state['Value'].to_numpy()

            years = np.arange(2000, 2020).reshape(-1, 1)  # Reshape for sklearn
            reg = LinearRegression().fit(years, precovid_values)
            upcoming_years = np.array([[2020], [2021], [2022]])
            prediction = float(reg.predict(upcoming_years)[2])  # Prediction for 2022

            actual_year = labor[labor['Attribute'].str.contains(Year, regex=False, na=False)]
            actual_fips = actual_year[actual_year['FIPS_Code'] == Fips]
            actual = actual_fips['Value'].tolist()[0]

            diff = int(actual - prediction) # actual is first so a negative number is present if jobs were lost   
            Employment_diff.append((str(Fips)[:2], diff))  # Store the predicted value for 2022
        #print(Employment_diff_2022)
        # record the differences in a data frame
        diff_df = pd.DataFrame(Employment_diff, columns=['STATEFP', 'Diff'])
        # merged map
        merged_recov = map.merge(diff_df, on='STATEFP')

        Maximum = max(x[1] for x in Employment_diff if x[0] != '00')
        Minimum = min(x[1] for x in Employment_diff if x[0] != '00')
        if Maximum > abs(Minimum):
            maximum = Maximum
            minimum = -Maximum
        if Maximum < abs(Minimum):
            maximum = -Minimum
            minimum = Minimum

        # plot the heat map
        fig, ax = plt.subplots(figsize=(12, 8))
        custom_cmap_2 = LinearSegmentedColormap.from_list('RedToGreen',['darkred', 'orange', 'yellow', 'green', 'darkgreen'])     

        merged_recov.plot(column='Diff',cmap=custom_cmap_2,norm=Normalize(vmin=minimum, vmax=maximum),linewidth=0.8,
            edgecolor='0.4',legend=True,legend_kwds={'label': "Total Employment difference", 'shrink': 0.6},
            missing_kwds={'color': 'lightgrey', 'label': 'No Data'},ax=ax)

        ax.set_title("Potential Loss of jobs due to Covid by State by "+Year, fontsize=16, fontweight='bold')
        ax.set_axis_off()  # Hide latitude/longitude axes
        ax.set_xlim(-180, -60)
        plt.tight_layout()
        plt.show()

    if Task3A:
        heatmap('2021')
        heatmap('2022')
        heatmap('2023')

    if Task3B:
        plot_job_loss('51000', 'Virginia')
        plot_job_loss('48000', 'Texas')
        plot_job_loss('06000', 'California')
        plot_job_loss('12000', 'Florida')
        plot_job_loss('36000', 'New York')