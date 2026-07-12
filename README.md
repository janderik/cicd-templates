# CI/CD Templates

[![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-blue.svg)](https://github.com/features/actions)
[![GitLab CI](https://img.shields.io/badge/GitLab-CI-orange.svg)](https://docs.gitlab.com/ee/ci/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

A collection of CI/CD pipeline templates for GitHub Actions, GitLab CI, and Jenkins. Get started with continuous integration in minutes.

## Features

- **GitHub Actions** - Complete workflow templates
- **GitLab CI** - `.gitlab-ci.yml` templates
- **Jenkins** - Jenkinsfile pipelines
- **Multi-language** - Python, Node.js, Go, Java, Docker
- **Best practices** - Security scanning, testing, deployment

## Available Templates

### GitHub Actions
- python-ci.yml
- node-ci.yml
- docker-publish.yml
- deploy-aws.yml
- deploy-azure.yml

### GitLab CI
- python-ci.yml
- node-ci.yml
- docker-ci.yml

### Jenkins
- python-pipeline.groovy
- node-pipeline.groovy

## Usage

```bash
# Validate a pipeline
python tools/validator.py github-actions python-ci.yml

# List templates
ls github-actions/
```

## Contributing

Contributions are welcome!

## License

MIT License
