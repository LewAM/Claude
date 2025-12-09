# CLAUDE.md - AI Assistant Guide

This document provides comprehensive guidance for AI assistants (like Claude) working with this codebase. It describes the project structure, development workflows, conventions, and best practices.

## Table of Contents

1. [Project Overview](#project-overview)
2. [Repository Structure](#repository-structure)
3. [Development Setup](#development-setup)
4. [Key Conventions](#key-conventions)
5. [Development Workflows](#development-workflows)
6. [Testing Strategy](#testing-strategy)
7. [Common Tasks](#common-tasks)
8. [Important Files](#important-files)
9. [AI Assistant Guidelines](#ai-assistant-guidelines)

---

## Project Overview

**Status**: New repository - content pending

### Purpose
[Describe what this project does, its main goals, and target users]

### Technology Stack
- **Language**: [e.g., Python, TypeScript, JavaScript, Go, etc.]
- **Framework**: [e.g., React, Django, Express, etc.]
- **Build Tools**: [e.g., npm, webpack, vite, make, etc.]
- **Testing**: [e.g., Jest, pytest, Go test, etc.]
- **Dependencies**: [Key libraries and frameworks]

### Architecture
[High-level architecture description - monolith, microservices, client-server, etc.]

---

## Repository Structure

```
.
├── src/                 # Source code
│   ├── components/      # Reusable components
│   ├── services/        # Business logic
│   ├── utils/          # Utility functions
│   └── types/          # Type definitions
├── tests/              # Test files
├── docs/               # Documentation
├── scripts/            # Build and utility scripts
├── config/             # Configuration files
└── [other directories]
```

### Key Directories

- **`src/`**: Main source code directory
- **`tests/`**: All test files (unit, integration, e2e)
- **`docs/`**: Additional documentation
- **`scripts/`**: Automation and build scripts
- **`config/`**: Configuration files for different environments

---

## Development Setup

### Prerequisites
```bash
# List required tools and versions
# Example:
# - Node.js >= 18.x
# - Python >= 3.9
# - Docker >= 20.x
```

### Initial Setup
```bash
# Clone the repository
git clone [repository-url]
cd [repository-name]

# Install dependencies
[package manager install command]

# Set up environment variables
cp .env.example .env
# Edit .env with your local configuration

# Run initial build/setup
[build command]
```

### Running the Project
```bash
# Development mode
[dev command]

# Production build
[build command]

# Run tests
[test command]
```

---

## Key Conventions

### Code Style

#### Naming Conventions
- **Files**: [e.g., camelCase, kebab-case, PascalCase]
- **Variables**: [e.g., camelCase]
- **Constants**: [e.g., UPPER_SNAKE_CASE]
- **Classes**: [e.g., PascalCase]
- **Functions**: [e.g., camelCase, descriptive verbs]

#### Code Organization
- One component/class per file
- Group related functionality together
- Keep files focused and under [X] lines when possible
- Use barrel exports (index files) for cleaner imports

#### Comments and Documentation
- Use JSDoc/docstrings for public APIs
- Comment complex logic and business rules
- Keep comments up-to-date with code changes
- Explain "why" not "what" in comments

### Git Conventions

#### Branch Naming
- Feature branches: `feature/description` or `claude/claude-md-sessionid`
- Bug fixes: `fix/description`
- Hotfixes: `hotfix/description`
- Releases: `release/version`

#### Commit Messages
Follow conventional commits format:
```
type(scope): brief description

Longer description if needed

- Bullet points for details
- Related issue: #123
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

#### Pull Request Process
1. Create feature branch from main
2. Implement changes with tests
3. Ensure all tests pass
4. Update documentation
5. Create PR with descriptive title and body
6. Address review comments
7. Squash and merge when approved

---

## Development Workflows

### Adding a New Feature

1. **Plan**: Break down the feature into tasks
2. **Branch**: Create a feature branch
3. **Implement**:
   - Write tests first (TDD) or alongside code
   - Implement the feature
   - Keep changes focused and atomic
4. **Test**: Run full test suite
5. **Document**: Update relevant docs
6. **Review**: Create PR and address feedback
7. **Merge**: Merge to main after approval

### Bug Fixing

1. **Reproduce**: Create a test that demonstrates the bug
2. **Fix**: Implement the minimal fix
3. **Verify**: Ensure the test passes
4. **Regression**: Run full test suite
5. **Document**: Update changelog if needed

### Refactoring

1. **Ensure Coverage**: Tests should cover the code being refactored
2. **Small Steps**: Make incremental changes
3. **Test Continuously**: Run tests after each change
4. **No Behavior Changes**: Refactoring should not change functionality
5. **Document**: Update comments and docs as needed

---

## Testing Strategy

### Test Organization
```
tests/
├── unit/           # Fast, isolated tests
├── integration/    # Tests with dependencies
└── e2e/           # End-to-end tests
```

### Testing Principles
- Write tests for all new features
- Aim for high coverage on critical paths
- Test edge cases and error conditions
- Keep tests fast and independent
- Use descriptive test names

### Running Tests
```bash
# Run all tests
[test command]

# Run specific test file
[test file command]

# Run with coverage
[coverage command]

# Watch mode
[watch command]
```

---

## Common Tasks

### Adding a Dependency
```bash
[add dependency command]
# Update documentation if it's a major dependency
```

### Database Migrations
```bash
# Create migration
[migration create command]

# Run migrations
[migration run command]

# Rollback
[migration rollback command]
```

### Environment Configuration
- Development config: `.env.development`
- Production config: `.env.production`
- Test config: `.env.test`

Never commit sensitive credentials to git.

---

## Important Files

### Configuration Files
- **`package.json`** / **`requirements.txt`** / **`go.mod`**: Dependencies
- **`.env.example`**: Environment variable template
- **`[config file]`**: Main configuration
- **`.gitignore`**: Files to exclude from git

### Entry Points
- **`src/index.[ext]`** / **`main.[ext]`**: Main entry point
- **`src/app.[ext]`**: Application initialization

### Documentation
- **`README.md`**: Project overview and quick start
- **`CLAUDE.md`**: This file - AI assistant guide
- **`CONTRIBUTING.md`**: Contribution guidelines
- **`CHANGELOG.md`**: Version history

---

## AI Assistant Guidelines

### General Principles

1. **Read Before Writing**: Always read existing code before making changes
2. **Understand Context**: Use grep/find to understand how code is used
3. **Follow Conventions**: Match existing code style and patterns
4. **Test Thoroughly**: Run tests after changes
5. **Document Changes**: Update docs and comments
6. **Ask When Uncertain**: Clarify requirements before implementing

### Code Modification Process

1. **Search**: Find relevant files using grep/find
2. **Read**: Read the files to understand current implementation
3. **Plan**: Think through the changes needed
4. **Implement**: Make focused, minimal changes
5. **Verify**: Run tests and check for errors
6. **Review**: Double-check changes before committing

### Best Practices

#### DO:
- Follow existing patterns and conventions
- Write clear, self-documenting code
- Add tests for new functionality
- Keep changes focused and minimal
- Update documentation
- Use meaningful variable names
- Handle errors appropriately
- Consider edge cases

#### DON'T:
- Make sweeping refactors without discussion
- Add features not requested
- Skip tests
- Leave commented-out code
- Ignore linter warnings
- Commit debug statements
- Over-engineer solutions
- Assume requirements - ask for clarification

### Security Considerations

- Never commit secrets or credentials
- Validate all user input
- Use parameterized queries for databases
- Follow OWASP guidelines
- Keep dependencies updated
- Use secure defaults

### Performance Considerations

- Profile before optimizing
- Consider time and space complexity
- Use appropriate data structures
- Cache when beneficial
- Avoid premature optimization
- Monitor resource usage

### Common Pitfalls to Avoid

1. **Breaking Changes**: Ensure backward compatibility
2. **Tight Coupling**: Keep components loosely coupled
3. **Magic Numbers**: Use named constants
4. **Global State**: Minimize global state usage
5. **Deep Nesting**: Refactor deeply nested code
6. **Long Functions**: Break into smaller functions
7. **Unclear Names**: Use descriptive, searchable names

---

## Debugging Guide

### Common Issues

#### Build Failures
```bash
# Clear cache and rebuild
[cache clear command]
[clean build command]
```

#### Test Failures
- Check test output for specific errors
- Run failing test in isolation
- Verify test data and fixtures
- Check for race conditions

#### Runtime Errors
- Check logs in [log location]
- Verify environment configuration
- Check dependency versions
- Review recent changes

### Debugging Tools
- **Debugger**: [IDE/debugger setup]
- **Logging**: [logging framework]
- **Profiling**: [profiling tools]
- **Monitoring**: [monitoring tools]

---

## Deployment

### Environments
- **Development**: Local development
- **Staging**: Pre-production testing
- **Production**: Live environment

### Deployment Process
```bash
# Build for production
[production build command]

# Deploy
[deployment command]

# Verify
[health check command]
```

### Rollback Procedure
```bash
# Roll back to previous version
[rollback command]
```

---

## Resources

### Documentation Links
- [Project Documentation]: [URL]
- [API Documentation]: [URL]
- [Wiki]: [URL]

### Related Repositories
- [Related Repo 1]: [URL]
- [Related Repo 2]: [URL]

### Contact Information
- **Maintainer**: [Name/Email]
- **Team**: [Team Name]
- **Support**: [Support Channel]

---

## Changelog

### Version [Next]
- Initial repository setup
- Added CLAUDE.md for AI assistant guidance

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed contribution guidelines.

### Quick Contribution Checklist
- [ ] Create feature branch
- [ ] Write/update tests
- [ ] Ensure tests pass
- [ ] Follow code conventions
- [ ] Update documentation
- [ ] Create descriptive PR
- [ ] Address review comments

---

## License

[License information]

---

**Last Updated**: 2025-12-09

**Note**: This is a living document. Keep it updated as the project evolves.
