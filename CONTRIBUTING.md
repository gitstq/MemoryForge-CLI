# Contributing to MemoryForge-CLI

Thank you for your interest in contributing to MemoryForge-CLI! 🎉

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/MemoryForge-CLI.git`
3. Create a branch: `git checkout -b feature/your-feature-name`

## Development

No external dependencies needed! Just run:

```bash
python memoryforge.py --help
python -m pytest tests/ -v
```

## Commit Messages

Follow the Angular convention:

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `refactor:` Code refactoring
- `test:` Test additions/changes

## Pull Request Process

1. Ensure all tests pass: `python -m pytest tests/ -v`
2. Update documentation if needed
3. Submit your PR with a clear description

## Code Style

- Follow PEP 8
- Add docstrings to all public functions
- Keep functions focused and small
