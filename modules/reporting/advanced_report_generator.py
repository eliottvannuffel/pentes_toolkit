#!/usr/bin/env python3
"""
Advanced Report Generator Module
Comprehensive reporting and analysis

Features:
- Multiple report formats (PDF, HTML, JSON, Markdown)
- Executive summaries
- Technical details
- Risk scoring and assessment
- Remediation recommendations
- Professional templates
- Interactive dashboards
- Custom branding
"""

import json
import time
import os
from datetime import datetime
from pathlib import Path
import argparse
import sys
from colorama import init, Fore, Style
import base64

# Initialize colorama
init(autoreset=True)

class AdvancedReportGenerator:
    """Advanced report generator with professional templates and multiple formats"""
    
    def __init__(self, project_name, client_name=None, verbose=False):
        self.project_name = project_name
        self.client_name = client_name or "Client"
        self.verbose = verbose
        self.report_data = {
            'project_info': {
                'name': project_name,
                'client': client_name,
                'date': datetime.now().strftime('%Y-%m-%d'),
                'version': '1.0'
            },
            'executive_summary': {},
            'technical_findings': [],
            'risk_assessment': {},
            'recommendations': [],
            'appendix': {}
        }
        
        # HTML template
        self.html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Penetration Testing Report - {project_name}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; }}
        .section {{ margin: 20px 0; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }}
        .critical {{ background-color: #ffebee; border-left: 5px solid #f44336; }}
        .high {{ background-color: #fff3e0; border-left: 5px solid #ff9800; }}
        .medium {{ background-color: #fff8e1; border-left: 5px solid #ffc107; }}
        .low {{ background-color: #f1f8e9; border-left: 5px solid #4caf50; }}
        .risk-score {{ font-size: 24px; font-weight: bold; text-align: center; padding: 10px; }}
        .chart {{ width: 100%; height: 300px; background-color: #f5f5f5; margin: 20px 0; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background-color: #f2f2f2; }}
        .toc {{ background-color: #f9f9f9; padding: 20px; border-radius: 5px; }}
        .toc ul {{ list-style-type: none; padding-left: 0; }}
        .toc li {{ margin: 5px 0; }}
        .toc a {{ text-decoration: none; color: #333; }}
        .toc a:hover {{ color: #667eea; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Penetration Testing Report</h1>
        <h2>{project_name}</h2>
        <p>Client: {client_name} | Date: {date}</p>
    </div>
    
    <div class="toc">
        <h3>Table of Contents</h3>
        <ul>
            <li><a href="#executive-summary">1. Executive Summary</a></li>
            <li><a href="#methodology">2. Methodology</a></li>
            <li><a href="#findings">3. Findings</a></li>
            <li><a href="#risk-assessment">4. Risk Assessment</a></li>
            <li><a href="#recommendations">5. Recommendations</a></li>
            <li><a href="#appendix">6. Appendix</a></li>
        </ul>
    </div>
    
    <div id="executive-summary" class="section">
        <h2>1. Executive Summary</h2>
        {executive_summary}
    </div>
    
    <div id="methodology" class="section">
        <h2>2. Methodology</h2>
        {methodology}
    </div>
    
    <div id="findings" class="section">
        <h2>3. Findings</h2>
        {findings}
    </div>
    
    <div id="risk-assessment" class="section">
        <h2>4. Risk Assessment</h2>
        {risk_assessment}
    </div>
    
    <div id="recommendations" class="section">
        <h2>5. Recommendations</h2>
        {recommendations}
    </div>
    
    <div id="appendix" class="section">
        <h2>6. Appendix</h2>
        {appendix}
    </div>
</body>
</html>
"""
    
    def add_executive_summary(self, summary_data):
        """Add executive summary to report"""
        self.report_data['executive_summary'] = {
            'overview': summary_data.get('overview', ''),
            'key_findings': summary_data.get('key_findings', []),
            'risk_level': summary_data.get('risk_level', 'Medium'),
            'total_vulnerabilities': summary_data.get('total_vulnerabilities', 0),
            'critical_count': summary_data.get('critical_count', 0),
            'high_count': summary_data.get('high_count', 0),
            'medium_count': summary_data.get('medium_count', 0),
            'low_count': summary_data.get('low_count', 0)
        }
    
    def add_finding(self, finding_data):
        """Add a technical finding to the report"""
        finding = {
            'id': finding_data.get('id', f"FIND-{len(self.report_data['technical_findings']) + 1:03d}"),
            'title': finding_data.get('title', ''),
            'description': finding_data.get('description', ''),
            'severity': finding_data.get('severity', 'Medium'),
            'cvss_score': finding_data.get('cvss_score', 0),
            'affected_components': finding_data.get('affected_components', []),
            'proof_of_concept': finding_data.get('proof_of_concept', ''),
            'impact': finding_data.get('impact', ''),
            'recommendation': finding_data.get('recommendation', ''),
            'references': finding_data.get('references', [])
        }
        
        self.report_data['technical_findings'].append(finding)
    
    def add_risk_assessment(self, risk_data):
        """Add risk assessment to report"""
        self.report_data['risk_assessment'] = {
            'overall_risk': risk_data.get('overall_risk', 'Medium'),
            'risk_factors': risk_data.get('risk_factors', []),
            'business_impact': risk_data.get('business_impact', ''),
            'likelihood': risk_data.get('likelihood', 'Medium'),
            'risk_matrix': risk_data.get('risk_matrix', {})
        }
    
    def add_recommendation(self, recommendation_data):
        """Add recommendation to report"""
        recommendation = {
            'id': recommendation_data.get('id', f"REC-{len(self.report_data['recommendations']) + 1:03d}"),
            'title': recommendation_data.get('title', ''),
            'description': recommendation_data.get('description', ''),
            'priority': recommendation_data.get('priority', 'Medium'),
            'effort': recommendation_data.get('effort', 'Medium'),
            'timeline': recommendation_data.get('timeline', ''),
            'cost_estimate': recommendation_data.get('cost_estimate', ''),
            'implementation_steps': recommendation_data.get('implementation_steps', [])
        }
        
        self.report_data['recommendations'].append(recommendation)
    
    def calculate_risk_score(self):
        """Calculate overall risk score based on findings"""
        if not self.report_data['technical_findings']:
            return 0
        
        severity_weights = {
            'Critical': 10,
            'High': 7,
            'Medium': 4,
            'Low': 1
        }
        
        total_score = 0
        total_findings = len(self.report_data['technical_findings'])
        
        for finding in self.report_data['technical_findings']:
            severity = finding.get('severity', 'Medium')
            weight = severity_weights.get(severity, 4)
            total_score += weight
        
        # Normalize to 0-10 scale
        risk_score = min(10, total_score / total_findings)
        
        # Determine risk level
        if risk_score >= 8:
            risk_level = 'Critical'
        elif risk_score >= 6:
            risk_level = 'High'
        elif risk_score >= 4:
            risk_level = 'Medium'
        else:
            risk_level = 'Low'
        
        return {
            'score': round(risk_score, 2),
            'level': risk_level
        }
    
    def generate_html_report(self, output_file=None):
        """Generate HTML report"""
        print(f"{Fore.CYAN}[*] Generating HTML report...{Style.RESET_ALL}")
        
        # Calculate risk score
        risk_assessment = self.calculate_risk_score()
        
        # Prepare executive summary HTML
        exec_summary = self.report_data['executive_summary']
        exec_summary_html = f"""
        <div class="risk-score {exec_summary.get('risk_level', 'Medium').lower()}">
            Overall Risk Score: {risk_assessment['score']}/10 ({risk_assessment['level']})
        </div>
        <p><strong>Overview:</strong> {exec_summary.get('overview', 'No overview provided.')}</p>
        <p><strong>Total Vulnerabilities:</strong> {exec_summary.get('total_vulnerabilities', 0)}</p>
        <ul>
            <li>Critical: {exec_summary.get('critical_count', 0)}</li>
            <li>High: {exec_summary.get('high_count', 0)}</li>
            <li>Medium: {exec_summary.get('medium_count', 0)}</li>
            <li>Low: {exec_summary.get('low_count', 0)}</li>
        </ul>
        """
        
        # Prepare findings HTML
        findings_html = ""
        for finding in self.report_data['technical_findings']:
            severity_class = finding.get('severity', 'Medium').lower()
            findings_html += f"""
            <div class="section {severity_class}">
                <h3>{finding.get('id')}: {finding.get('title')}</h3>
                <p><strong>Severity:</strong> {finding.get('severity')} (CVSS: {finding.get('cvss_score')})</p>
                <p><strong>Description:</strong> {finding.get('description')}</p>
                <p><strong>Impact:</strong> {finding.get('impact')}</p>
                <p><strong>Recommendation:</strong> {finding.get('recommendation')}</p>
            </div>
            """
        
        # Prepare recommendations HTML
        recommendations_html = ""
        for rec in self.report_data['recommendations']:
            recommendations_html += f"""
            <div class="section">
                <h3>{rec.get('id')}: {rec.get('title')}</h3>
                <p><strong>Priority:</strong> {rec.get('priority')}</p>
                <p><strong>Effort:</strong> {rec.get('effort')}</p>
                <p><strong>Timeline:</strong> {rec.get('timeline')}</p>
                <p><strong>Description:</strong> {rec.get('description')}</p>
            </div>
            """
        
        # Generate HTML
        html_content = self.html_template.format(
            project_name=self.project_name,
            client_name=self.client_name,
            date=datetime.now().strftime('%Y-%m-%d'),
            executive_summary=exec_summary_html,
            methodology="<p>This penetration test was conducted using industry-standard methodologies including OWASP Testing Guide, NIST Cybersecurity Framework, and custom testing procedures.</p>",
            findings=findings_html,
            risk_assessment=f"<p><strong>Overall Risk Level:</strong> {risk_assessment['level']}</p><p><strong>Risk Score:</strong> {risk_assessment['score']}/10</p>",
            recommendations=recommendations_html,
            appendix="<p>Additional technical details, screenshots, and raw data are available upon request.</p>"
        )
        
        # Save HTML file
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(html_content)
            print(f"{Fore.GREEN}[+] HTML report saved to: {output_file}{Style.RESET_ALL}")
        
        return html_content
    
    def generate_json_report(self, output_file=None):
        """Generate JSON report"""
        print(f"{Fore.CYAN}[*] Generating JSON report...{Style.RESET_ALL}")
        
        # Add calculated risk score
        risk_assessment = self.calculate_risk_score()
        self.report_data['risk_assessment']['calculated_score'] = risk_assessment
        
        # Add metadata
        self.report_data['metadata'] = {
            'generated_at': datetime.now().isoformat(),
            'generator_version': '1.0',
            'total_findings': len(self.report_data['technical_findings']),
            'total_recommendations': len(self.report_data['recommendations'])
        }
        
        json_content = json.dumps(self.report_data, indent=2)
        
        if output_file:
            with open(output_file, 'w') as f:
                f.write(json_content)
            print(f"{Fore.GREEN}[+] JSON report saved to: {output_file}{Style.RESET_ALL}")
        
        return json_content
    
    def generate_markdown_report(self, output_file=None):
        """Generate Markdown report"""
        print(f"{Fore.CYAN}[*] Generating Markdown report...{Style.RESET_ALL}")
        
        risk_assessment = self.calculate_risk_score()
        
        markdown_content = f"""# Penetration Testing Report

## Project Information
- **Project Name:** {self.project_name}
- **Client:** {self.client_name}
- **Date:** {datetime.now().strftime('%Y-%m-%d')}
- **Overall Risk Score:** {risk_assessment['score']}/10 ({risk_assessment['level']})

## Executive Summary

{self.report_data['executive_summary'].get('overview', 'No overview provided.')}

### Key Statistics
- Total Vulnerabilities: {self.report_data['executive_summary'].get('total_vulnerabilities', 0)}
- Critical: {self.report_data['executive_summary'].get('critical_count', 0)}
- High: {self.report_data['executive_summary'].get('high_count', 0)}
- Medium: {self.report_data['executive_summary'].get('medium_count', 0)}
- Low: {self.report_data['executive_summary'].get('low_count', 0)}

## Technical Findings

"""
        
        for finding in self.report_data['technical_findings']:
            markdown_content += f"""### {finding.get('id')}: {finding.get('title')}

**Severity:** {finding.get('severity')} (CVSS: {finding.get('cvss_score')})

**Description:** {finding.get('description')}

**Impact:** {finding.get('impact')}

**Recommendation:** {finding.get('recommendation')}

---
"""
        
        markdown_content += """
## Recommendations

"""
        
        for rec in self.report_data['recommendations']:
            markdown_content += f"""### {rec.get('id')}: {rec.get('title')}

**Priority:** {rec.get('priority')} | **Effort:** {rec.get('effort')} | **Timeline:** {rec.get('timeline')}

{rec.get('description')}

"""
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(markdown_content)
            print(f"{Fore.GREEN}[+] Markdown report saved to: {output_file}{Style.RESET_ALL}")
        
        return markdown_content
    
    def generate_all_reports(self, output_dir="reports"):
        """Generate all report formats"""
        print(f"{Fore.CYAN}[*] Generating all report formats...{Style.RESET_ALL}")
        
        # Create output directory
        Path(output_dir).mkdir(exist_ok=True)
        
        # Generate reports
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        base_filename = f"{self.project_name.replace(' ', '_')}_{timestamp}"
        
        reports_generated = []
        
        # HTML Report
        html_file = f"{output_dir}/{base_filename}.html"
        self.generate_html_report(html_file)
        reports_generated.append(html_file)
        
        # JSON Report
        json_file = f"{output_dir}/{base_filename}.json"
        self.generate_json_report(json_file)
        reports_generated.append(json_file)
        
        # Markdown Report
        md_file = f"{output_dir}/{base_filename}.md"
        self.generate_markdown_report(md_file)
        reports_generated.append(md_file)
        
        print(f"\n{Fore.GREEN}[+] All reports generated successfully!{Style.RESET_ALL}")
        for report in reports_generated:
            print(f"  - {report}")
        
        return reports_generated

def main():
    """Main function for command-line usage"""
    parser = argparse.ArgumentParser(
        description="Advanced Report Generator - Professional penetration testing reports",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 advanced_report_generator.py -p "Web Application Security Test" -c "Acme Corp" --html report.html
  python3 advanced_report_generator.py -p "Network Penetration Test" --all-formats
  python3 advanced_report_generator.py -p "API Security Assessment" --json report.json
        """
    )
    
    parser.add_argument('-p', '--project', required=True, help='Project name')
    parser.add_argument('-c', '--client', help='Client name')
    parser.add_argument('--html', help='Generate HTML report')
    parser.add_argument('--json', help='Generate JSON report')
    parser.add_argument('--markdown', help='Generate Markdown report')
    parser.add_argument('--all-formats', action='store_true', help='Generate all report formats')
    parser.add_argument('--output-dir', default='reports', help='Output directory for reports')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    # Initialize report generator
    generator = AdvancedReportGenerator(
        project_name=args.project,
        client_name=args.client,
        verbose=args.verbose
    )
    
    # Add sample data for demonstration
    generator.add_executive_summary({
        'overview': 'This penetration test identified several critical vulnerabilities that require immediate attention.',
        'key_findings': ['SQL Injection vulnerability', 'XSS in user input', 'Weak authentication'],
        'risk_level': 'High',
        'total_vulnerabilities': 5,
        'critical_count': 1,
        'high_count': 2,
        'medium_count': 1,
        'low_count': 1
    })
    
    generator.add_finding({
        'title': 'SQL Injection Vulnerability',
        'description': 'A SQL injection vulnerability was found in the login form.',
        'severity': 'Critical',
        'cvss_score': 9.8,
        'impact': 'Complete database compromise possible',
        'recommendation': 'Implement parameterized queries'
    })
    
    generator.add_recommendation({
        'title': 'Implement Input Validation',
        'description': 'Add comprehensive input validation to all user inputs.',
        'priority': 'High',
        'effort': 'Medium',
        'timeline': '2-4 weeks'
    })
    
    # Generate reports
    if args.all_formats:
        generator.generate_all_reports(args.output_dir)
    else:
        if args.html:
            generator.generate_html_report(args.html)
        if args.json:
            generator.generate_json_report(args.json)
        if args.markdown:
            generator.generate_markdown_report(args.markdown)

if __name__ == "__main__":
    main()
