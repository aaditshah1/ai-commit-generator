# AI Commit Generator

Generate conventional commit messages using AI from your staged git changes.

## Features

- 🤖 **AI-Powered**: Uses OpenAI's GPT models to analyze your code changes
- 📝 **Conventional Commits**: Automatically generates commit messages following the [Conventional Commits](https://www.conventionalcommits.org/) specification
- ⚡ **Fast & Easy**: Simply stage your changes and run the command
- 🔒 **Safe**: Asks for confirmation before creating the commit

## Installation

### From PyPI (when published)

```bash
pip install ai-commit-generator
```

### From Source

```bash
git clone https://github.com/aaditshah1/ai-commit-generator.git
cd ai-commit-generator
pip install -e .
```

## Setup

1. **Get an OpenAI API Key**
   - Sign up at [OpenAI](https://platform.openai.com/)
   - Create an API key from your dashboard

2. **Configure the API Key**
   - Create a `.env` file in your project root (or home directory)
   - Add your API key:
     ```
     OPENAI_API_KEY=your_api_key_here
     ```

## Usage

1. **Stage your changes:**
   ```bash
   git add .
   ```

2. **Generate and commit:**
   ```bash
   ai-commit
   ```

3. **Review the generated message** and confirm if you want to proceed with the commit.

## Example

```bash
$ git add src/utils.py
$ ai-commit

🤖 Generating commit message with AI...

============================================================
📝 Generated Commit Message:
============================================================
feat(utils): add data validation helper
============================================================

Do you want to use this commit message? [Y/n]: y
✅ Commit created successfully!
```

## Commit Types

The tool generates commit messages following the Conventional Commits specification with these types:

- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation only changes
- `style`: Code style changes (formatting, missing semi colons, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

## Requirements

- Python 3.8+
- Git repository
- OpenAI API key

## Dependencies

- `click` - CLI framework
- `python-dotenv` - Environment variable management
- `openai` - OpenAI API client
- `gitpython` - Git repository interaction

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Issues

If you encounter any issues, please report them on the [GitHub Issues](https://github.com/aaditshah1/ai-commit-generator/issues) page.

