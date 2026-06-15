# Code Craftsmanship Tools

I built this project as a fork of [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills), with the goal of making it even more useful for coding agents. The idea is to provide a set of practical skills that can be applied consistently across every phase of development.

## What I Changed
I added a new skill for testing, and improved the existing skills for code review and simplification. I also updated the installation instructions to make it easier to get started.

## Installation
To install the code craftsmanship tools, follow these steps:

* Clone the repository: `git clone https://github.com/your-username/code-craftsmanship-tools.git`
* Install the dependencies: `npm install` or `pip install -r requirements.txt`
* Configure your coding agent to use the skills: see the documentation for your specific agent

## Usage
The code craftsmanship tools provide a set of commands that map to the development lifecycle. Each command activates the right skills automatically.

| What you're doing | Command | Key principle |
|-------------------|---------|---------------|
| Define what to build | `/spec` | Spec before code |
| Plan how to build it | `/plan` | Small, atomic tasks |
| Build incrementally | `/build` | One slice at a time |
| Prove it works | `/test` | Tests are proof |
| Review before merge | `/review` | Improve code health |
| Simplify the code | `/code-simplify` | Clarity over cleverness |
| Ship to production | `/ship` | Faster is safer |

## Acknowledgements
Big thanks to the maintainers of [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) -- this project started as a fork of their work and I built on top of it.