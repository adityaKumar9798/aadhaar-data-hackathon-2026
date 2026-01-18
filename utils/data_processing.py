"""
Utility functions for Aadhaar data processing
"""

import pandas as pd
import numpy as np
from pathlib import Path
import glob

def load_all_csv_files(data_path):
    """
    Load all CSV files from a directory and combine them
    """
    all_files = glob.glob(f"{data_path}/*.csv")
    df_list = []
    
    for file in all_files:
        try:
            df = pd.read_csv(file)
            df_list.append(df)
            print(f"Loaded {file}: {len(df)} rows")
        except Exception as e:
            print(f"Error loading {file}: {e}")
    
    if df_list:
        combined_df = pd.concat(df_list, ignore_index=True)
        print(f"Total combined rows: {len(combined_df)}")
        return combined_df
    else:
        return pd.DataFrame()

def clean_date_column(df, date_column='date'):
    """
    Clean and convert date column to datetime format
    """
    if date_column in df.columns:
        df[date_column] = pd.to_datetime(df[date_column], format='%d-%m-%Y', errors='coerce')
        
        # Check for any remaining invalid dates
        invalid_dates = df[df[date_column].isna()]
        if len(invalid_dates) > 0:
            print(f"Found {len(invalid_dates)} rows with invalid dates")
            df = df.dropna(subset=[date_column])
    
    return df

def clean_numeric_columns(df):
    """
    Clean numeric columns by removing non-numeric characters and converting to int
    """
    for col in df.columns:
        if col not in ['date', 'state', 'district', 'pincode']:
            # Remove any non-numeric characters and convert to int
            df[col] = pd.to_numeric(df[col], errors='coerce')
            df[col] = df[col].fillna(0).astype(int)
    
    return df

def add_derived_columns(df):
    """
    Add derived columns for analysis
    """
    # Add year and month columns
    if 'date' in df.columns:
        df['year'] = df['date'].dt.year
        df['month'] = df['date'].dt.month
        df['month_name'] = df['date'].dt.strftime('%B')
    
    # Add total counts based on dataset type
    age_columns = [col for col in df.columns if 'age_' in col]
    if age_columns:
        df['total_count'] = df[age_columns].sum(axis=1)
    
    return df

def standardize_state_names(df):
    """
    Standardize state names for consistency
    """
    if 'state' in df.columns:
        df['state'] = df['state'].str.strip().str.title()
        
        # Handle common variations
        state_mapping = {
            'Jammu And Kashmir': 'Jammu and Kashmir',
            'Uttaranchal': 'Uttarakhand',
            'Orissa': 'Odisha',
            'Pondicherry': 'Puducherry'
        }
        
        for old_name, new_name in state_mapping.items():
            df['state'] = df['state'].str.replace(old_name, new_name, regex=False)
    
    return df

def get_data_summary(df, dataset_name):
    """
    Get summary statistics for a dataset
    """
    print(f"\n=== {dataset_name} Dataset Summary ===")
    print(f"Total Records: {len(df):,}")
    print(f"Date Range: {df['date'].min()} to {df['date'].max()}")
    print(f"Total States: {df['state'].nunique()}")
    print(f"Total Districts: {df['district'].nunique()}")
    
    if 'total_count' in df.columns:
        print(f"Total Count: {df['total_count'].sum():,}")
    
    print("\nColumns:", list(df.columns))
    print("\nMissing Values:")
    print(df.isnull().sum())
    
    return df

def merge_datasets(enrolment_df, demographic_df, biometric_df):
    """
    Merge all three datasets on common columns
    """
    # Common columns for merging
    common_cols = ['date', 'state', 'district', 'pincode']
    
    # Start with enrolment data
    merged_df = enrolment_df.copy()
    
    # Merge demographic data
    if len(demographic_df) > 0:
        merged_df = pd.merge(merged_df, demographic_df, 
                           on=common_cols, 
                           how='outer', 
                           suffixes=('', '_demo'))
    
    # Merge biometric data
    if len(biometric_df) > 0:
        merged_df = pd.merge(merged_df, biometric_df, 
                           on=common_cols, 
                           how='outer', 
                           suffixes=('', '_bio'))
    
    return merged_df

def calculate_kpis(df):
    """
    Calculate key performance indicators
    """
    kpis = {}
    
    if 'total_count' in df.columns:
        kpis['total_enrolments'] = df['total_count'].sum()
    
    # Calculate other age-specific metrics
    age_columns = [col for col in df.columns if 'age_' in col]
    for col in age_columns:
        kpis[f'total_{col}'] = df[col].sum()
    
    # State-wise metrics
    if 'state' in df.columns:
        kpis['total_states'] = df['state'].nunique()
        kpis['top_state'] = df.groupby('state')['total_count'].sum().idxmax() if 'total_count' in df.columns else None
    
    return kpis
