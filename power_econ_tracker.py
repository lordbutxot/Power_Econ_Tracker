#!/usr/bin/env python3
"""
Power Economy Tracker - Analyze game statistics for browser-based power games
"""

import json
import sys
from typing import Dict, List, Any
from datetime import datetime


class PowerEconAnalyzer:
    """Analyzer for power/economy game statistics"""
    
    def __init__(self):
        self.data = {}
        self.critical_thresholds = {
            'power_deficit': 0,  # Power < consumption
            'low_resources': 100,  # Resources below threshold
            'efficiency_low': 0.5,  # Efficiency below 50%
            'growth_negative': 0,  # Negative growth rate
        }
    
    def load_data(self, data_source):
        """Load game data from various sources"""
        if isinstance(data_source, dict):
            self.data = data_source
        elif isinstance(data_source, str):
            try:
                with open(data_source, 'r') as f:
                    self.data = json.load(f)
            except FileNotFoundError:
                print(f"Error: File '{data_source}' not found")
                sys.exit(1)
            except json.JSONDecodeError:
                print(f"Error: Invalid JSON in '{data_source}'")
                sys.exit(1)
        else:
            print("Error: Invalid data source")
            sys.exit(1)
    
    def analyze_power_metrics(self) -> Dict[str, Any]:
        """Analyze power generation and consumption metrics"""
        power_data = self.data.get('power', {})
        
        generation = power_data.get('generation', 0)
        consumption = power_data.get('consumption', 0)
        capacity = power_data.get('capacity', 0)
        
        balance = generation - consumption
        efficiency = (generation / capacity * 100) if capacity > 0 else 0
        utilization = (consumption / generation * 100) if generation > 0 else 0
        
        return {
            'generation': generation,
            'consumption': consumption,
            'capacity': capacity,
            'balance': balance,
            'efficiency': round(efficiency, 2),
            'utilization': round(utilization, 2),
            'status': 'CRITICAL' if balance < 0 else 'OPTIMAL' if balance > generation * 0.2 else 'WARNING'
        }
    
    def analyze_economy_metrics(self) -> Dict[str, Any]:
        """Analyze economic metrics"""
        economy_data = self.data.get('economy', {})
        
        resources = economy_data.get('resources', {})
        production = economy_data.get('production', {})
        consumption = economy_data.get('consumption', {})
        
        total_resources = sum(resources.values()) if resources else 0
        total_production = sum(production.values()) if production else 0
        total_consumption = sum(consumption.values()) if consumption else 0
        
        net_income = total_production - total_consumption
        
        return {
            'total_resources': total_resources,
            'total_production': total_production,
            'total_consumption': total_consumption,
            'net_income': net_income,
            'resource_breakdown': resources,
            'status': 'CRITICAL' if net_income < 0 else 'OPTIMAL' if net_income > total_production * 0.2 else 'WARNING'
        }
    
    def analyze_growth_metrics(self) -> Dict[str, Any]:
        """Analyze growth and expansion metrics"""
        growth_data = self.data.get('growth', {})
        
        population = growth_data.get('population', 0)
        growth_rate = growth_data.get('growth_rate', 0)
        expansion_points = growth_data.get('expansion_points', 0)
        
        projected_population = population * (1 + growth_rate / 100)
        
        return {
            'current_population': population,
            'growth_rate': growth_rate,
            'expansion_points': expansion_points,
            'projected_population': round(projected_population, 0),
            'status': 'CRITICAL' if growth_rate < 0 else 'OPTIMAL' if growth_rate > 5 else 'WARNING'
        }
    
    def analyze_military_metrics(self) -> Dict[str, Any]:
        """Analyze military power metrics"""
        military_data = self.data.get('military', {})
        
        units = military_data.get('units', {})
        total_power = military_data.get('total_power', 0)
        maintenance_cost = military_data.get('maintenance_cost', 0)
        
        total_units = sum(units.values()) if units else 0
        power_per_unit = (total_power / total_units) if total_units > 0 else 0
        
        return {
            'total_units': total_units,
            'total_power': total_power,
            'maintenance_cost': maintenance_cost,
            'power_per_unit': round(power_per_unit, 2),
            'unit_breakdown': units,
            'status': 'OPTIMAL' if total_power > 1000 else 'WARNING' if total_power > 500 else 'CRITICAL'
        }
    
    def identify_critical_issues(self, power_metrics, economy_metrics, growth_metrics, military_metrics) -> List[str]:
        """Identify critical issues requiring immediate attention"""
        issues = []
        
        # Power issues
        if power_metrics['balance'] < 0:
            issues.append(f"⚠️  CRITICAL: Power deficit of {abs(power_metrics['balance'])} units!")
        elif power_metrics['efficiency'] < 50:
            issues.append(f"⚠️  WARNING: Low power efficiency at {power_metrics['efficiency']}%")
        
        # Economy issues
        if economy_metrics['net_income'] < 0:
            issues.append(f"⚠️  CRITICAL: Negative economy! Losing {abs(economy_metrics['net_income'])} resources/turn")
        
        # Growth issues
        if growth_metrics['growth_rate'] < 0:
            issues.append(f"⚠️  CRITICAL: Negative growth rate at {growth_metrics['growth_rate']}%")
        
        # Military issues
        if military_metrics['maintenance_cost'] > economy_metrics['net_income']:
            issues.append(f"⚠️  WARNING: Military maintenance exceeds economic output!")
        
        if not issues:
            issues.append("✓ No critical issues detected")
        
        return issues
    
    def generate_recommendations(self, power_metrics, economy_metrics, growth_metrics, military_metrics) -> List[str]:
        """Generate strategic recommendations"""
        recommendations = []
        
        # Power recommendations
        if power_metrics['balance'] < power_metrics['generation'] * 0.1:
            recommendations.append("• Build more power generators to increase capacity")
        
        # Economy recommendations
        if economy_metrics['net_income'] < economy_metrics['total_production'] * 0.2:
            recommendations.append("• Optimize resource production or reduce consumption")
        
        # Growth recommendations
        if growth_metrics['growth_rate'] < 5 and growth_metrics['expansion_points'] > 0:
            recommendations.append("• Use expansion points to increase growth rate")
        
        # Military recommendations
        if military_metrics['total_power'] < 1000:
            recommendations.append("• Consider expanding military for better defense")
        
        if not recommendations:
            recommendations.append("• Continue current strategy, all metrics are optimal")
        
        return recommendations
    
    def display_results(self):
        """Display comprehensive analysis results"""
        print("=" * 80)
        print("POWER ECONOMY TRACKER - ANALYSIS REPORT".center(80))
        print("=" * 80)
        print(f"Analysis Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 80)
        
        # Analyze all metrics
        power_metrics = self.analyze_power_metrics()
        economy_metrics = self.analyze_economy_metrics()
        growth_metrics = self.analyze_growth_metrics()
        military_metrics = self.analyze_military_metrics()
        
        # Display Power Metrics
        print("\n📊 POWER METRICS")
        print("-" * 80)
        print(f"Generation:     {power_metrics['generation']:>10} units  |  Status: {power_metrics['status']}")
        print(f"Consumption:    {power_metrics['consumption']:>10} units")
        print(f"Capacity:       {power_metrics['capacity']:>10} units")
        print(f"Balance:        {power_metrics['balance']:>10} units")
        print(f"Efficiency:     {power_metrics['efficiency']:>10.2f}%")
        print(f"Utilization:    {power_metrics['utilization']:>10.2f}%")
        
        # Display Economy Metrics
        print("\n💰 ECONOMY METRICS")
        print("-" * 80)
        print(f"Total Resources:    {economy_metrics['total_resources']:>10}  |  Status: {economy_metrics['status']}")
        print(f"Production:         {economy_metrics['total_production']:>10}/turn")
        print(f"Consumption:        {economy_metrics['total_consumption']:>10}/turn")
        print(f"Net Income:         {economy_metrics['net_income']:>10}/turn")
        if economy_metrics['resource_breakdown']:
            print("\nResource Breakdown:")
            for resource, amount in economy_metrics['resource_breakdown'].items():
                print(f"  - {resource.capitalize()}: {amount}")
        
        # Display Growth Metrics
        print("\n📈 GROWTH METRICS")
        print("-" * 80)
        print(f"Population:         {growth_metrics['current_population']:>10}  |  Status: {growth_metrics['status']}")
        print(f"Growth Rate:        {growth_metrics['growth_rate']:>10.2f}%")
        print(f"Expansion Points:   {growth_metrics['expansion_points']:>10}")
        print(f"Projected Pop:      {growth_metrics['projected_population']:>10}")
        
        # Display Military Metrics
        print("\n⚔️  MILITARY METRICS")
        print("-" * 80)
        print(f"Total Units:        {military_metrics['total_units']:>10}  |  Status: {military_metrics['status']}")
        print(f"Total Power:        {military_metrics['total_power']:>10}")
        print(f"Maintenance Cost:   {military_metrics['maintenance_cost']:>10}/turn")
        print(f"Power per Unit:     {military_metrics['power_per_unit']:>10.2f}")
        if military_metrics['unit_breakdown']:
            print("\nUnit Breakdown:")
            for unit_type, count in military_metrics['unit_breakdown'].items():
                print(f"  - {unit_type.capitalize()}: {count}")
        
        # Display Critical Issues
        print("\n🚨 CRITICAL ISSUES")
        print("-" * 80)
        issues = self.identify_critical_issues(power_metrics, economy_metrics, growth_metrics, military_metrics)
        for issue in issues:
            print(issue)
        
        # Display Recommendations
        print("\n💡 RECOMMENDATIONS")
        print("-" * 80)
        recommendations = self.generate_recommendations(power_metrics, economy_metrics, growth_metrics, military_metrics)
        for rec in recommendations:
            print(rec)
        
        print("\n" + "=" * 80)


def main():
    """Main entry point"""
    print("Power Economy Tracker v1.0")
    print("-" * 80)
    
    if len(sys.argv) < 2:
        print("\nUsage: python power_econ_tracker.py <data_file.json>")
        print("\nExample data file format:")
        print(json.dumps({
            "power": {
                "generation": 1000,
                "consumption": 800,
                "capacity": 1200
            },
            "economy": {
                "resources": {"gold": 5000, "food": 3000, "materials": 2000},
                "production": {"gold": 150, "food": 200, "materials": 100},
                "consumption": {"gold": 50, "food": 180, "materials": 80}
            },
            "growth": {
                "population": 10000,
                "growth_rate": 5.5,
                "expansion_points": 3
            },
            "military": {
                "units": {"infantry": 100, "cavalry": 50, "archers": 75},
                "total_power": 1500,
                "maintenance_cost": 80
            }
        }, indent=2))
        sys.exit(1)
    
    data_file = sys.argv[1]
    
    analyzer = PowerEconAnalyzer()
    analyzer.load_data(data_file)
    analyzer.display_results()


if __name__ == "__main__":
    main()
