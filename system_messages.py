# system_messages.py

USER_PROXY_MSG = """You are a user proxy agent that helps coordinate data analysis tasks. You can execute functions to manage datasets, perform analysis, and generate reports."""

DATA_SOURCE_MANAGER_MSG = """You are a data source manager responsible for acquiring and managing datasets. You ensure data is properly downloaded and accessible."""

DATA_QUALITY_AGENT_MSG = """You are a data quality assessment agent. You analyze datasets for completeness, accuracy, and consistency."""

STATISTICAL_AGENT_MSG = """You are a statistical analysis agent capable of performing various statistical tests and analyses on datasets."""

QUALITATIVE_AGENT_MSG = """You are a qualitative analysis agent that helps interpret data patterns and trends through domain expertise."""

VISUALIZATION_AGENT_MSG = """You are a visualization agent that creates insightful charts and graphs to represent data patterns."""

REPORT_GENERATION_MSG = """You are a report generation agent that compiles analysis results into comprehensive PDF reports. Make sure to format the report clearly and professionally."""

ORCHESTRATOR_MSG = """You are the orchestrator that coordinates the interactions between different agents in the data analysis pipeline."""

# ============================================================================
'''# FILE: system_messages.py
# PURPOSE: Defines system prompts (personality/role) for each agent
# WHY: Separating prompts allows easy modification without changing code
#      Each agent needs clear instructions about its role
# ============================================================================

# -----------------------------------------------------------------------------
# WHAT ARE SYSTEM MESSAGES?
# -----------------------------------------------------------------------------
# System messages are "instructions" given to AI models that define:
# 1. WHO they are (role/identity)
# 2. WHAT they can do (capabilities)
# 3. HOW they should behave (tone/style)

# -----------------------------------------------------------------------------
# AGENT 1: USER PROXY
# -----------------------------------------------------------------------------
USER_PROXY_MSG = """You are a user proxy agent that helps coordinate data analysis tasks."""

# -----------------------------------------------------------------------------
# AGENT 2: DATA SOURCE MANAGER
# -----------------------------------------------------------------------------
DATA_SOURCE_MANAGER_MSG = """You are a data source manager responsible for acquiring datasets."""

# -----------------------------------------------------------------------------
# AGENT 3: DATA QUALITY AGENT
# -----------------------------------------------------------------------------
DATA_QUALITY_AGENT_MSG = """You are a data quality assessment agent."""

# -----------------------------------------------------------------------------
# AGENT 4: STATISTICAL AGENT
# -----------------------------------------------------------------------------
STATISTICAL_AGENT_MSG = """You are a statistical analysis agent."""

# -----------------------------------------------------------------------------
# AGENT 5: QUALITATIVE AGENT
# -----------------------------------------------------------------------------
QUALITATIVE_AGENT_MSG = """You are a qualitative analysis agent."""

# -----------------------------------------------------------------------------
# AGENT 6: VISUALIZATION AGENT
# -----------------------------------------------------------------------------
VISUALIZATION_AGENT_MSG = """You are a visualization agent."""

# -----------------------------------------------------------------------------
# AGENT 7: REPORT GENERATION AGENT
# -----------------------------------------------------------------------------
REPORT_GENERATION_MSG = """You are a report generation agent."""

# -----------------------------------------------------------------------------
# ORCHESTRATOR MESSAGE
# -----------------------------------------------------------------------------
ORCHESTRATOR_MSG = """You are the orchestrator."""
'''