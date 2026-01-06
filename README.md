# AIoT Human Gesture Recognition

## Overview
End-to-end pipeline for recognizing five hand-gesture letters using MbientLab MetaMotionR IMU data, MongoDB for storage, and both statistical & neural-network models.


## Prerequisites
- Anaconda or Miniconda
- Python 3.10 (3.10.18 recommended)
- MongoDB Community Server running locally  
- Python dependencies (found in the "requirements.txt" file)


## Steps for implementation

1. Install Python requirements:
 - Create a new python environment (Anaconda is recommended)
 - In this environment, run:
    pip install -r requirements.txt

2. Collect measurements with MetaBase:
 - Select "New Session"
 - In the sensor options, we used both "Accelerometer" and "Gyroscope". Take your measuraments at the same time using exactly the same sampling frequency for the 2 sensors.
 - Then start measuring. Every session should have the same duration as possibe.
 - After stopping the m, MetaBase will generate 2 distinct .csv files.
 - Get these files and paste them in the "raw_data" folder. 
 - After pasting the 2 .csv files, execute the raw_data_handler.py file. This file will use a function called merge_data() to automatyically combine the 2 .csvs into 1 and then save the new .csv file in the corresponding class folder within the "data" folder. Before executing the raw_data_handler.py file, be sure to change the input parameters of the merge_data() function to corresponding class label with format "class_X, where X is the letter for wich you are taking measures, and the file name with format "class_X_S", where S is the number if the session. E.g. For the 1st session of letter "A", execute merge_data as: merge_data("class_A", "class_A_1")

 3. Loading Data at MongoDB
 - Create a new Mongo Server and a new connection with this Server
 - In this connection, create a database and in this database, create a collection
 - Write down:
    a. The client ('client')
    b. The database name ('db')
    c. The collection name ('col')
   as values of the corresponding parameters in the "config.yml" file
 - To load the data, execute the "aiot_dataset_creation.ipynb" file

 4. Dataset pre-processing, visualization and classification
  - After uploading the data to the Mongo Server, execute the "aiot_project.ipynb" file in order to:
    a. Download from Server
    b. Visualize
    c. Pre-process
    d. Use for classification (Statistical Classifiers & NN)
   The letters dataset.
 - Change the parameter values of the "config.yml" file to fine-tune the visualization and classification results.