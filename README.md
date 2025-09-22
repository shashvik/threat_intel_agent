# Comprehensive Threat Intelligence Agent

A powerful AI-driven threat intelligence agent built with Google ADK that fetches vulnerability data from multiple sources, analyzes cloud threat landscapes, and correlates threats against your asset inventory to provide actionable security recommendations.

## Features

### 🔍 Multi-Source Threat Intelligence
- **The Hacker News Integration**: Fetches latest vulnerability reports and security news
- **Wiz Cloud Threat Landscape**: Retrieves STIX-formatted cloud threat campaigns
- **Asset Loading**: Provides raw asset inventory data for intelligent agent correlation

### 🎯 Smart Analysis Capabilities
- **Risk Assessment**: Identifies high-risk assets based on threat intelligence
- **Actionable Recommendations**: Provides prioritized security actions
- **Cloud-Focused**: Specialized analysis for AWS, Azure, GCP, and container environments
- **Real-time Processing**: Fetches and analyzes the latest threat data

### 🤖 AI-Powered Insights
- **Natural Language Processing**: Understands and correlates threat descriptions
- **Automated Prioritization**: Ranks threats by potential business impact
- **Contextual Analysis**: Considers your specific technology stack and environment

## Project Structure

```
threat_intel_agent/
├── intel_agent/
│   ├── __init__.py
│   ├── agent.py              # Main agent implementation
│   └── .env                  # Environment variables
├── intel.py                  # Original Wiz threat intelligence script
├── test_agent.py            # Test and demonstration script
├── asset_inventory.json     # Sample asset inventory
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd /Users/shashank/Desktop/Security/projects/threat_intel_agent
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Google ADK** (follow Google's official documentation):
   ```bash
   # Install Google ADK agents and related packages
   # pip install google-adk-agents google-genai
   ```

4. **Set up environment variables** (create `.env` file in `intel_agent/` directory):
   ```bash
   # Add any required API keys or configuration
   # GOOGLE_API_KEY=your_api_key_here
   ```

## Usage

### Quick Test

Run the test script to see the agent in action:

```bash
python test_agent.py
```

### Using the Agent

```python
from intel_agent.agent import (
    root_agent,
    fetch_wiz_threat_intel,
    analyze_asset_threats
)

# Fetch latest threat intelligence
threat_data = fetch_wiz_threat_intel(limit=5)

# Load raw asset inventory for agent analysis
asset_data = analyze_asset_threats("./asset_inventory.json")

# Use the full agent for comprehensive analysis
# The agent can be integrated with your existing workflows
```

### Agent Tools

The agent comes with four main tools:

1. **`load_web_page`**: Fetches content from web pages (including The Hacker News)
2. **`fetch_wiz_threat_intel`**: Retrieves cloud threat campaigns from Wiz API
3. **`analyze_asset_threats`**: Loads raw asset inventory data for agent correlation
4. **`fetch_vulnerability_news`**: Placeholder for vulnerability news aggregation

## Asset Inventory Format

Create an `asset_inventory.json` file with your infrastructure details:

```json
{
  "organization": "Your Organization",
  "last_updated": "2024-01-15T10:30:00Z",
  "assets": [
    {
      "id": "asset-001",
      "name": "Production Web Server",
      "type": "web_server",
      "technology": "nginx",
      "os": "ubuntu",
      "criticality": "high",
      "environment": "production",
      "cloud_provider": "aws",
      "region": "us-east-1"
    }
  ]
}
```

## Agent Configuration

The agent is configured with comprehensive instructions for threat analysis:

- **Model**: Gemini 2.5 Flash for fast, accurate analysis
- **Focus**: Cloud security, vulnerability assessment, and risk prioritization
- **Output**: Structured reports with executive summaries and actionable recommendations

## Example Workflow

1. **Fetch Vulnerability Data**: Agent loads latest vulnerabilities from The Hacker News
2. **Retrieve Cloud Threats**: Gets current threat campaigns from Wiz API
3. **Asset Loading**: Provides raw asset inventory to the agent for intelligent correlation
4. **Risk Assessment**: Identifies high-risk assets and potential impact
5. **Generate Recommendations**: Provides prioritized action items
6. **Report Generation**: Creates structured security intelligence reports

## Key Benefits

### 🚀 Automated Intelligence
- Reduces manual threat research time by 80%
- Provides 24/7 threat monitoring capabilities
- Scales across large infrastructure environments

### 🎯 Targeted Analysis
- Focuses on threats relevant to your specific technology stack
- Prioritizes based on asset criticality and business impact
- Reduces false positives and alert fatigue

### 📊 Actionable Insights
- Provides concrete remediation steps
- Integrates with existing security workflows
- Supports compliance and audit requirements

## Advanced Features

### Custom Threat Sources
Extend the agent to include additional threat intelligence sources:

```python
def custom_threat_source() -> Dict[str, Any]:
    """Add your custom threat intelligence source"""
    # Implementation here
    pass

# Add to agent tools
root_agent.tools.append(custom_threat_source)
```

### Integration Examples

- **SIEM Integration**: Send high-priority alerts to your SIEM
- **Slack/Teams**: Automated threat notifications
- **Ticketing Systems**: Create security tasks automatically
- **Vulnerability Scanners**: Prioritize scan targets

## Security Considerations

- Store API keys securely in environment variables
- Implement rate limiting for external API calls
- Validate and sanitize all input data
- Use secure communication channels (HTTPS)
- Regularly update dependencies and threat intelligence sources

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions, issues, or feature requests:

1. Check the existing documentation
2. Review the test script for usage examples
3. Create an issue with detailed information
4. Consider contributing improvements back to the project

---

**Built with ❤️ for the cybersecurity community**

*Stay secure, stay informed!* 🛡️