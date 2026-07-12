#!/usr/bin/env python3
"""
CI/CD Pipeline Validator

Validate CI/CD configuration files for syntax and best practices.
"""

import sys
import yaml
from pathlib import Path
from typing import Dict, Any, List


class PipelineValidator:
    """Validate CI/CD pipeline configurations."""
    
    def validate_github_actions(self, file_path: str) -> Dict[str, Any]:
        """Validate a GitHub Actions workflow file."""
        errors = []
        warnings = []
        
        try:
            with open(file_path) as f:
                config = yaml.safe_load(f)
            
            # Check required fields
            if 'on' not in config and True not in config:
                errors.append("Missing 'on' trigger definition")
            
            if 'jobs' not in config:
                errors.append("Missing 'jobs' section")
            else:
                for job_name, job in config['jobs'].items():
                    if 'runs-on' not in job:
                        errors.append(f"Job '{job_name}' missing 'runs-on'")
                    
                    if 'steps' not in job:
                        errors.append(f"Job '{job_name}' missing 'steps'")
            
            # Best practices
            if 'name' not in config:
                warnings.append("Consider adding a workflow 'name'")
        
        except yaml.YAMLError as e:
            errors.append(f"YAML syntax error: {e}")
        except FileNotFoundError:
            errors.append(f"File not found: {file_path}")
        
        return {
            'valid': len(errors) == 0,
            'errors': errors,
            'warnings': warnings
        }
    
    def validate_gitlab_ci(self, file_path: str) -> Dict[str, Any]:
        """Validate a GitLab CI configuration file."""
        errors = []
        warnings = []
        
        try:
            with open(file_path) as f:
                config = yaml.safe_load(f)
            
            if 'stages' not in config:
                warnings.append("Consider defining 'stages'")
            
            # Check for jobs
            job_keys = [k for k in config.keys() if k not in ('stages', 'variables', 'cache', 'before_script', 'after_script')]
            
            if not job_keys:
                errors.append("No jobs defined")
        
        except yaml.YAMLError as e:
            errors.append(f"YAML syntax error: {e}")
        except FileNotFoundError:
            errors.append(f"File not found: {file_path}")
        
        return {
            'valid': len(errors) == 0,
            'errors': errors,
            'warnings': warnings
        }


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python validator.py <type> <file>")
        print("Types: github-actions, gitlab-ci")
        sys.exit(1)
    
    validator = PipelineValidator()
    pipeline_type = sys.argv[1]
    file_path = sys.argv[2]
    
    if pipeline_type == 'github-actions':
        result = validator.validate_github_actions(file_path)
    elif pipeline_type == 'gitlab-ci':
        result = validator.validate_gitlab_ci(file_path)
    else:
        print(f"Unknown type: {pipeline_type}")
        sys.exit(1)
    
    print(f"\nValidation Result: {'PASS' if result['valid'] else 'FAIL'}")
    
    if result['errors']:
        print("\nErrors:")
        for error in result['errors']:
            print(f"  - {error}")
    
    if result['warnings']:
        print("\nWarnings:")
        for warning in result['warnings']:
            print(f"  - {warning}")
    
    sys.exit(0 if result['valid'] else 1)
