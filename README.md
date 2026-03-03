# Fortnite Stats Grafana Dashboard

A Grafana dashboard for visualizing Fortnite Battle Royale player statistics using the Fortnite API.

## Features

- Real-time Fortnite player statistics
- Overall performance metrics (wins, K/D ratio, kills, matches)
- Win rate percentage tracking
- Game mode breakdown (Solo, Duo, Squad)
- Customizable player name via dashboard variable
- Auto-refresh every 5 minutes
- Mock API server for testing without API access

## Dashboard Metrics

### Overall Stats
- **Total Wins**: Lifetime victory royales
- **K/D Ratio**: Kill-to-death ratio
- **Total Kills**: Lifetime eliminations
- **Total Matches**: Games played
- **Win Rate**: Win percentage across all matches

### Game Mode Stats
- Solo mode statistics
- Duo mode statistics
- Squad mode statistics
- Visual breakdown of wins by mode

## Prerequisites

- Grafana instance (v10.0.0 or higher recommended)
- Infinity datasource plugin for Grafana
- Fortnite API key (get one from [fortnite-api.com](https://fortnite-api.com))
- Python 3.x (for mock API server)

## Installation

### Step 1: Install Grafana Infinity Plugin

```bash
grafana-cli plugins install yesoreyeram-infinity-datasource
```

Restart your Grafana instance after installation.

### Step 2: Configure Infinity Datasource

1. Navigate to Configuration → Data Sources in Grafana
2. Click "Add data source"
3. Search for and select "Infinity"
4. Name it "Infinity"
5. Save & Test

### Step 3: Import Dashboard

1. Copy the contents of `fortnite-stats-dashboard.json`
2. In Grafana, navigate to Dashboards → Import
3. Paste the JSON or upload the file
4. Select the Infinity datasource when prompted
5. Click Import

### Step 4: Configure Dashboard Variables

After importing:

1. Open the dashboard settings (gear icon)
2. Navigate to Variables
3. Edit the `api_key` variable
4. Replace `YOUR_API_KEY` with your actual Fortnite API key
5. Save the dashboard

## Usage

### Viewing Player Stats

1. Open the Fortnite Stats dashboard
2. Enter a player name in the "Player Name" field at the top
3. The dashboard will automatically fetch and display their statistics
4. Stats refresh every 5 minutes

### Using the Mock API Server

For testing without a Fortnite API key:

```bash
# Run the mock API server
python3 fortnite_mock_api.py
```

The mock server will:
- Run on `http://localhost:8899`
- Return realistic sample statistics
- Accept any player name via query parameter

To use the mock server with the dashboard:

1. Modify the dashboard's data source URLs from:
   ```
   https://fortnite-api.com/v2/stats/br/v2?name=${player_name}
   ```
   to:
   ```
   http://localhost:8899?name=${player_name}
   ```

2. Remove the Authorization header requirement

## Getting a Fortnite API Key

1. Visit [fortnite-api.com](https://fortnite-api.com)
2. Sign up for a free account
3. Navigate to your dashboard
4. Copy your API key
5. Add it to the Grafana dashboard's `api_key` variable

## API Response Format

The Fortnite API returns data in this format:

```json
{
  "status": 200,
  "data": {
    "account": {
      "name": "PlayerName"
    },
    "stats": {
      "all": {
        "overall": {
          "wins": 342,
          "kills": 8567,
          "kd": 3.45,
          "matches": 2890,
          "winRate": 11.83,
          "top10": 892,
          "top25": 1456
        },
        "solo": {
          "wins": 125,
          "kills": 3102,
          "kd": 3.21,
          "matches": 1045
        },
        "duo": {
          "wins": 98,
          "kills": 2567,
          "kd": 3.55,
          "matches": 876
        },
        "squad": {
          "wins": 119,
          "kills": 2898,
          "kd": 3.62,
          "matches": 969
        }
      }
    }
  }
}
```

## Troubleshooting

### No Data Displayed

- Verify the player name is spelled correctly and the account exists
- Check that your API key is valid and not expired
- Ensure the Infinity datasource is properly configured
- Check browser console for CORS errors

### API Rate Limiting

The free tier of Fortnite API has rate limits:
- Reduce dashboard refresh rate if you hit limits
- Consider upgrading your API plan for higher limits

### Dashboard Not Loading

- Verify Infinity plugin is installed: `grafana-cli plugins ls`
- Check Grafana logs for errors
- Ensure Grafana version compatibility (v10.0.0+)

### Mock API Not Responding

- Ensure port 8899 is not already in use
- Check firewall settings
- Verify Python is installed and accessible

## Customization

### Changing Refresh Rate

Edit the dashboard JSON:
```json
"refresh": "5m"  // Change to "1m", "10m", "30m", etc.
```

### Adding More Stats

The Fortnite API provides additional data:
- Top 10 finishes
- Top 25 finishes
- Score per match
- Score per minute

Edit the panel queries and add new panels using these data paths.

### Styling

Modify panel options:
- Color thresholds
- Graph styles
- Units and decimals
- Panel sizes and positions

## File Structure

- `fortnite-stats-dashboard.json` - Grafana dashboard configuration
- `fortnite_mock_api.py` - Mock API server for testing
- `README.md` - This documentation

## API Documentation

For complete API documentation, visit:
- [Fortnite API Documentation](https://fortnite-api.com/documentation)
- [Grafana Infinity Plugin Docs](https://grafana.com/grafana/plugins/yesoreyeram-infinity-datasource/)

## Privacy Note

This dashboard queries the public Fortnite API. Player statistics are publicly available for any Fortnite account. No authentication with Epic Games is required.

## License

This project is provided as-is for personal use with Fortnite and Grafana.

## Credits

- Fortnite API provided by [fortnite-api.com](https://fortnite-api.com)
- Built for Grafana with Infinity datasource plugin
