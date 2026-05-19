# Contributing to Aegis Insight

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Follow [setup instructions](SETUP.md)
4. Create a feature branch: `git checkout -b feature/your-feature`

## Code Standards

### Python (Backend)
- Black for code formatting
- Pylint for linting
- Type hints required
- Docstrings for all public functions
- 80 character line length (exceptions allowed for readability)

```bash
# Format and lint
black backend/
pylint backend/
```

### JavaScript/TypeScript (Frontend)
- ESLint configuration included
- Prettier for formatting
- Component-based architecture
- Props validation

```bash
# Format code
cd frontend && npm run format
```

## Commit Messages

Follow conventional commits:
```
type(scope): subject

body

footer
```

Types: feat, fix, docs, style, refactor, perf, test, chore

Examples:
```
feat(groq): add insight caching
fix(cv): improve crosshair detection accuracy
docs(setup): clarify environment variables
```

## Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v
pytest tests/ --cov=app  # With coverage
```

### Frontend Tests
```bash
cd frontend
npm test
```

All PRs must pass tests before merging.

## Pull Request Process

1. Create PR with clear title and description
2. Reference related issues: `Fixes #123`
3. Ensure all tests pass
4. Request review from maintainers
5. Address review feedback
6. Get approval and merge

## Areas for Contribution

### High Priority
- [ ] Video processing optimization
- [ ] ML model improvements
- [ ] UI/UX enhancements
- [ ] Test coverage expansion
- [ ] Documentation improvements

### Medium Priority
- [ ] Additional game support
- [ ] Performance optimization
- [ ] Frontend accessibility
- [ ] API endpoint expansion

### Low Priority
- [ ] Code refactoring
- [ ] Animation improvements
- [ ] Theme customization
- [ ] Internationalization

## Reporting Issues

Include:
- Clear title
- Reproduction steps
- Expected vs actual behavior
- Environment details
- Screenshots/logs if applicable

## Feature Requests

Provide:
- Clear use case
- Proposed solution
- Alternative approaches
- Priority assessment

## Code Review Guidelines

- Be respectful and constructive
- Focus on code quality
- Explain reasoning
- Suggest improvements
- Approve when satisfied

## Project Communication

- **Issues**: Bug reports, feature requests
- **Discussions**: Questions, architecture decisions
- **Pull Requests**: Code changes
- **Emails**: sensitive@aegisinsight.dev

## License

By contributing, you agree that your contributions will be licensed under the project's license.

## Recognition

Contributors will be listed in [CONTRIBUTORS.md](../CONTRIBUTORS.md)

Thanks for contributing to Aegis Insight! 🎮⚔️
