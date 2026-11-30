#----------------------------------------------------------------------------------------------------#
# FILE: projectc_template.py									#
# PURPOSE: Analyze eddy flux data from Harvard Forest						#
#												#
#----------------------------------------------------------------------------------------------------#


#----------#
# Notes:   #
#----------#

#----------------------#
# Required libraries   #
#----------------------#

import numpy as np
import matplotlib.pyplot as plt
import random

#---------------------------#
# FUNCTION: readdata        #
#---------------------------#

def readdata(filename):
    '''
    Gets data from a txt or csv file and stores it in a NumPy array

    Parameters
    -----------
    filename - str

    Returns
    --------
    data - NumPy array
    '''
    # Purpose: Read in Harvard Forest data 
    # returns numpy array, contains all data from file
    data = np.genfromtxt(filename, filling_values= 0 , delimiter = ',', skip_header = 1)
    return data

def summarizedata(hf):
    '''
    Plots CO2 data against time from the data and finds mean, quantiles and number of data points

    Parameters
    -----------
    hf - NumPy array

    Returns
    --------
    Number of data points, CO2 mean, CO2 25th quantile, CO2 75th quantile in a list
    '''
    # Purpose:
    #	Create a plot of the CO2 data as a time series
    #	Calculate several summary statistics about the dataset.
    
    # Read in data from the Harvard Forest
    
    mask = ((hf[:,0] % 4 == 0) & (hf[:,0] % 100 != 0)) | (hf[:,0] % 400 == 0)
    days = hf[:,2].copy()
    days[mask] /= 366
    days[~mask] /= 365
    timeFraction = hf[:,0] + days
    co2 = hf[:,3].reshape(len(hf),1)
    
    plt.figure(figsize=(10,5), layout = 'constrained')
    plt.plot(timeFraction, co2, color='green', linestyle = None, marker = 'x')
    plt.title('Carbon dioxide flux over time')
    plt.xlabel('Date')
    plt.ylabel('CO2 flux')
    plt.show()
    
    
    
    # Find the number of data points
    num_data_points = len(co2)
    
    # Find the mean of the data
    co2_mean = np.cumsum(co2, axis = 0)[-1,0].item()/num_data_points
        
    # Find the 25th percentile of the data points
    quantile_25 = np.quantile(co2, 0.25, axis = 0, method='inverted_cdf')[0].item()
        
    # Find the 75th percentile of the data points
    quantile_75 = np.quantile(co2, 0.75, axis = 0, method='inverted_cdf')[0].item()
        
    # Return the number of data points, the mean, the 25th percentile, and the 75th percentile
    return [num_data_points, co2_mean, quantile_25, quantile_75]

#---------------------------#
# FUNCTION: missingdata     #
#---------------------------#

def missingdata(hf):
    
    '''
    Finds the proportion of days every year that is missing data entries, returns the percentage of data missing every year for each year

    Parameters
    -----------
    hf - NumPy array

    Returns
    --------
    missingList - list
    '''
    
    # Read in the data from the Harvard Forest
    timeData = hf[:,:3]
    year_set = set(timeData[:,0])
    year_list = [str(item) for item in range(int(timeData[0,0].item()), int(timeData[-1,0].item())+1)]
    # Find the percentage of data in each year that are missing
    '''your code''' 
    missingList = []
    numYears = int((timeData[-1,0] - timeData[0,0]).item()) + 1
    targetYear = timeData[0,0]
    for i in range(numYears):
        if targetYear in timeData[:,0]:
            target_list = timeData[timeData[:,0] == targetYear]
            missingList.append((len(target_list)/365)*100)
        else:
            missingList.append(100)
        targetYear += 1
    # Create a bar plot showing the percentage of data that are
    # missing in each year
    color_list = [(random.random(),random.random(),random.random()) for i in range(numYears)]
    fig, ax = plt.subplots(figsize=(13,6))
    ax.bar(year_list, missingList, color=color_list)
    ax.set_ylabel('Percentage of data missing')
    ax.set_title('Proportion of missing data by year')
    # Display the plot
    plt.show()
    
    # Return the result
    return missingList

#---------------------------#
# FUNCTION: seasonalcycle   #
#---------------------------#

def seasonalcycle(hf):
    '''
    Finds the average flux by month for each year and plots some of these years.

    Parameters
    -----------
    hf - NumPy array

    Returns
    --------
    flux_array - NumPy array
    '''
    # Purpose: 
    # 	Find the average flux by month for each year
    #	Plot the average monthly flux for years 1995 through (and including) 2000.
    
    # Read in the data from the Harvard Forest
    data = hf[:,:4]
    
    # Determine the range of years
    start_year = data[0,0]
    end_year = data[-1,0]
    numYears = int((end_year - start_year).item()) + 1
    flux_list = []
    
    # Find the average CO2 flux in each month
    for i in range(numYears):
        list = []
        current_year = start_year + i
        list.append((current_year).item())
        flux_year = data[data[:,0] == current_year]
        for j in range(1,13):
            if j in flux_year[:,1]:
                target_list = flux_year[flux_year[:,1] == j]
                list.append(target_list[:,3].sum()/len(target_list))
            else:
                list.append(np.nan)
        flux_list.append(list)
    # Plot the average fluxes by month in several different years
    flux_array = np.array(flux_list)

    fig, ax = plt.subplots(figsize=(13,6))

    month_list = [month for month in range(1,13)]
    color_list = [(random.random(),random.random(),random.random()) for i in range(len(flux_list)-12)]
    label_list = [start_year + add_year for add_year in range(len(flux_list)-12)]
    for year in range(len(flux_list)-12):
        ax.plot(month_list, flux_array[year,1:], color=color_list[year], marker = 'x', label=label_list[year])

    ax.set_ylabel('CO2 flux')
    ax.set_title('Average CO2 flux by month')
    ax.legend()
    # Display the plot
    plt.show()
    
    # Return the result
    return flux_array

#---------------------------#
# FUNCTION: HFregression    #
#---------------------------#

class HFregression:

    def __init__(self, X, z, times):
        '''
        Instantiates the class 

        Parameters
        -----------
        X - n x p NumPy array
        z - n x 1 NumPy array
        times - n x 1 NumPy array
        '''
    # X is a matrix of predictor variables (including the intercept term)
    # z is a vector of observations
    # times is a vector that provides the times values associated with each observation.
    # This vector should be formatted in year and fraction of year (e.g., 1995.265)
        self.X = X
        self.z = z
        self.times = times

    def fit(self):
        '''
        Estimates coefficients for each predictor variable 
        '''
        # Estimate regression coefficients
        # Store coefficients as an instance variable
        # self.beta = ...
        interceptColumn = np.ones((len(self.X),1))
        self.X = np.hstack((interceptColumn, self.X))
        self.beta = np.linalg.inv(self.X.T @ self.X) @ self.X.T @ self.z
        self.beta = np.reshape(self.beta, (4))

    def predict(self):
        '''
        Uses estimated coefficients and the matrix of predictor variables to predict CO2 flux for every entry
        '''
        # Calculate modeled CO2 fluxes
        # self.prediction = ...
    

        self.prediction = self.X @ self.beta

        
        return self.prediction

    def correlation(self):
        '''
        Calculates the R value correlation for the model and returns it
        '''
        # Calculate correlation between
        # observed and predicted CO2 fluxes
        # return ...
        self.betacorrelation = round(np.corrcoef(self.X, self.beta)[0,1],2)
        return self.betacorrelation
        

    def plot(self):
        '''
        Plotting the model versus the actual observations and another plot showing the contribution of each predictor variable
        '''
        # Plot observed and predicted CO2 fluxes
        fig, ax = plt.subplots(2, figsize=(13,6))
        ax[0].plot(self.times, self.prediction, label = 'Model')
        ax[0].plot(self.times, self.z, label = 'Data')
        ax[0].legend()
        ax[0].set_xlabel('Date')
        ax[0].set_ylabel('CO2 Flux')
        fig.suptitle('Time series of model fit')
        

        indicator_list = ['Intercept', 'Net radiation', 'Air temperature', 'Water vapor', 'Wind speed']
        for i in range(len(self.beta)):
            instance_list = self.X[:,i].copy()
            ax[1].plot(self.times, instance_list * self.beta[i], label = indicator_list[i])
        ax[1].legend()
        ax[1].set_xlabel('Date')
        ax[1].set_ylabel('CO2 Flux')
        fig.text(0.05, 0.95, f'r={self.betacorrelation}')
        plt.show()


def averagecarbon(hf, modelest):

    '''
    For the model data, calculate average carbon flux per year and plot, returning the predicted flux per year

    Parameters
    -----------
    hf - NumPy array
    modelest - NumPy array

    Returns
    --------
    flux_list - list
    '''
    
    # PURPOSE: calculate the average carbon flux from the 
    # model for each year of the simulations. Create a time series plot
    # showing the carbon flux by year.
    
    # Read in the data from the Harvard Forest
    data = hf[:,:4]
    
    # Calculate the average, modeled CO2 flux for each year
    start_year = data[0,0]
    end_year = data[-1,0]
    numYears = int((end_year - start_year).item()) + 1
    num_list = []
    for i in range(numYears):
        current_year = start_year + i
        number_observations = len(data[data[:,0] == current_year])
        if number_observations != 0:
            num_list.append(number_observations)
        else:
            num_list.append(0)
    flux_list = []

    for index in range(len(num_list)):
        prev_index = 0
        target_list = modelest[prev_index:num_list[index]+1]
        flux_list.append(np.sum(target_list)/np.size(target_list))
    
    # Create a plot of points showing the average modeled CO2 flux for each year
    fig, ax = plt.subplots(figsize=(13,6))
    year_list = [item for item in range(int(start_year.item()), int(end_year.item())+1)]
    ax.plot(year_list, flux_list, color='blue')
    ax.set_title('Modelled Average CO2 Flux per Year')
    ax.set_xlabel('Year')
    ax.set_ylabel('CO2 Flux')
    ax.plot(year_list, [0 for i in range(len(year_list))], color='black')
    # Display the plot
    plt.show()
    
    # Return the result
    return flux_list



#-----------------------------------------#
# Execute the functions defined above     #
#-----------------------------------------#

if __name__ == "__main__": 
    filename              = 'harvard_forest-2.csv'
    hf                    = readdata(filename)
    ndata,hf25,hf50,hf75  = summarizedata(hf)
    missing_data          = missingdata(hf)
    month_means           = seasonalcycle(hf)
    X = hf[:,4:-1]
    z = hf[:,3].reshape((len(X),1))
    mask = ((hf[:,0] % 4 == 0) & (hf[:,0] % 100 != 0)) | (hf[:,0] % 400 == 0)
    days = hf[:,2].copy()
    days[mask] /= 366
    days[~mask] /= 365
    times = hf[:,0] + days
    # times = # Create a vector of times associated with the data points for plotting.
    hf_reg                = HFregression(X,z,times)
    hf_reg.fit()
    prediction		  = hf_reg.predict()
    r_value 		  = hf_reg.correlation()
    hf_reg.plot()
    means                 = averagecarbon(hf, prediction) 

#-----------------------------------------------------------------------------------------------#
# END OF SCRIPT
#-----------------------------------------------------------------------------------------------#