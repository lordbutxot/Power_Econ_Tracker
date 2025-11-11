# Quick Start Guide

## Installation

```bash
git clone https://github.com/lordbutxot/Power_Econ_Tracker.git
cd Power_Econ_Tracker
```

## Basic Usage

1. **Try the examples first:**
   ```bash
   python power_econ_tracker.py example_game_data.json
   python power_econ_tracker.py critical_scenario.json
   ```

2. **Create your own data file:**
   - Copy `example_game_data.json` as a template
   - Update the values with your game statistics
   - Run the analyzer on your file

## Understanding the Output

### Status Indicators
- **OPTIMAL** 🟢 - Everything is running smoothly
- **WARNING** 🟡 - Attention needed, not critical yet
- **CRITICAL** 🔴 - Immediate action required!

### Key Metrics

**Power Metrics:**
- `Balance` - Difference between generation and consumption (should be positive)
- `Efficiency` - How well you're using your capacity (higher is better)
- `Utilization` - How much of your generation is being used

**Economy Metrics:**
- `Net Income` - Resources gained per turn (should be positive)
- `Total Resources` - Your current stockpile

**Growth Metrics:**
- `Growth Rate` - Population increase/decrease per turn
- `Projected Population` - Expected population next turn

**Military Metrics:**
- `Total Power` - Your military strength
- `Maintenance Cost` - Resources spent per turn on military

### Critical Issues Section
Lists problems that need immediate attention, such as:
- Power deficits (consuming more than generating)
- Negative economy (losing resources each turn)
- Negative growth (population declining)

### Recommendations Section
Provides strategic advice based on your current situation.

## Tips

1. **Regular Monitoring**: Run the analyzer periodically to track trends
2. **Save Historical Data**: Keep dated JSON files to compare progress
3. **Focus on Critical Issues First**: Address red flags before optimizing
4. **Balance Military Costs**: Ensure your economy can support your army

## Example Workflow

```bash
# 1. Export your game data to a JSON file (manually or via game API)
# 2. Run the analyzer
python power_econ_tracker.py my_game_data.json

# 3. Review the output
# 4. Make strategic decisions in your game
# 5. Repeat!
```

## Need Help?

Check the main [README.md](README.md) for detailed documentation or open an issue on GitHub.
