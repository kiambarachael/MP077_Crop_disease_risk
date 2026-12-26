# MP_077 Crop_Disease_Risk_Program
       **by Rachael kiamba

## INTRODUCTION
The project is about creating a program that can detect the risk_level as "High" or "Low" based on weather conditions. The weather conditions used in this program are specifically humidity,temperature and rainfall.The program is organized into various files that work collaboratively to make this program successful despite the errors encountered during the making of this program.The project was designated as challenging,that was true based on the complex codes that came  with it but it provided a great learning opportunity to grow python-wise.

## The structure
This program as stated earlier is made up of files that worked collaboratively to the final product.
### The files involved:
- `main.py`- this file runs the main program which generates outputs too
- `generated_weather_data.py`- this file generates the csv file stored in data file
- `crop_disease_risk_data.csv`- this file holds the weather dataset
- `decision_stump.py`- this file learns the rule and uses that knowledge to make      predictions that are eventually used to test accuracy 
- the testing files are used to check whether the code is working according to plan
- `plotting.py`- this file contains the graph of accuracy against theshold
- the output files are generated from the `main.py` that links the relevant files

## The Technology Used
This program was programmed in Visual Studio Code(VS Code) editor with the use of python extensions and installed programs like: python version 3.14,numpy and matplotlib installed through the vs code terminal.This program was then pushed to the current platform Github.

## How to run this program
Install Vs code and in terminal check the python version using the command prompt: py --version 
Install numpy and matplotlib using the following command : py -3.14 install numpy matplotlib
Set your installed python as an interpreter
run the generated_weather_data.py to obtain a dataset in cvsv format in the terminal by typing : py -3.14 generated_weather_data.py
The code is run through typing py -3.14 main.py in the VS Code terminal.
The main.py code starts the program,processing_data.py loads the csv file and validates the data,the decision_stump.py finds the best rule and tests its predictions on testing data,plotting.py creates the accuracy against threshold graph and the final outputs are the graph and the results obtained.

## Dataset information
The program uses synthetic weather data generated using NumPy.A fixed random seed of 64 is used to make the generated dataset reproducible.The dataset contains 100 records with four columns:
       -Humidity
       -Temperature
       -Rainfall
       -Risk level
The risk level is classified as High when humidity, temperature or rainfall falls outside the specified ranges. Otherwise, the risk level is Low.The dataset is generated for this project and does not represent actual measurements collected from farms.

## About the author
The author of this project(me) is Rachael Nzilani Kiamba.


