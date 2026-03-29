# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Douyin Script Agent - 专业版 (Professional Edition)

A smart Douyin (TikTok China) script generation system that uses market-verified knowledge to create high-quality, high-conversion short video scripts. The system analyzes successful cases and real-time trends to generate optimized content.

## Technology Stack

- **Language**: Python 3.8+
- **LLM Integration**: LangChain with Anthropic API (via Open Big Model Platform)
- **Database**: SQLite3 for knowledge storage
- **UI**: Rich library for beautiful terminal output
- **Data Validation**: Pydantic models
- **Environment**: Virtual environment support (`.venv` directory)

## Core Architecture

### Main Components

1. **Knowledge Base** (`knowledge_base/`)
   - `db.py` - Database operations and schema management
   - `patterns.py` - Pattern extraction and analysis
   - `analytics.py` - Performance analysis and reporting
   - `utils.py` - Utility functions
   - `config.py` - Configuration management

2. **Agents**
   - `agent.py` - Base script agent implementation
   - `enhanced_agent.py` - Enhanced agent with knowledge base integration (main)

3. **Models**
   - `models.py` - Data models using Pydantic

4. **Scripts**
   - `main.py` - CLI application with Rich UI
   - `demo.py` - Full demonstration
   - `simple_demo.py` - Basic demo (no API key required)
   - `populate_knowledge_base.py` - Knowledge base initialization
   - `example_usage.py` - Usage examples
   - `quick_start.py` - Quick start helper

## Development Commands

### Setup
```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API key
```

### Knowledge Base Initialization
```bash
# Populate knowledge base with market-verified scripts
python3 populate_knowledge_base.py
```

### Testing and Demo
```bash
# Run simple demo (no API key required)
python3 simple_demo.py

# Run full demo (requires API key)
python3 demo.py

# Run the main application
python3 main.py

# Quick start helper
python3 quick_start.py
```

### Data Generation Tools
```bash
# Fetch real data for analysis
python3 fetch_real_data.py

# Generate viral mahua content
python3 generate_viral_mahua.py

# Run viral generator
python3 viral_generator.py
```

## Key Features

1. **Market-Verified Knowledge Base**
   - Stores successful Douyin scripts
   - Extracts high-conversion patterns
   - Tracks trending keywords

2. **Multi-Style Support**
   - 菜谱教程 (Recipe tutorials)
   - 美食测评 (Food reviews)
   - 探店vlog (Restaurant visits)
   - 产品推广 (Product promotions)

3. **Performance Analytics**
   - Completion rate tracking
   - Engagement rate calculation
   - A/B testing support

4. **Smart Script Generation**
   - Hook optimization (first 3 seconds)
   - Content rhythm control
   - Emotional resonance features
   - Value delivery

## Environment Configuration

Required environment variables (`.env`):
```env
ANTHROPIC_API_KEY=your-zhipu-api-key-here
ANTHROPIC_BASE_URL=https://open.bigmodel.cn/api/anthropic
MODEL_NAME=glm-4.5-air  # or glm-5-turbo, glm-5.1
```

## Database Schema

### Script Records
- Title, hook, main content, ending
- Hashtags, BGM suggestions
- Performance metrics (views, likes, comments, shares)
- Category and source information

### Pattern Records
- Pattern type and content
- Category-specific patterns
- Effectiveness scores
- Usage statistics

## Usage Patterns

### Basic Script Generation
```python
from enhanced_agent import EnhancedDouyinScriptAgent

agent = EnhancedDouyinScriptAgent()
script = agent.generate_with_knowledge(
    topic="家常红烧肉",
    style="菜谱教程",
    duration="60秒"
)
```

### Multiple Variants
```python
scripts = agent.generate_multiple_with_knowledge(
    topic="早餐搭配",
    style="生活技巧",
    count=3
)
```

### Knowledge Base Queries
```python
from knowledge_base import KnowledgeDatabase

db = KnowledgeDatabase()
scripts = db.get_scripts_by_category('food', limit=10)
patterns = db.get_top_patterns('hook', 'general', 5)
trends = db.get_trending_keywords('food', 10)
```

## Project Structure Notes

- Uses modular design with clear separation of concerns
- Implements caching strategies for performance
- Supports batch processing for LLM calls
- Includes data backup and cleanup mechanisms
- Configurable weights for knowledge sources

## Performance Considerations

- Database indexes for query optimization
- Memory caching for frequently accessed patterns
- Batch processing to minimize API calls
- Regular maintenance of knowledge base
- Performance thresholds for script evaluation