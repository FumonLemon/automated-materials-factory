## Data for Article Titled "Lung proteome and metabolize endotype in HIV-associated obstructive lung disease"

The data provided in this repository allows users to recreate our analysis. The datasets provided are as follows:

* Somascan_Cleaned_ERJ_Open.csv contains the aptamers measured using the SomaScan Somalogic platform. The columns reflect the aptamers and the rows reflect the samples. The aptamers are named in the column names using the Somascan sequence IDs. These aptamers have been log-transformed, centered, and scaled. The id column contains the patient IDs which link this dataset to the clinical data provided in Clinical_Data_ERJ_Open.csv. This dataset was provided by Somalogic and cleaned by the investigators of this study. 

* Clinical_Data_ERJ_Open.csv contains the demographic information for the samples in our proteomics dataset. The columns are as follows: 

id: Contains the patient IDs which links this dataset to the Somascan_Cleaned_ERJ_Open.csv file. 

Pair: Denotes the case-control pair each individual belongs to. 

art: Denotes if an individual was on antiretroviral treatment (ART) at time of study.  

ethnicity: Denotes self-identified ethnicity of each individual. 

fev1: Denotes the forced expiratory volume in 1-second for each individual in liters.

fvc: Denotes forced vital capacity of each individual in liters.

fev1fvc: Denotes ratio of FEV1 over FVC. 

age: Denotes whether an individual is below or above the age of 50 years. 

height: Denotes whether an individual is below or above 170cm in height. 

sex: Denotes sex of each individual. 

Pack_Years: Quantifies an individual's smoking exposure over time, determined by taking the product of the number of packs of cigarettes smoked per day by the number of years spent smoking. If zero, an individual has no smoking history. 

Smoking_Status: Denotes smoking status of each individual at time of study. If "Yes," individual is a current smoker. If "Former," individual has non-zero packyears but does not currently smoke. If "No," individual is not a current smoker and has zero packyears.

* Somascan_V4.1_7K_Annotated_Content_2020_External_12.14.20.xlsx contains the annotations for the aptamers measured in the Somascan_Cleaned_ERJ_Open.csv. This allows users to map the aptamers to their corresponding protein targets. The SeqID column contains the aptamer IDs which need to be converted to the column names in Somascan_Cleaned_ERJ_Open.csv. This can be done by taking an entry in the SeqID column, denoted x-y and converting this to "seq.x.y". This dataset was provided by Somalogic. 