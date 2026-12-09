# Formula One Constructor Championship Predictions 🏎️

## Introduction

Formula One teams analyze massive volumes of data to design, develop, and optimize cars capable of winning the World Constructors’ Championship. While much of this data remains proprietary, publicly accessible historical results provide valuable insight into constructor and driver performance.

This repository combines historical Formula One data collection, data cleaning, feature engineering, exploratory data analysis, and predictive modeling to evaluate the factors associated with constructor performance.

## Project Goal

The primary objective of this project is to develop a predictive modeling framework capable of forecasting Formula One World Constructors’ Championship outcomes before the season begins using publicly accessible historical data.

A secondary objective is to develop a comprehensive, reproducible historical Formula One data repository that supports predictive modeling and future analytical applications.

## Project Evolution

### Original Implementation (2026 Predictions)

The original implementation was developed to predict the outcome of the 2026 Formula One World Constructors’ Championship using historical constructor-level performance data beginning with the 2000 season.

Data were collected from multiple publicly accessible sources and consolidated into a single constructor-level seasonal dataset. Supplementary driver-level datasets were created to incorporate historical driver experience, measured by Grand Prix starts and laps completed.

The resulting datasets were used for feature engineering, exploratory data analysis, model training, hyperparameter tuning, and preseason championship predictions.

#### Prediction Performance

<p align="center">
  <img src="Additional_Materials/Prediction_Graphics/2026_Predictions_vs_Actual.png"
       alt="2026 Predictions vs. Final Standings"
       width="700">
</p>

#### Model Limitations

The final model predictions were closely related to the final results of the 2025 Formula One season. This behavior is consistent with the Elastic Net model's variable importance, as the predictors retained by the model were primarily measures of prior-season performance.

`Prior_Season_Points_Prop` was the strongest predictor, followed by `Defending_Constructor_Champ`, `Prior_Season_Win_Prop`, `Defending_Driver_Champ`, and `Prior_Season_Grand_Prix_Wins_Last5GP`. In contrast, the coefficient for `Major_Reg_Change` was reduced to zero through regularization.

While prior-season performance is generally a strong predictor of constructor performance within a stable regulation period, the 2026 season introduced significant technical regulation changes that may reduce the predictive value of previous-season results. The original binary `Major_Reg_Change` variable provided limited information about the type or extent of these changes.

The original data collection process was also primarily designed around the requirements of the predictive model rather than the development of a comprehensive historical data repository. Consequently, the underlying datasets were limited in historical coverage and analytical flexibility.

### Repository Redevelopment (2027 Predictions)

Following the conclusion of the 2026 Formula One season, the repository is undergoing redevelopment to improve data integrity, historical coverage, source consistency, reproducibility, and predictive modeling capabilities.

Rather than collecting and consolidating data specifically for a single predictive modeling application, the revised approach establishes a comprehensive historical data foundation from which model-specific datasets can be generated.

#### Data Collection and Integrity

The revised data collection process prioritizes the official Formula One results website as the primary source of historical performance data. Supplemental sources are used when historical records are unavailable or incomplete.

Key improvements include:

- Expanding historical data collection to include all available Formula One seasons.
- Collecting individual session results rather than relying primarily on aggregated seasonal performance data.
- Standardizing variable names, data types, time formats, and race completion statuses across historical datasets.
- Identifying and addressing missing, inconsistent, or unavailable historical records.
- Documenting supplemental data collection and standardization procedures.
- Separating historical data collection and cleaning from model-specific feature engineering.
- Implementing validation procedures to assess dataset completeness, consistency, and compatibility.

This approach improves the traceability of engineered predictors by allowing seasonal performance measures to be derived directly from standardized historical results.

#### Constructor Lineage

Constructor names frequently change throughout Formula One history due to changes in ownership, branding, sponsorship, and power unit suppliers.

A centralized constructor lineage table is being developed to establish consistent identifiers for constructor organizations that have competed under various names during their time in Formula One.

Constructor lineage assignments are derived from Grand Prix race results rather than exclusively from championship standings to capture constructors that participated in a season but may not appear in the final championship standings.

This approach supports consistent longitudinal analysis while preserving the original constructor names reported in historical results.

#### Feature Engineering Improvements

The expanded historical datasets will provide opportunities to develop more detailed and comprehensive predictors of constructor performance.

Planned improvements include:

- Expanding the modeling population to include seasons beginning in 1997.
- Calculating prior-season and multi-season performance measures directly from historical session results.
- Incorporating additional measures of constructor reliability, driver experience, qualifying performance, and race performance.
- Representing major technical regulation changes through individual components, including aerodynamic, power unit, tyre, and chassis regulations.
- Developing a composite `Regulation_Change_Score` to represent the extent of technical changes introduced in a given season.
- Exploring interactions between technical regulation changes and historical performance measures.

These improvements are intended to provide a more comprehensive representation of constructor performance and potentially reduce reliance on individual prior-season performance measures.

#### Modeling and Evaluation

The revised modeling framework will continue to use chronological validation to account for the temporal structure of Formula One performance data.

Model development will utilize historical observations beginning with the 1997 season, with earlier historical records available for feature engineering.

Candidate models will be evaluated using expanding-window cross-validation. The highest-performing model configurations will subsequently be evaluated against the completed 2026 Formula One season before selecting a final model for generating preseason predictions for the 2027 season.

## Data Description

The redeveloped repository is designed to contain standardized historical Formula One results across multiple levels of observation.

### Historical Results

- Grand Prix and sprint race results
- Practice session results
- Qualifying and sprint qualifying results
- Fastest lap results
- Starting grid sumamries
- Pit stop summaries
- Drivers’ Championship standings
- Constructors’ Championship standings

Historical coverage varies by dataset according to the availability of official records and the introduction of individual session formats.

## Data Sources

### Primary Data Source

Historical Formula One session results and championship standings are primarily collected from the official Formula One website:

- [Official Formula 1 Results](https://www.formula1.com/en/results/)

### Supplemental Data Sources

Supplemental historical data are collected when records are unavailable or incomplete in the primary source:

- [StatsF1](https://www.statsf1.com/en/)

Supplemental records are standardized to match the structure and naming conventions of the primary datasets. Supplemental data collection procedures are documented within the associated data collection and cleaning notebooks.

### Constructor Lineage

Constructor lineage, branding continuity, and ownership transitions are compiled using historical documentation and cross-referenced with the Formula 1 Lineage Project:

- [Formula 1 Teams and Drivers Over the Years](https://flamingtempura.github.io/formula1-lineage/)

### Technical Regulation Changes

Information regarding major technical regulation changes is obtained from historical Formula One documentation, including:

- [The Key Regulation Changes in F1 History](https://www.formula1.com/en/latest/article/the-key-regulation-changes-in-f1-history-and-the-teams-that-nailed-them.2iq8c5E6S1HOffT5PBLl6i)

## Repo Files

*The repository structure is currently undergoing redevelopment. File descriptions and reproduction instructions will be updated as the revised data collection, feature engineering, and modeling workflows are finalized.*

### Additional Materials

- `Additional_Materials/`
  - `Web_Scraping/`: Quarto documents written in R for historical data collection and processing.
  - `Prediction_Graphics/`: Graphics displaying preseason championship predictions and comparisons with actual championship standings.
  - `Formula1-Regular.ttf`: Formula One font used to create prediction graphics.