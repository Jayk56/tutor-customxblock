# GroundSchool Chatbot XBlock

An XBlock that embeds the GroundSchool AI chatbot into Open edX courses.

## Features

- Embeds chatbot via iframe
- Configurable chatbot URL and knowledge base
- Custom instructions for chatbot behavior
- Studio editing interface for instructors

## Installation

```bash
pip install -e .
```

## Development Setup

### Prerequisites

- Python 3.11+
- XBlock SDK (for development/testing)

### Setting up the development environment

1. Install the XBlock SDK:
   ```bash
   pip install xblock-sdk
   ```

2. Clone this repository:
   ```bash
   git clone <your-repo-url>
   cd groundschool-chatbot-xblock
   ```

3. Install the XBlock in development mode:
   ```bash
   pip install -e .
   ```

4. Run the XBlock workbench for testing:
   ```bash
   cd ..
   python -m workbench.manage runserver
   ```

5. Access the workbench at http://localhost:8000

### Alternative: Using the SDK from source

If you need to modify the SDK itself:
```bash
git clone https://github.com/openedx/xblock-sdk.git
cd xblock-sdk
pip install -r requirements/dev.txt
python manage.py runserver
```

## Configuration

In Open edX Studio, you can configure:
- **Chatbot URL**: The URL of your chatbot application
- **Knowledge Base ID**: Identifier for the chatbot's knowledge base
- **Chatbot Instructions**: System prompt for the chatbot

## Integration with Open edX

1. Install this XBlock on your Open edX instance
2. Add "myxblock" to the Advanced Module List in your course
3. Add the Chatbot component to any unit
4. Configure via Studio interface

## License

[Your chosen license]