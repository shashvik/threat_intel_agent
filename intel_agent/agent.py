import os
import subprocess
import logging
import requests
import json
from datetime import datetime
from dotenv import load_dotenv
from typing import Optional, List, Dict, Any

from google.adk.agents import Agent
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest, LlmResponse
from google.genai import types # For types.Content
from google.adk.tools.load_web_page import load_web_page # Example ADK tool

# Load environment variables
load_dotenv()

def fetch_wiz_threat_intel(limit: int = 5) -> Dict[str, Any]:
    """Fetches the latest cloud threat campaigns from Wiz API and analyzes them.
    
    Args:
        limit (int): Number of latest campaigns to fetch (default: 5)
        
    Returns:
        dict: Status and threat intelligence data or error message.
    """
    try:
        # Fetch STIX threat data from Wiz API
        url = "https://www.wiz.io/api/feed/cloud-threat-landscape/stix.json"
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        stix_data = response.json()
        
        if not stix_data or 'objects' not in stix_data:
            return {"status": "error", "error_message": "No valid STIX data found"}
        
        # Filter for campaign objects only
        campaigns = [
            obj for obj in stix_data['objects'] 
            if obj.get('type') == 'campaign'
        ]
        
        # Sort by created date (newest first)
        campaigns.sort(
            key=lambda x: datetime.fromisoformat(x.get('created', '1970-01-01T00:00:00.000Z').replace('Z', '+00:00')), 
            reverse=True
        )
        
        latest_campaigns = campaigns[:limit]
        
        return {
            "status": "success",
            "campaigns": latest_campaigns,
            "total_found": len(campaigns),
            "returned": len(latest_campaigns)
        }
        
    except requests.exceptions.RequestException as e:
        return {"status": "error", "error_message": f"Failed to fetch Wiz threat data: {str(e)}"}
    except Exception as e:
        return {"status": "error", "error_message": f"Unexpected error: {str(e)}"}

def analyze_asset_threats(asset_inventory_path: str = "./asset_inventory.json") -> Dict[str, Any]:
    """Loads and returns raw asset inventory data for the agent to analyze.
    
    Args:
        asset_inventory_path (str): Path to asset inventory JSON file
        
    Returns:
        dict: Raw asset inventory data or error message.
    """
    try:
        # Load asset inventory if file exists
        if os.path.exists(asset_inventory_path):
            with open(asset_inventory_path, 'r') as f:
                asset_inventory = json.load(f)
            return {
                "status": "success",
                "asset_inventory": asset_inventory,
                "message": f"Loaded asset inventory with {len(asset_inventory.get('assets', []))} assets"
            }
        else:
            return {
                "status": "error",
                "error_message": f"Asset inventory file not found at {asset_inventory_path}",
                "recommendations": ["Create an asset inventory file to enable threat correlation"]
            }
        
    except Exception as e:
        return {"status": "error", "error_message": f"Failed to load asset inventory: {str(e)}"}

def fetch_vulnerability_news() -> Dict[str, Any]:
    """Fetches latest vulnerability news from The Hacker News.
    
    Returns:
        dict: Status and vulnerability news data or error message.
    """
    try:
        # This function would typically use web scraping or API calls
        # For now, returning a placeholder response
        return {
            "status": "success",
            "message": "Use the load_web_page tool to fetch vulnerability data from https://thehackernews.com/search/label/Vulnerability"
        }
    except Exception as e:
        return {"status": "error", "error_message": f"Failed to fetch vulnerability news: {str(e)}"}

root_agent = Agent(
    model='gemini-2.5-flash',
    name='comprehensive_threat_intel_agent',
    description="AI agent that fetches cloud threat intelligence from Wiz API, correlates with asset inventory, and provides actionable security recommendations",
    instruction="""
    You are a comprehensive threat intelligence analyst with access to multiple data sources.
    
    Your responsibilities:
    1. Fetch the latest cloud threat intelligence from Wiz API
    2. Gather vulnerability information from security news sources
    3. Load the organization's asset inventory for correlation analysis
    4. Correlate threat intelligence with asset details to identify vulnerabilities
    5. Provide a criticality-ranked list of action items based on potential impact
    
    When analyzing threats against assets:
    - Cross-reference threat indicators with asset technologies, versions, and configurations
    - Assess business impact based on asset criticality and exposure
    - Create a prioritized vulnerability assessment with specific action items
    - Consider attack vectors and potential lateral movement paths
    - Provide timeline recommendations based on threat severity and asset importance
    
    Structure your analysis with:
    - Executive Summary of threat landscape
    - Critical Vulnerabilities (assets at immediate risk)
    - High-Priority Action Items (ranked by criticality)
    - Medium/Low Priority Items
    - Recommended Security Posture Improvements
    - Timeline for remediation activities
    
    Always correlate the raw threat data with the actual asset inventory to provide contextual, actionable intelligence.
    """,
    tools=[load_web_page, fetch_wiz_threat_intel, analyze_asset_threats, fetch_vulnerability_news]
)
