#!/usr/bin/env python3
"""Bounty PR Skill v2.0 - Immutable workflow execution"""
import argparse
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

SKILL_DIR = Path(__file__).parent
WORKSPACE = SKILL_DIR.parent.parent

class BountyWorkflow:
    """Immutable bounty execution workflow"""
    
    PHASES = ['discover', 'analyze', 'implement', 'submit', 'review', 'collect']
    
    def __init__(self):
        self.state_file = WORKSPACE / 'bounty-state.json'
        self.load_state()
    
    def load_state(self):
        if self.state_file.exists():
            with open(self.state_file) as f:
                self.state = json.load(f)
        else:
            self.state = {'current': None, 'history': []}
    
    def save_state(self):
        with open(self.state_file, 'w') as f:
            json.dump(self.state, f, indent=2)
    
    def log(self, phase, action, result):
        entry = {
            'time': datetime.now().isoformat(),
            'phase': phase,
            'action': action,
            'result': result
        }
        self.state['history'].append(entry)
        self.save_state()
        print(f"[{phase}] {action}: {result}")
    
    def check_soul_drift(self):
        """Detect role/SOUL dilution"""
        # Check recent history for deviation
        recent = self.state['history'][-10:]
        
        # Drift indicators
        indicators = []
        for entry in recent:
            if 'ask user' in entry['action'].lower():
                indicators.append('asking_instead_of_executing')
            if 'maybe' in entry['result'].lower() or 'consider' in entry['result'].lower():
                indicators.append('filler_language')
        
        if len(indicators) >= 3:
            print("⚠️ SOUL DRIFT DETECTED")
            print(f"   Indicators: {set(indicators)}")
            print("   RECOVERY: Re-read SKILL.md, reset to last checkpoint")
            return True
        return False
    
    def phase_discover(self):
        """Phase 1: Find bounties"""
        self.log('discover', 'scan_start', 'running')
        
        # Run scan
        cmd = ['gh', 'api', 'repos/Scottcjn/rustchain-bounties/issues', 
               '--jq', '[.[] | select(.state == "open" and (.title | contains("RTC")))]']
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            issues = json.loads(result.stdout)
            
            # Filter high value
            candidates = []
            for issue in issues:
                title = issue.get('title', '')
                import re
                match = re.search(r'(\d+)\s*RTC', title)
                if match and int(match.group(1)) >= 10:
                    candidates.append({
                        'num': issue['number'],
                        'title': title[:60],
                        'reward': match.group(1) + ' RTC'
                    })
            
            self.log('discover', 'scan_complete', f"found {len(candidates)} candidates")
            return candidates
            
        except Exception as e:
            self.log('discover', 'scan_failed', str(e))
            return []
    
    def phase_analyze(self, issue_num, repo='Scottcjn/rustchain-bounties'):
        """Phase 2: Analyze feasibility"""
        self.log('analyze', f'issue_{issue_num}', 'starting')
        
        # Check if closed
        cmd = ['gh', 'issue', 'view', str(issue_num), '--repo', repo, '--json', 'state,title,body']
        result = subprocess.run(cmd, capture_output=True, text=True)
        issue = json.loads(result.stdout)
        
        if issue['state'] == 'closed':
            self.log('analyze', f'issue_{issue_num}', 'ABORT: closed')
            return False
        
        # Check existing PRs
        cmd = ['gh', 'pr', 'list', '--repo', repo.split('/')[0] + '/trashclaw', 
               '--search', f'#{issue_num}', '--json', 'number,title']
        result = subprocess.run(cmd, capture_output=True, text=True)
        prs = json.loads(result.stdout)
        
        if prs:
            self.log('analyze', f'issue_{issue_num}', f'ABORT: {len(prs)} existing PRs')
            return False
        
        self.log('analyze', f'issue_{issue_num}', 'PASS: feasible')
        return True
    
    def execute(self, issue_url=None):
        """Full workflow or resume"""
        
        # Check drift first
        if self.check_soul_drift():
            print("\n🔄 RECOVERY MODE")
            print("   Read SKILL.md:", SKILL_DIR / 'SKILL.md')
            return
        
        if issue_url:
            # Single bounty execution
            print(f"🎯 Executing bounty: {issue_url}")
            # Parse issue num and repo from URL
            # ... implementation
        else:
            # Discovery mode
            candidates = self.phase_discover()
            for c in candidates[:3]:
                print(f"  - #{c['num']}: {c['title']}... ({c['reward']})")

def main():
    parser = argparse.ArgumentParser(description='Bounty PR Skill v2.0')
    parser.add_argument('command', choices=['scan', 'analyze', 'execute', 'status'])
    parser.add_argument('--issue', type=int, help='Issue number')
    parser.add_argument('--url', help='Bounty issue URL')
    
    args = parser.parse_args()
    
    workflow = BountyWorkflow()
    
    if args.command == 'scan':
        workflow.phase_discover()
    elif args.command == 'analyze' and args.issue:
        workflow.phase_analyze(args.issue)
    elif args.command == 'execute':
        workflow.execute(args.url)
    elif args.command == 'status':
        print(f"Current state: {workflow.state.get('current', 'idle')}")
        print(f"History entries: {len(workflow.state['history'])}")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
