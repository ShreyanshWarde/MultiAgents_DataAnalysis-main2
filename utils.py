# utils.py
import os
import subprocess
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from fpdf import FPDF
from typing import List, Dict, Any
import numpy as np
from sklearn.preprocessing import StandardScaler

def download_dataset_via_git(url: str) -> str:
    """Download dataset from a Git repository"""
    try:
        # Extract repo name from URL
        repo_name = url.split('/')[-1]
        os.makedirs('data', exist_ok=True)
        subprocess.run(['git', 'clone', url, f'data/{repo_name}'])
        return f"Dataset downloaded successfully to data/{repo_name}"
    except Exception as e:
        return f"Error downloading dataset: {str(e)}"

def get_dataset_file_paths(directory: str) -> List[str]:
    """Get paths of all dataset files in directory"""
    dataset_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(('.csv', '.xlsx', '.json')):
                dataset_files.append(os.path.join(root, file))
    return dataset_files

def assess_data_quality(file_path: str) -> Dict[str, Any]:
    """Assess quality of dataset"""
    try:
        df = pd.read_csv(file_path)
        return {
            'missing_values': df.isnull().sum().to_dict(),
            'duplicates': len(df[df.duplicated()]),
            'row_count': len(df),
            'column_count': len(df.columns)
        }
    except Exception as e:
        return {'error': str(e)}

def perform_statistical_analysis(file_path: str) -> Dict[str, Any]:
    """Perform statistical analysis on dataset"""
    try:
        df = pd.read_csv(file_path)
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        
        stats = {
            'summary': df[numeric_cols].describe().to_dict(),
            'correlations': df[numeric_cols].corr().to_dict()
        }
        return stats
    except Exception as e:
        return {'error': str(e)}

def perform_qualitative_analysis(file_path: str) -> Dict[str, Any]:
    """Perform qualitative analysis on dataset"""
    try:
        df = pd.read_csv(file_path)
        categorical_cols = df.select_dtypes(include=['object']).columns
        
        analysis = {
            'value_counts': {col: df[col].value_counts().to_dict() for col in categorical_cols},
            'unique_counts': {col: df[col].nunique() for col in categorical_cols}
        }
        return analysis
    except Exception as e:
        return {'error': str(e)}

def create_visualizations(file_path: str) -> List[str]:
    """Create visualizations from dataset"""
    try:
        df = pd.read_csv(file_path)
        os.makedirs('visualizations', exist_ok=True)
        visualization_paths = []
        
        # Create correlation heatmap for numeric columns
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 1:  # Need at least 2 columns for correlation
            plt.figure(figsize=(10, 6))
            sns.heatmap(df[numeric_cols].corr(), annot=True)
            plt.title('Correlation Heatmap')
            plt.savefig('visualizations/correlation_heatmap.png')
            plt.close()
            visualization_paths.append('visualizations/correlation_heatmap.png')
        
        # Create boxplots for numeric columns
        if len(numeric_cols) > 0:
            plt.figure(figsize=(12, 6))
            df[numeric_cols].boxplot()
            plt.title('Distribution of Numeric Features')
            plt.xticks(rotation=45)
            plt.savefig('visualizations/boxplots.png')
            plt.close()
            visualization_paths.append('visualizations/boxplots.png')
            
        # Create scatter plots for pairs of numeric columns with species coloring
        if len(numeric_cols) >= 2 and 'Species' in df.columns:
            plt.figure(figsize=(10, 6))
            sns.scatterplot(data=df, x='SepalLengthCm', y='PetalLengthCm', hue='Species')
            plt.title('Sepal Length vs Petal Length by Species')
            plt.savefig('visualizations/scatter_sepal_petal.png')
            plt.close()
            visualization_paths.append('visualizations/scatter_sepal_petal.png')
            
        return visualization_paths
    except Exception as e:
        return [f'Error creating visualizations: {str(e)}']
        
        return ['visualizations/correlation_heatmap.png', 'visualizations/boxplots.png']
    except Exception as e:
        return [f'Error creating visualizations: {str(e)}']

def generate_pdf_report(analysis_results: Dict[str, Any], visualization_paths: List[str]) -> str:
    """Generate PDF report with analysis results and visualizations"""
    try:
        pdf = FPDF()
        
        # Set up the document
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        
        # Title
        pdf.set_font('Arial', 'B', 24)
        pdf.cell(0, 20, 'Iris Dataset Analysis Report', ln=True, align='C')
        pdf.ln(10)
        
        # 1. Data Quality Section
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(0, 10, '1. Data Quality Assessment', ln=True)
        pdf.ln(5)
        
        if 'data_quality_agent' in analysis_results:
            quality_results = analysis_results['data_quality_agent']
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 10, 'Dataset Overview:', ln=True)
            pdf.set_font('Arial', '', 12)
            pdf.cell(100, 10, f'Total Rows: {quality_results["row_count"]}')
            pdf.cell(90, 10, f'Total Columns: {quality_results["column_count"]}', ln=True)
            pdf.cell(100, 10, f'Duplicate Rows: {quality_results["duplicates"]}', ln=True)
            
            # Missing Values Table
            pdf.ln(5)
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 10, 'Missing Values by Column:', ln=True)
            pdf.set_font('Arial', '', 12)
            
            # Table headers
            pdf.cell(80, 10, 'Column Name', 1)
            pdf.cell(40, 10, 'Missing Count', 1, ln=True)
            
            # Table rows
            for col, count in quality_results['missing_values'].items():
                pdf.cell(80, 10, col, 1)
                pdf.cell(40, 10, str(count), 1, ln=True)
        
        pdf.add_page()
        # 2. Statistical Analysis Section
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(0, 10, '2. Statistical Analysis', ln=True)
        pdf.ln(5)
        
        if 'statistical_agent' in analysis_results:
            stats_results = analysis_results['statistical_agent']['summary']
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 10, 'Numeric Features Summary:', ln=True)
            pdf.set_font('Arial', '', 10)
            
            # Table headers
            headers = ['Feature', 'Mean', 'Std', 'Min', '25%', '50%', '75%', 'Max']
            widths = [40, 25, 25, 25, 25, 25, 25, 25]
            
            for i, header in enumerate(headers):
                pdf.cell(widths[i], 10, header, 1)
            pdf.ln()
            
            # Table rows
            for feature, stats in stats_results.items():
                if feature != 'Id':  # Skip Id column
                    pdf.cell(widths[0], 10, feature, 1)
                    pdf.cell(widths[1], 10, f"{stats['mean']:.2f}", 1)
                    pdf.cell(widths[2], 10, f"{stats['std']:.2f}", 1)
                    pdf.cell(widths[3], 10, f"{stats['min']:.2f}", 1)
                    pdf.cell(widths[4], 10, f"{stats['25%']:.2f}", 1)
                    pdf.cell(widths[5], 10, f"{stats['50%']:.2f}", 1)
                    pdf.cell(widths[6], 10, f"{stats['75%']:.2f}", 1)
                    pdf.cell(widths[7], 10, f"{stats['max']:.2f}", 1)
                    pdf.ln()
        
        # 3. Qualitative Analysis Section
        pdf.add_page()
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(0, 10, '3. Species Distribution', ln=True)
        pdf.ln(5)
        
        if 'qualitative_agent' in analysis_results:
            qual_results = analysis_results['qualitative_agent']
            species_counts = qual_results['value_counts']['Species']
            
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 10, 'Species Count:', ln=True)
            pdf.set_font('Arial', '', 12)
            
            # Table headers
            pdf.cell(80, 10, 'Species', 1)
            pdf.cell(40, 10, 'Count', 1, ln=True)
            
            # Table rows
            for species, count in species_counts.items():
                pdf.cell(80, 10, species, 1)
                pdf.cell(40, 10, str(count), 1, ln=True)
        
        # 4. Visualizations Section
        pdf.add_page()
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(0, 10, '4. Data Visualizations', ln=True)
        pdf.ln(5)
        
        # Add visualizations with captions
        for viz_path in visualization_paths:
            if 'correlation_heatmap' in viz_path:
                pdf.set_font('Arial', 'B', 12)
                pdf.cell(0, 10, 'Feature Correlation Heatmap:', ln=True)
                pdf.image(viz_path, x=10, y=None, w=190)
                pdf.ln(140)  # Space for the image
            elif 'boxplots' in viz_path:
                pdf.set_font('Arial', 'B', 12)
                pdf.cell(0, 10, 'Feature Distributions:', ln=True)
                pdf.image(viz_path, x=10, y=None, w=190)
                pdf.ln(140)
            elif 'scatter_sepal_petal' in viz_path:
                pdf.set_font('Arial', 'B', 12)
                pdf.cell(0, 10, 'Sepal Length vs Petal Length by Species:', ln=True)
                pdf.image(viz_path, x=10, y=None, w=190)
        
        # Save report
        report_path = 'analysis_report.pdf'
        pdf.output(report_path)
        return f"Report generated successfully: {report_path}"
    except Exception as e:
        return f"Error generating report: {str(e)}"