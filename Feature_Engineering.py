# ============================================================================
# Import libraries
# ============================================================================
import pandas as pd
import os

# ============================================================================
# Load raw dataset
# ============================================================================
raw_data_2027 = pd.read_csv("Data_Files/raw_data_2027.csv")
driver_data = pd.read_csv("Data_Files/driver_web_scraped.csv")

# ============================================================================
# Replace identifying columns with single composite ID
# ============================================================================

def process_id_column(df, id_cols):
    df = df.copy()

    df["ID"] = df[id_cols].astype(str).agg("_".join, axis=1)
    df = df.drop(columns=["Constructor_Lineage_ID"])
    df = df[["ID"] + [col for col in df.columns if col != "ID"]]

    return df

# Apply to raw dataset
id_cols = ["Constructor_Lineage_ID", "Season", "Team_Name"]

raw_data_2027 = process_id_column(raw_data_2027, id_cols)

# ============================================================================
# Driver-Level Features from Supplementary Data:
# - Driver_Lineup_Career_Race_Starts
# - Driver_Lineup_3_Season_Race_Starts
# - Driver_Lineup_Career_Laps_Completed
# - Driver_Lineup_3_Season_Laps_Completed
# ============================================================================

# ----------------------------------------------------------------------------
# 1) Prepare supplementary data
# ----------------------------------------------------------------------------

features = ["Race_Starts", "Laps_Completed"]

driver_data = driver_data.copy()

driver_data["Year"] = driver_data["Year"].astype(int)

for col in features:
    driver_data[col] = pd.to_numeric(
        driver_data[col],
        errors="raise"
    )

# Validate supplementary data
assert not driver_data.duplicated(["Driver", "Year"]).any()
assert not driver_data[["Driver", "Year"] + features].isna().any().any()

# ----------------------------------------------------------------------------
# 2) Output containers
# ----------------------------------------------------------------------------

results = {
    "A_total": {},
    "B_total": {},
    "A_3s": {},
    "B_3s": {}
}

# ----------------------------------------------------------------------------
# 3) Feature engineering loop
# ----------------------------------------------------------------------------

for driver_prefix in ["A", "B"]:

    driver_col = f"Driver_{driver_prefix}"

    # ------------------------------
    # Merge supplementary data
    # ------------------------------
    tmp = raw_data_2027[["ID", "Season", driver_col]].merge(
        driver_data,
        left_on=driver_col,
        right_on="Driver",
        how="left"
    )

    # ------------------------------
    # Career before current season
    # ------------------------------
    tmp_total = tmp[tmp["Year"] < tmp["Season"]]

    results[f"{driver_prefix}_total"] = (
        tmp_total
        .groupby("ID")[features]
        .sum()
    )

    # ------------------------------
    # Prior 3 Seasons
    # ------------------------------
    tmp_3s = tmp[
        (tmp["Year"] < tmp["Season"]) &
        (tmp["Year"] >= tmp["Season"] - 3)
    ]

    results[f"{driver_prefix}_3s"] = (
        tmp_3s
        .groupby("ID")[features]
        .sum()
    )

# ----------------------------------------------------------------------------
# 4) Build final dataframe
# ----------------------------------------------------------------------------

df = raw_data_2027.copy()

for value_col in features:

    df[f"Driver_Lineup_Career_{value_col}"] = (
        results["A_total"][value_col].reindex(df["ID"]).fillna(0).values +
        results["B_total"][value_col].reindex(df["ID"]).fillna(0).values
    )

    df[f"Driver_Lineup_3_Season_{value_col}"] = (
        results["A_3s"][value_col].reindex(df["ID"]).fillna(0).values +
        results["B_3s"][value_col].reindex(df["ID"]).fillna(0).values
    )

# ----------------------------------------------------------------------------
# 5) Cleanup
# ----------------------------------------------------------------------------

df = df.drop(columns=["Driver_A", "Driver_B"])

raw_data_2027 = df

# Verify changes
raw_data_2027.columns

# ============================================================================
# Create Prior Season Points Proportion
# ============================================================================

def create_prior_season_points_prop(df):
    df = df.copy()

    # Avoid division by zero
    df["Prior_Season_Points_Prop"] = (
        df["Prior_Season_Points_Earned"] /
        df["Prior_Season_Points_Total"]
    ).replace([float("inf"), -float("inf")], 0)

    # Handle NaN values and clip to [0, 1]
    df["Prior_Season_Points_Prop"] = df["Prior_Season_Points_Prop"].fillna(0)
    df["Prior_Season_Points_Prop"] = df["Prior_Season_Points_Prop"].clip(0, 1)

    # Drop original columns
    df = df.drop(
        columns=[
            "Prior_Season_Points_Earned",
            "Prior_Season_Points_Total"
        ]
    )

    return df

# Apply to raw data set
raw_data_2027 = create_prior_season_points_prop(raw_data_2027)

# ============================================================================
# Create Prior Season Points Proportion (First 7 Race Weekends)
# ============================================================================

def create_Prior_Season_Points_Prop_First7_Weekends(df):
    df = df.copy()

    # Avoid division by zero
    df["Prior_Season_Points_Prop_First7_Weekends"] = (
        df["Prior_Season_Points_Earned_First7_Weekends"] /
        df["Prior_Season_Points_Total_First7_Weekends"]
    ).replace([float("inf"), -float("inf")], 0)

    # Handle NaN values and clip to [0, 1]
    df["Prior_Season_Points_Prop_First7_Weekends"] = df["Prior_Season_Points_Prop_First7_Weekends"].fillna(0)
    df["Prior_Season_Points_Prop_First7_Weekends"] = df["Prior_Season_Points_Prop_First7_Weekends"].clip(0, 1)

    # Drop original columns
    df = df.drop(
        columns=[
            "Prior_Season_Points_Earned_First7_Weekends",
            "Prior_Season_Points_Total_First7_Weekends"
        ]
    )

    return df

# Apply to raw data set
raw_data_2027 = create_Prior_Season_Points_Prop_First7_Weekends(raw_data_2027)

# ============================================================================
# Create Prior Season Points Proportion (Last 7 Race Weekends)
# ============================================================================

def create_Prior_Season_Points_Prop_Last7_Weekends(df):
    df = df.copy()

    # Avoid division by zero
    df["Prior_Season_Points_Prop_Last7_Weekends"] = (
        df["Prior_Season_Points_Earned_Last7_Weekends"] /
        df["Prior_Season_Points_Total_Last7_Weekends"]
    ).replace([float("inf"), -float("inf")], 0)

    # Handle NaN values and clip to [0, 1]
    df["Prior_Season_Points_Prop_Last7_Weekends"] = df["Prior_Season_Points_Prop_Last7_Weekends"].fillna(0)
    df["Prior_Season_Points_Prop_Last7_Weekends"] = df["Prior_Season_Points_Prop_Last7_Weekends"].clip(0, 1)

    # Drop original columns
    df = df.drop(
        columns=[
            "Prior_Season_Points_Earned_Last7_Weekends",
            "Prior_Season_Points_Total_Last7_Weekends"
        ]
    )

    return df

# Apply to raw data set
raw_data_2027 = create_Prior_Season_Points_Prop_Last7_Weekends(raw_data_2027)

# ============================================================================
# Create Prior Season Win Proportion
# ============================================================================

def create_prior_season_gp_win_prop(df):
    df = df.copy()

    # Avoid division by zero
    df["Prior_Season_GP_Win_Prop"] = (
        df["Prior_Season_GP_Wins"] /
        df["Prior_Season_GP_Count"]
    ).replace([float("inf"), -float("inf")], 0)

    # Handle NaN values and clip to [0, 1]
    df["Prior_Season_GP_Win_Prop"] = df["Prior_Season_GP_Win_Prop"].fillna(0)
    df["Prior_Season_GP_Win_Prop"] = df["Prior_Season_GP_Win_Prop"].clip(0, 1)

    # Drop original columns
    df = df.drop(columns=["Prior_Season_GP_Wins"])

    return df

# Apply to raw data set
raw_data_2027 = create_prior_season_gp_win_prop(raw_data_2027)

# ============================================================================
# Create Prior Season Fastest Lap Proportion
# ============================================================================

def create_prior_fl_prop(df):
    df = df.copy()

    # Avoid division by zero
    df["Prior_Season_GP_Fastest_Lap_Prop"] = (
        df["Prior_Season_GP_Fastest_Lap_Count"] /
        df["Prior_Season_GP_Count"]
    ).replace([float("inf"), -float("inf")], 0)

    # Handle NaN values and clip to [0, 1]
    df["Prior_Season_GP_Fastest_Lap_Prop"] = df["Prior_Season_GP_Fastest_Lap_Prop"].fillna(0)
    df["Prior_Season_GP_Fastest_Lap_Prop"] = df["Prior_Season_GP_Fastest_Lap_Prop"].clip(0, 1)

    # Drop original columns
    df = df.drop(
        columns=[
            "Prior_Season_GP_Fastest_Lap_Count",
            "Prior_Season_GP_Count"
        ]
    )

    return df

# Apply to raw data set
raw_data_2027 = create_prior_fl_prop(raw_data_2027)

# ============================================================================
# Create Proportion of Previous 3 Season Race Starts for the Driver Lineup
# ============================================================================

def create_driver_lineup_3_season_race_start_prop(df):
    df = df.copy()

    # Avoid division by zero
    df["Driver_Lineup_3_Season_Race_Start_Prop"] = (
        df["Driver_Lineup_3_Season_Race_Starts"] /
        (df["Prior_3_Season_GP_Count"] * 2))

    # Handle NaN values and clip to [0, 1]
    df["Driver_Lineup_3_Season_Race_Start_Prop"] = df["Driver_Lineup_3_Season_Race_Start_Prop"].fillna(0)
    df["Driver_Lineup_3_Season_Race_Start_Prop"] = df["Driver_Lineup_3_Season_Race_Start_Prop"].clip(0, 1)

    # Drop original columns
    df = df.drop(
        columns=[
            "Driver_Lineup_3_Season_Race_Starts",
            "Prior_3_Season_GP_Count"
        ]
    )

    return df

# Apply to raw data set
raw_data_2027 = create_driver_lineup_3_season_race_start_prop(raw_data_2027)

# ============================================================================
# Create Proportion of Laps Driven in Previous 3 Seasons for the Driver Lineup
# ============================================================================

def create_driver_lineup_3_season_laps_prop(df):
    df = df.copy()

    # Avoid division by zero
    df["Driver_Lineup_3_Season_Laps_Prop"] = (
        df["Driver_Lineup_3_Season_Laps_Completed"] /
        (df["Prior_3_Season_Lap_Count"] * 2))

    # Handle NaN values and clip to [0, 1]
    df["Driver_Lineup_3_Season_Laps_Prop"] = df["Driver_Lineup_3_Season_Laps_Prop"].fillna(0)
    df["Driver_Lineup_3_Season_Laps_Prop"] = df["Driver_Lineup_3_Season_Laps_Prop"].clip(0, 1)

    # Drop original columns
    df = df.drop(
        columns=[
            "Driver_Lineup_3_Season_Laps_Completed",
            "Prior_3_Season_Lap_Count"
        ]
    )

    return df

# Apply to raw data set
raw_data_2027 = create_driver_lineup_3_season_laps_prop(raw_data_2027)

# ============================================================================
# Simplify Engine Branding to match 2027 Season Providers
# ============================================================================

def simplify_engine_branding(df, col="Engine_Branding"):
    df = df.copy()

    keep_brands = {"FERRARI", "MERCEDES", "HONDA", "FORD", "AUDI"}

    df[col] = (
        df[col]
        .fillna("OTHER")
        .astype(str)
        .str.upper()
    )

    df[col] = df[col].where(df[col].isin(keep_brands), "OTHER")

    return df

# Apply to raw data set
raw_data_2027 = simplify_engine_branding(raw_data_2027)

# ============================================================================
# Combine Regulation Change Variables into total `Regulation_Change_Score`
# ============================================================================

def create_regulation_change_score(df):
    df = df.copy()

    df["Regulation_Change_Score"] = (
        df["Aero_Reg_Change"] +
        df["PowerUnit_Reg_Change"] +
        df["Tyre_Reg_Change"] +
        df["Chassis_Reg_Change"]
    )

    return df

# Apply to raw data set
raw_data_2027 = create_regulation_change_score(raw_data_2027)

# ============================================================================
# Replace null values with the mean
# ============================================================================
cols_to_fill = raw_data_2027.columns.drop("Constructor_Champion")

for col in cols_to_fill:
    if raw_data_2027[col].dtype in ["float64", "int64"]:
        raw_data_2027[col] = raw_data_2027[col].fillna(raw_data_2027[col].mean())

# ============================================================================
# Split data into train and test sets (for 2026 predictions)
# ============================================================================

train = raw_data_2027[raw_data_2027['Season'] != 2027].copy()
final  = raw_data_2027[raw_data_2027['Season'] == 2027].copy()

# ============================================================================
# Write processed datasets to CSV
# ============================================================================

output_dir = "Data_Files"
os.makedirs(output_dir, exist_ok=True)

train.to_csv(os.path.join(output_dir, "Train.csv"), index=False)
final.to_csv(os.path.join(output_dir, "Final.csv"), index=False)

print(f"Train and Test datasets saved to '{output_dir}' folder.")