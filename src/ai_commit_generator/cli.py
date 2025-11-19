"""Main CLI module for AI Commit Generator."""

import os
import sys
from git import Repo, InvalidGitRepositoryError
from dotenv import load_dotenv
import click
from openai import OpenAI

# Load environment variables
load_dotenv()

# System prompt for the AI model
SYSTEM_PROMPT = """
You are an expert software engineer tasked with summarizing code changes into a concise, professional Git commit message.

Your response MUST adhere strictly to the Conventional Commits specification.

RULES:
1. Start with 'type(scope): subject'.
2. 'type' must be one of: feat, fix, docs, style, refactor, test, chore.
3. 'subject' must be in the imperative, present tense (e.g., 'add', not 'added').
4. The entire subject line must be 50 characters or less.
5. The response must ONLY contain the commit message, no preamble, explanation, or extra characters.

Example format: feat(auth): add user login validation
"""


def get_staged_diff():
    """
    Extract staged changes from the git repository.
    
    Returns:
        str: The diff text of staged changes
        
    Raises:
        SystemExit: If not a git repo or no staged changes
    """
    try:
        repo = Repo('.', search_parent_directories=True)
        diff_text = repo.git.diff('--staged')
        
        if not diff_text:
            click.echo("❌ Error: No staged changes found. Please stage your changes with 'git add' first.", err=True)
            sys.exit(1)
            
        return diff_text
        
    except InvalidGitRepositoryError:
        click.echo("❌ Error: Not a git repository. Please run this command from within a git repository.", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Error: Failed to get staged diff: {str(e)}", err=True)
        sys.exit(1)


def generate_commit_message(diff):
    """
    Generate a commit message using OpenAI API.
    
    Args:
        diff (str): The git diff text to analyze
        
    Returns:
        str: The generated commit message
        
    Raises:
        SystemExit: If API key is missing or API call fails
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        click.echo("❌ Error: OPENAI_API_KEY not found in environment. Please set it in your .env file.", err=True)
        sys.exit(1)
    
    try:
        click.echo("🤖 Generating commit message with AI...", err=True)
        
        # Initialize OpenAI client
        client = OpenAI(api_key=api_key)
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Here is the diff to analyze:\n\n{diff}"}
            ],
            temperature=0.7
        )
        
        commit_message = response.choices[0].message.content.strip()
        return commit_message
        
    except Exception as e:
        click.echo(f"❌ Error: Failed to generate commit message: {str(e)}", err=True)
        sys.exit(1)


@click.command()
def cli():
    """
    AI Commit Generator - Generate conventional commit messages using AI.
    
    This tool analyzes your staged git changes and generates a commit message
    following the Conventional Commits specification.
    """
    # Phase 1: Get staged diff
    diff = get_staged_diff()
    
    # Phase 2: Generate commit message
    generated_message = generate_commit_message(diff)
    
    # Phase 3: Display and confirm
    click.echo("\n" + "="*60)
    click.echo("📝 Generated Commit Message:")
    click.echo("="*60)
    click.echo(generated_message)
    click.echo("="*60 + "\n")
    
    # Ask for confirmation
    if click.confirm("Do you want to use this commit message?", default=True):
        try:
            repo = Repo('.', search_parent_directories=True)
            repo.index.commit(generated_message)
            click.echo("✅ Commit created successfully!")
        except Exception as e:
            click.echo(f"❌ Error: Failed to create commit: {str(e)}", err=True)
            sys.exit(1)
    else:
        click.echo("❌ Commit aborted.")


if __name__ == "__main__":
    cli()

