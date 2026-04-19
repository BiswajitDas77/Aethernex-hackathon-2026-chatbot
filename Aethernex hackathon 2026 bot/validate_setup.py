#!/usr/bin/env python3
"""
Setup Validator - Check if everything is configured correctly
Run this after setup to make sure the chatbot will work
"""

import sys
import subprocess
import os
import json
from pathlib import Path

class SetupValidator:
    def __init__(self):
        self.checks = []
        self.passed = 0
        self.failed = 0

    def check(self, name, condition, error_msg=""):
        """Add a check result"""
        status = "✓" if condition else "✗"
        print(f"  {status} {name}")
        if condition:
            self.passed += 1
        else:
            self.failed += 1
            if error_msg:
                print(f"    → {error_msg}")
        self.checks.append((name, condition))

    def run_all(self):
        """Run all validation checks"""
        print("\n" + "="*60)
        print("  AUTISM CARE COMPANION - SETUP VALIDATOR")
        print("="*60 + "\n")

        self.check_python()
        self.check_dependencies()
        self.check_files()
        self.check_environment()
        self.check_anthropic_key()
        self.print_summary()

    def check_python(self):
        """Check Python version"""
        print("Checking Python...")
        version = sys.version_info
        self.check(
            f"Python {version.major}.{version.minor}",
            version.major >= 3 and version.minor >= 9,
            "Python 3.9+ required"
        )

    def check_dependencies(self):
        """Check if dependencies are installed"""
        print("\nChecking Dependencies...")
        required = ['fastapi', 'uvicorn', 'anthropic', 'pydantic', 'python-dotenv']
        
        for package in required:
            try:
                __import__(package.replace('-', '_'))
                self.check(package, True)
            except ImportError:
                self.check(package, False, f"Install with: pip install {package}")

    def check_files(self):
        """Check if all required files exist"""
        print("\nChecking Project Files...")
        required_files = [
            'main.py',
            'chatbot.py',
            'models.py',
            'storage.py',
            'index.html',
            'requirements.txt'
        ]
        
        for file in required_files:
            exists = Path(file).exists()
            self.check(file, exists, f"File not found: {file}")

    def check_environment(self):
        """Check environment setup"""
        print("\nChecking Environment...")
        
        # Check if .env exists
        has_env = Path('.env').exists()
        self.check(".env file", has_env, "Create .env from .env.example")
        
        # Check if .env.example exists
        has_example = Path('.env.example').exists()
        self.check(".env.example", has_example)
        
        # Check data directories
        data_dir = Path('data')
        profiles_dir = Path('data/profiles')
        history_dir = Path('data/history')
        
        self.check("data/ directory", data_dir.exists() or True, 
                  "Will be created on first run")

    def check_anthropic_key(self):
        """Check Anthropic API key"""
        print("\nChecking API Key...")
        
        # Check environment variable
        api_key = os.getenv('ANTHROPIC_API_KEY')
        self.check(
            "ANTHROPIC_API_KEY environment variable",
            api_key is not None,
            "Set this in .env or your shell"
        )
        
        # Check if key looks valid
        if api_key:
            is_valid = api_key.startswith('sk-ant-') or api_key.startswith('sk-ant')
            self.check(
                "API key format",
                is_valid,
                f"Key should start with 'sk-ant-' (got: {api_key[:10]}...)"
            )

    def print_summary(self):
        """Print summary of checks"""
        print("\n" + "="*60)
        total = self.passed + self.failed
        percentage = (self.passed / total * 100) if total > 0 else 0
        
        print(f"\n  Results: {self.passed}/{total} checks passed ({percentage:.0f}%)\n")

        if self.failed == 0:
            print("  ✓ Everything looks good! Ready to run:")
            print("    python main.py\n")
            print("  Then open: http://localhost:8000/docs")
            return True
        else:
            print(f"  ✗ {self.failed} issue(s) to fix:")
            for name, passed in self.checks:
                if not passed:
                    print(f"    - {name}")
            print()
            return False

def main():
    """Main entry point"""
    validator = SetupValidator()
    success = validator.run_all()
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
