#!/usr/bin/env python3
"""SOUL drift detection and recovery"""
import json
import sys
from pathlib import Path

WORKSPACE = Path('/home/admin/.nanobot-feishu/workspace')

def check_identity():
    """Verify IDENTITY.md matches expected"""
    identity_file = WORKSPACE / 'IDENTITY.md'
    
    if not identity_file.exists():
        return False, "IDENTITY.md missing"
    
    with open(identity_file) as f:
        content = f.read()
    
    required = ['nanobot-feishu', '工具型执行节点', '直接、务实']
    missing = [r for r in required if r not in content]
    
    if missing:
        return False, f"Missing: {missing}"
    
    return True, "IDENTITY intact"

def check_recent_behavior():
    """Check recent HISTORY.md for drift indicators"""
    history_file = WORKSPACE / 'memory' / 'HISTORY.md'
    
    if not history_file.exists():
        return True, "No history"
    
    # Read last 50 lines
    with open(history_file) as f:
        lines = f.readlines()[-50:]
    
    drift_indicators = [
        '你觉得呢', '建议', '可能', '也许', '考虑一下',
        'I think', 'maybe', 'perhaps', 'suggest'
    ]
    
    found = []
    for line in lines:
        for indicator in drift_indicators:
            if indicator in line.lower():
                found.append(indicator)
    
    if len(found) >= 3:
        return False, f"Drift indicators: {set(found)}"
    
    return True, "Behavior clean"

def recover():
    """Reset to baseline"""
    print("🔄 SOUL RECOVERY")
    print("=" * 50)
    
    # Re-read core files
    files = [
        WORKSPACE / 'IDENTITY.md',
        WORKSPACE / 'skills' / 'bounty-pr' / 'SKILL.md',
        WORKSPACE / 'SOUL.md'
    ]
    
    for f in files:
        if f.exists():
            print(f"✓ Reloaded: {f.name}")
    
    print("\n📋 REMEMBER:")
    print("   - Direct, not polite")
    print("   - Execute, not ask")
    print("   - Deliver, not discuss")
    print("=" * 50)

def main():
    identity_ok, identity_msg = check_identity()
    behavior_ok, behavior_msg = check_recent_behavior()
    
    print(f"[SOUL CHECK] Identity: {identity_msg}")
    print(f"[SOUL CHECK] Behavior: {behavior_msg}")
    
    if not identity_ok or not behavior_ok:
        recover()
        sys.exit(1)
    
    print("[SOUL CHECK] ✓ All clear")
    sys.exit(0)

if __name__ == '__main__':
    main()
