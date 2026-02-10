"""
Data Processing Module
Handles data ingestion, cleaning, and transformation
"""

import pandas as pd
import numpy as np
from typing import Tuple, Dict
from config import Config


class DataProcessor:
    """Handles all data processing operations"""
    
    def __init__(self):
        self.sales_df = None
        self.costs_df = None
        self.products_df = None
        self.merged_df = None
        
    def load_data(self) -> bool:
        """
        Load all data files
        Returns: True if successful, False otherwise
        """
        try:
            print("📂 Loading data files...")
            self.sales_df = pd.read_csv(Config.SALES_FILE)
            self.costs_df = pd.read_csv(Config.COSTS_FILE)
            self.products_df = pd.read_csv(Config.PRODUCTS_FILE)
            print(f"   ✓ Loaded {len(self.sales_df)} sales records")
            print(f"   ✓ Loaded {len(self.costs_df)} cost records")
            print(f"   ✓ Loaded {len(self.products_df)} products")
            return True
        except Exception as e:
            print(f"❌ Error loading data: {str(e)}")
            return False
    
    def clean_data(self) -> bool:
        """
        Clean and validate data
        Returns: True if successful, False otherwise
        """
        try:
            print("\n🧹 Cleaning data...")
            
            # Remove duplicates
            initial_sales_count = len(self.sales_df)
            self.sales_df = self.sales_df.drop_duplicates()
            removed = initial_sales_count - len(self.sales_df)
            if removed > 0:
                print(f"   ✓ Removed {removed} duplicate sales records")
            
            # Handle missing values
            missing_before = self.sales_df.isnull().sum().sum()
            self.sales_df = self.sales_df.fillna(0)
            if missing_before > 0:
                print(f"   ✓ Filled {missing_before} missing values")
            
            # Validate data types
            self.sales_df['units_sold'] = pd.to_numeric(self.sales_df['units_sold'], errors='coerce').fillna(0)
            self.sales_df['discount_percent'] = pd.to_numeric(self.sales_df['discount_percent'], errors='coerce').fillna(0)
            
            print("   ✓ Data cleaning completed")
            return True
        except Exception as e:
            print(f"❌ Error cleaning data: {str(e)}")
            return False
    
    def merge_datasets(self) -> bool:
        """
        Merge sales, costs, and products data
        Returns: True if successful, False otherwise
        """
        try:
            print("\n🔗 Merging datasets...")
            
            # Merge sales with products
            merged = self.sales_df.merge(
                self.products_df,
                on='product_id',
                how='left'
            )
            
            # Merge with costs
            self.merged_df = merged.merge(
                self.costs_df,
                on='product_id',
                how='left'
            )
            
            print(f"   ✓ Merged {len(self.merged_df)} records")
            return True
        except Exception as e:
            print(f"❌ Error merging data: {str(e)}")
            return False
    
    def calculate_metrics(self) -> bool:
        """
        Calculate revenue, costs, and profit for each transaction
        Returns: True if successful, False otherwise
        """
        try:
            print("\n💰 Calculating financial metrics...")
            
            # Calculate revenue per transaction
            self.merged_df['discount_amount'] = (
                self.merged_df['unit_price'] * 
                self.merged_df['discount_percent'] / 100
            )
            self.merged_df['actual_price'] = (
                self.merged_df['unit_price'] - 
                self.merged_df['discount_amount']
            )
            self.merged_df['revenue'] = (
                self.merged_df['actual_price'] * 
                self.merged_df['units_sold']
            )
            
            # Calculate total cost per unit
            self.merged_df['total_cost_per_unit'] = (
                self.merged_df['manufacturing_cost'] +
                self.merged_df['shipping_cost'] +
                self.merged_df['marketing_cost'] +
                self.merged_df['overhead_cost']
            )
            
            # Calculate total cost and profit
            self.merged_df['total_cost'] = (
                self.merged_df['total_cost_per_unit'] * 
                self.merged_df['units_sold']
            )
            self.merged_df['profit'] = (
                self.merged_df['revenue'] - 
                self.merged_df['total_cost']
            )
            
            # Calculate profit margin
            self.merged_df['profit_margin'] = (
                (self.merged_df['profit'] / self.merged_df['revenue'] * 100)
                .replace([np.inf, -np.inf], 0)
                .fillna(0)
            )
            
            print("   ✓ Revenue calculated")
            print("   ✓ Costs calculated")
            print("   ✓ Profit margins calculated")
            return True
        except Exception as e:
            print(f"❌ Error calculating metrics: {str(e)}")
            return False
    
    def get_processed_data(self) -> pd.DataFrame:
        """Return the fully processed dataset"""
        return self.merged_df.copy()
    
    def get_summary_stats(self) -> Dict:
        """
        Generate summary statistics
        Returns: Dictionary with key metrics
        """
        if self.merged_df is None:
            return {}
        
        return {
            'total_revenue': self.merged_df['revenue'].sum(),
            'total_cost': self.merged_df['total_cost'].sum(),
            'total_profit': self.merged_df['profit'].sum(),
            'total_units_sold': self.merged_df['units_sold'].sum(),
            'num_products': self.merged_df['product_id'].nunique(),
            'num_months': self.merged_df['month'].nunique(),
            'avg_profit_margin': self.merged_df.groupby('product_id')['profit'].sum().sum() / 
                                 self.merged_df.groupby('product_id')['revenue'].sum().sum() * 100
        }
    
    def process_all(self) -> Tuple[bool, pd.DataFrame]:
        """
        Execute full data processing pipeline
        Returns: (success, processed_dataframe)
        """
        steps = [
            self.load_data,
            self.clean_data,
            self.merge_datasets,
            self.calculate_metrics
        ]
        
        for step in steps:
            if not step():
                return False, None
        
        return True, self.merged_df
