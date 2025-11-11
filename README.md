# Power Economy Tracker

A Python tool for analyzing game statistics and displaying critical information for power-based browser games.

## Overview

Power Economy Tracker analyzes your game statistics (DSTs - Data Statistics) and provides comprehensive insights into:
- **Power Metrics**: Generation, consumption, efficiency, and balance
- **Economy Metrics**: Resources, production, consumption, and net income
- **Growth Metrics**: Population, growth rate, and expansion potential
- **Military Metrics**: Unit counts, total power, and maintenance costs

The tool identifies critical issues and provides strategic recommendations to optimize your gameplay.

## Installation

No installation required! Just Python 3.6+ needed.

```bash
git clone https://github.com/lordbutxot/Power_Econ_Tracker.git
cd Power_Econ_Tracker
```

## Usage

Run the analyzer with a JSON data file:

```bash
python power_econ_tracker.py <data_file.json>
```

### Example

```bash
python power_econ_tracker.py example_game_data.json
```

## Data Format

Create a JSON file with your game statistics:

```json
{
  "power": {
    "generation": 1000,
    "consumption": 800,
    "capacity": 1200
  },
  "economy": {
    "resources": {
      "gold": 5000,
      "food": 3000,
      "materials": 2000
    },
    "production": {
      "gold": 150,
      "food": 200,
      "materials": 100
    },
    "consumption": {
      "gold": 50,
      "food": 180,
      "materials": 80
    }
  },
  "growth": {
    "population": 10000,
    "growth_rate": 5.5,
    "expansion_points": 3
  },
  "military": {
    "units": {
      "infantry": 100,
      "cavalry": 50,
      "archers": 75
    },
    "total_power": 1500,
    "maintenance_cost": 80
  }
}
```

## Example Data Files

The repository includes two example scenarios:

1. **example_game_data.json** - A balanced, optimal scenario
2. **critical_scenario.json** - A critical scenario with multiple issues

Try them out:
```bash
python power_econ_tracker.py example_game_data.json
python power_econ_tracker.py critical_scenario.json
```

## Output

The tool generates a comprehensive report showing:

- **Power Status**: Real-time power generation vs consumption analysis
- **Economic Health**: Resource levels and production/consumption rates
- **Growth Trajectory**: Population trends and expansion potential
- **Military Strength**: Unit composition and maintenance costs
- **Critical Alerts**: Immediate issues requiring attention
- **Strategic Recommendations**: Actionable advice to improve gameplay

## Features

- ✅ Comprehensive game statistics analysis
- ✅ Critical issue identification
- ✅ Strategic recommendations
- ✅ Easy-to-read formatted output
- ✅ Support for multiple game scenarios
- ✅ JSON-based data input

## Requirements

- Python 3.6 or higher
- No external dependencies required

## License

MIT License

## Contributing

Feel free to submit issues and enhancement requests!