#!/usr/bin/env python3

import requests
import json
from datetime import datetime
from typing import List, Dict, Any

def fetch_wiz_threat_data() -> Dict[str, Any]:
    """
    Fetch STIX threat data from Wiz API
    """
    url = "https://www.wiz.io/api/feed/cloud-threat-landscape/stix.json"
    
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return {}

def extract_latest_campaigns(stix_data: Dict[str, Any], limit: int = 5) -> List[Dict[str, Any]]:
    """
    Extract and sort campaign objects by creation date
    """
    if not stix_data or 'objects' not in stix_data:
        return []
    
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
    
    return campaigns[:limit]

def print_campaign_summary(campaigns: List[Dict[str, Any]]) -> None:
    """
    Print formatted summary of campaigns
    """
    if not campaigns:
        print("No campaigns found.")
        return
    
    print(f"\n=== Latest {len(campaigns)} Cloud Threat Campaigns ===\n")
    
    for i, campaign in enumerate(campaigns, 1):
        print(f"[{i}] {campaign.get('name', 'Unknown Campaign')}")
        print(f"    Date: {campaign.get('created', 'Unknown')}")
        print(f"    Objective: {campaign.get('objective', 'Not specified')}")
        print(f"    Description: {campaign.get('description', 'No description')[:150]}...")
        
        # Print external references if available
        ext_refs = campaign.get('external_references', [])
        if ext_refs:
            print(f"    Source: {ext_refs[0].get('url', 'No URL')}")
        
        print("-" * 80)

def print_full_campaign_details(campaigns: List[Dict[str, Any]]) -> None:
    """
    Print full JSON details of campaigns
    """
    print("\n=== Full Campaign Details (JSON) ===\n")
    
    for i, campaign in enumerate(campaigns, 1):
        print(f"Campaign {i}:")
        print(json.dumps(campaign, indent=2, default=str))
        print("\n" + "="*80 + "\n")

def main():
    """
    Main function to fetch and display latest threat campaigns
    """
    print("Fetching latest cloud threat landscape data from Wiz...")
    
    # Fetch data from Wiz API
    stix_data = fetch_wiz_threat_data()
    
    if not stix_data:
        print("Failed to fetch data. Exiting.")
        return
    
    # Extract latest 5 campaigns
    latest_campaigns = extract_latest_campaigns(stix_data, limit=5)
    
    if not latest_campaigns:
        print("No campaign data found.")
        return
    
    # Print summary
    print_campaign_summary(latest_campaigns)
    
    # Ask user if they want full JSON details
    while True:
        choice = input("\nWould you like to see full JSON details? (y/n): ").lower().strip()
        if choice in ['y', 'yes']:
            print_full_campaign_details(latest_campaigns)
            break
        elif choice in ['n', 'no']:
            break
        else:
            print("Please enter 'y' or 'n'")

if __name__ == "__main__":
    main()